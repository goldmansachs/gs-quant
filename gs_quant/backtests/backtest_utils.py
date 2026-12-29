"""
Copyright 2019 Goldman Sachs.
Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

  http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing,
software distributed under the License is distributed on an
"AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
KIND, either express or implied.  See the License for the
specific language governing permissions and limitations
under the License.
"""

import datetime as dt
import re
from collections.abc import Iterable, Mapping
from enum import Enum
from typing import Annotated, Any, Optional, Union

import pandas as pd
from pydantic import PlainSerializer

from gs_quant.base import _dump_runtime_type, _KeepsNones, gs_dataclass
from gs_quant.common import CurrencyName, RiskMeasure
from gs_quant.datetime.relative_date import RelativeDate
from gs_quant.instrument import Instrument
from gs_quant.json_convertors import (
    _validator,
    decode_callable,
    decode_date_or_str,
    decode_dict_date_key_or_float,
    decode_iso_date_or_datetime,
    decode_named_instrument,
    encode_callable,
    encode_date_or_time,
    encode_frequency,
    encode_named_instrument,
)
from gs_quant.json_convertors_common import decode_risk_measure, encode_risk_measure
from gs_quant.risk.transform import ResultWithInfoAggregator, Transformer
from gs_quant.timeseries import Interpolate, interpolate


class CalcType(Enum):
    simple = 'simple'
    semi_path_dependent = 'semi_path_dependent'
    path_dependent = 'path_dependent'


class _BacktestFamily(_KeepsNones):
    @classmethod
    def _decode_member(cls, value):
        try:
            return super()._decode_member(value)
        # pydantic reports only ValueErrors as a ValidationError, and a member's __post_init__ can raise these
        except (AttributeError, IndexError, KeyError, TypeError) as e:
            raise ValueError(f'Cannot decode {cls.__name__} from {value!r}: {e!r}') from e


def _listed(value):
    if value is None or isinstance(value, (list, tuple)):
        return value
    if isinstance(value, (str, Mapping)) or not isinstance(value, Iterable):
        return (value,)
    return tuple(value)


Listed = _validator(_listed)


def _is_date_keyed(value) -> bool:
    return isinstance(value, Mapping) and bool(value) and all(isinstance(k, dt.date) for k in value)


def _decode_priceables(value):
    if isinstance(value, (list, tuple)):
        return tuple(_decode_priceables(v) for v in value)
    # A date-keyed initial portfolio isn't an instrument payload, so it stays as given
    if isinstance(value, Mapping) and not _is_date_keyed(value):
        return decode_named_instrument(value)
    return value


NamedPriceables = Annotated[
    Any, _validator(_decode_priceables), PlainSerializer(encode_named_instrument, when_used='unless-none')
]


def _decode_duration_element(value):
    if value is None or isinstance(value, dt.timedelta):
        return value
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return dt.timedelta(seconds=value)
    return decode_date_or_str(value)


def encode_duration(value):
    if value is None or isinstance(value, str):
        return value
    if isinstance(value, dt.date):
        return value.isoformat()
    if isinstance(value, dt.timedelta):
        return encode_frequency(value)
    if isinstance(value, CustomDuration):
        return value.to_dict()
    return value


def decode_duration(value):
    if isinstance(value, CustomDuration):
        return value
    if isinstance(value, Mapping):
        return CustomDuration.from_dict(value)
    return _decode_duration_element(value)


_DurationElement = Annotated[
    str | dt.datetime | dt.date | dt.timedelta, _validator(_decode_duration_element), PlainSerializer(encode_duration)
]
CallableCodec = Annotated[Any, _validator(decode_callable), PlainSerializer(encode_callable)]


@gs_dataclass(alias_generator=None, repr=True)
class CustomDuration(_KeepsNones):
    durations: tuple[_DurationElement, ...] | None
    function: CallableCodec | None = None


Duration = Annotated[
    str | dt.datetime | dt.date | dt.timedelta | CustomDuration,
    _validator(decode_duration),
    PlainSerializer(encode_duration),
]


def _decode_risk_measure(value):
    return decode_risk_measure(value) if isinstance(value, Mapping) else value


def _encode_str_or_risk_measure(value):
    return value if isinstance(value, str) else encode_risk_measure(value)


RiskMeasureCodec = Annotated[RiskMeasure, _validator(_decode_risk_measure), PlainSerializer(encode_risk_measure)]
StrOrRiskMeasure = Annotated[
    str | RiskMeasure, _validator(_decode_risk_measure), PlainSerializer(_encode_str_or_risk_measure)
]


def _date_keyed_or_float(value):
    if isinstance(value, dict) and all(isinstance(k, dt.date) for k in value):
        return value
    return decode_dict_date_key_or_float(value)


DateKeyedOrFloat = Annotated[float | dict[dt.date, float | int], _validator(_date_keyed_or_float)]


def _decode_transformer(value):
    return ResultWithInfoAggregator.from_dict(value) if isinstance(value, Mapping) else value


TransformerCodec = Annotated[
    Transformer, _validator(_decode_transformer), PlainSerializer(_dump_runtime_type, when_used='unless-none')
]


def _dates_or_datetimes(value):
    if isinstance(value, (str, dt.date)) or not isinstance(value, Iterable):
        return decode_iso_date_or_datetime(value)
    return tuple(decode_iso_date_or_datetime(v) for v in value)


DatesOrDateTimes = Annotated[
    tuple[Annotated[dt.date | dt.datetime, PlainSerializer(encode_date_or_time)], ...],
    _validator(_dates_or_datetimes),
]


def make_list(thing):
    if thing is None:
        return []
    if isinstance(thing, str):
        return [thing]
    else:
        try:
            iter(thing)
        except TypeError:
            return [thing]
        else:
            return list(thing)


final_date_cache = {}


def get_final_date(inst, create_date, duration, holiday_calendar=None, trigger_info=None):
    cache_key = (inst, create_date, duration, holiday_calendar)
    if cache_key in final_date_cache:
        return final_date_cache[cache_key]

    if duration is None:
        final_date_cache[cache_key] = dt.date.max
        return dt.date.max
    if isinstance(duration, (dt.datetime, dt.date)):
        final_date_cache[cache_key] = duration
        return duration
    if hasattr(inst, str(duration)):
        final_date_cache[cache_key] = getattr(inst, str(duration))
        return getattr(inst, str(duration))
    if str(duration).lower() == 'next schedule':
        if hasattr(trigger_info, 'next_schedule'):
            return trigger_info.next_schedule or dt.date.max
        raise RuntimeError('Next schedule not supported by action')
    if isinstance(duration, CustomDuration):
        return duration.function(
            *(get_final_date(inst, create_date, d, holiday_calendar, trigger_info) for d in duration.durations)
        )

    final_date_cache[cache_key] = RelativeDate(duration.lower(), create_date).apply_rule(
        holiday_calendar=holiday_calendar
    )
    return final_date_cache[cache_key]


def scale_trade(inst: Instrument, ratio: float):
    new_inst = inst.scale(ratio)
    return new_inst


def map_ccy_name_to_ccy(currency_name: Union[str, CurrencyName]):
    map = {
        'United States Dollar': 'USD',
        'Australian Dollar': 'AUD',
        'Canadian Dollar': 'CAD',
        'Swiss Franc': 'CHF',
        'Yuan Renminbi (Hong Kong)': 'CNH',
        'Czech Republic Koruna': 'CZK',
        'Euro': 'EUR',
        'Pound Sterling': 'GBP',
        'Japanese Yen': 'JPY',
        'South Korean Won': 'KRW',
        'Malasyan Ringgit': 'MYR',
        'Norwegian Krone': 'NOK',
        'New Zealand Dollar': 'NZD',
        'Polish Zloty': 'PLN',
        'Russian Rouble': 'RUB',
        'Swedish Krona': 'SEK',
        'South African Rand': 'ZAR',
        'Yuan Renminbi (Onshore)': 'CHY',
    }

    return map.get(currency_name.value if isinstance(currency_name, CurrencyName) else currency_name)


def interpolate_signal(signal: dict[dt.date, float], method=Interpolate.STEP) -> pd.Series:
    min_date = min(signal.keys())
    max_date = max(signal.keys())
    all_dates = [min_date + dt.timedelta(days=day) for day in range((max_date - min_date).days + 1)]
    signal_curve = interpolate(pd.Series(signal).sort_index(), all_dates, method=method)
    return signal_curve


# Used for strict intraday interval parsing (d/h/m/s only)
_TIMEDELTA_PATTERN = re.compile(
    r'^(?:(\d+(?:\.\d+)?)\s*(?:d|day|days))?\s*'
    r'(?:(\d+(?:\.\d+)?)\s*(?:h|hr|hrs|hour|hours))?\s*'
    r'(?:(\d+(?:\.\d+)?)\s*(?:m|min|mins|minute|minutes))?\s*'
    r'(?:(\d+(?:\.\d+)?)\s*(?:s|sec|secs|second|seconds))?\s*$',
    re.IGNORECASE,
)


def parse_timedelta(value: Optional[Union[int, float, str, dt.timedelta]]) -> Optional[dt.timedelta]:
    """Decode a string time interval into datetime.timedelta.

    This is for *fixed* time intervals only (intraday intervals). It will:

    - return timedelta values unchanged
    - interpret numbers (int/float) as seconds
    - interpret numeric strings as seconds
    - parse d/h/m/s formatted strings (e.g. '15m', '1h30m', '2d', '90s', '1d12h')

    If the string cannot be parsed as a fixed interval (e.g. '1b', '15m' intended as months, '3M', etc),
    it raises ValueError.

    Note: use decode_frequency for tenor/frequency strings.
    """
    if value is None:
        return None
    if isinstance(value, dt.timedelta):
        return value

    if isinstance(value, (int, float)):
        return dt.timedelta(seconds=float(value))

    if isinstance(value, str):
        s = value.strip()

        # numeric string -> seconds
        try:
            return dt.timedelta(seconds=float(s))
        except ValueError:
            pass

        m = _TIMEDELTA_PATTERN.match(s)
        if m and any(m.groups()):
            days, hours, minutes, seconds = (float(v) if v else 0.0 for v in m.groups())
            return dt.timedelta(days=days, hours=hours, minutes=minutes, seconds=seconds)

        raise ValueError(f'Cannot parse {value!r} as a timedelta. Examples: 3600, "60m", "2h", "90s", "1d12h30m"')

    raise TypeError(f'Cannot convert {value!r} to timedelta')
