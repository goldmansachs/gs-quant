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
from collections.abc import Mapping
from typing import Annotated, Any

from pydantic import PlainSerializer

from gs_quant.api.gs.backtests_xasset.json_encoders.response_datatypes.generic_datatype_encoders import (
    decode_daily_portfolio,
    decode_inst,
)
from gs_quant.api.gs.backtests_xasset.json_encoders.response_encoders import (
    decode_basic_bt_measure_dict,
    decode_basic_bt_transactions,
    decode_result_tuple,
    decode_risk_measure_refs,
)
from gs_quant.api.gs.backtests_xasset.response_datatypes.backtest_datatypes import (
    AdditionalResults,
    Transaction,
    _DailyInstruments,
)
from gs_quant.api.gs.backtests_xasset.response_datatypes.generic_backtest_datatypes import decode_strategy
from gs_quant.api.gs.backtests_xasset.response_datatypes.risk_result import RiskResults
from gs_quant.api.gs.backtests_xasset.response_datatypes.risk_result_datatypes import RiskResultWithData
from gs_quant.base import Polymorphic, _dump_runtime_type, _dump_to_dict, _KeepsNones, _unvalidated, gs_dataclass
from gs_quant.common import RiskMeasure
from gs_quant.json_convertors import _validator
from gs_quant.json_convertors_common import encode_risk_measure
from gs_quant.priceable import PriceableImpl
from gs_quant.target.backtests import FlowVolBacktestMeasure

_BY_RUNTIME_TYPE = PlainSerializer(_dump_runtime_type, when_used='unless-none')


def _raw_entries(value: Any, raw) -> bool:
    return isinstance(value, Mapping) and all(raw(k, v) for k, v in value.items())


def _named_instrument(leg: Mapping) -> Any:
    name = (leg.get('properties') or {}).get('name')
    instrument = decode_inst(leg) if name is not None else None
    if instrument is None:
        return leg
    instrument.name = name
    return instrument


def _leg_refs(value: Any) -> Any:
    if not isinstance(value, Mapping):
        return value
    return {k: _named_instrument(v) if isinstance(v, Mapping) else v for k, v in value.items()}


def _risk_measure_refs(value: Any) -> Any:
    if _raw_entries(value, lambda _, v: isinstance(v, Mapping)):
        return decode_risk_measure_refs(value)
    return value


def _encode_risk_measure_refs(refs: Mapping[str, RiskMeasure]) -> dict:
    return {k: encode_risk_measure(v) for k, v in refs.items()}


def _result_tuple(value: Any) -> Any:
    if isinstance(value, (list, tuple)) and all(isinstance(r, Mapping) for r in value):
        return decode_result_tuple(value)
    return value


def _measure_dict(value: Any) -> Any:
    if _raw_entries(value, lambda k, v: isinstance(k, str) and _raw_entries(v, lambda d, _: isinstance(d, str))):
        return decode_basic_bt_measure_dict(value)
    return value


def _transactions(value: Any) -> Any:
    if _raw_entries(value, lambda k, v: isinstance(k, str) and all(isinstance(t, Mapping) for t in v)):
        return decode_basic_bt_transactions(value)
    return value


@gs_dataclass(repr=True)
class RiskResponse(_KeepsNones):
    legRefs: Annotated[dict[str, Polymorphic[PriceableImpl]], _validator(_leg_refs)] | None = None
    riskMeasureRefs: (
        Annotated[dict[str, RiskMeasure], _validator(_risk_measure_refs), PlainSerializer(_encode_risk_measure_refs)]
        | None
    ) = None
    results: Annotated[tuple[RiskResults, ...], _validator(_result_tuple), _BY_RUNTIME_TYPE] | None = None

    def serializable(self):
        return self


@gs_dataclass(repr=True)
class BacktestResponse(_KeepsNones):
    measures: (
        Annotated[
            dict[FlowVolBacktestMeasure, dict[dt.date, Polymorphic[RiskResultWithData]]],
            _validator(_measure_dict),
        ]
        | None
    ) = None
    portfolio: _DailyInstruments | None = None
    transactions: (
        Annotated[dict[dt.date, tuple[Transaction, ...]], _validator(_transactions), _BY_RUNTIME_TYPE] | None
    ) = None
    strategy: Annotated[Any, _validator(decode_strategy), PlainSerializer(_dump_to_dict, when_used='unless-none')] = (
        None
    )
    additional_results: AdditionalResults | None = None

    @classmethod
    def from_dict_custom(cls, data: Any, decode_instruments: bool = True):
        if decode_instruments:
            return cls.from_dict(data)
        data = cls._normalise_kwargs(data, strict=False)
        return _unvalidated(
            cls,
            measures=decode_basic_bt_measure_dict(data['measures']),
            portfolio=decode_daily_portfolio(data['portfolio'], decode_instruments),
            transactions=decode_basic_bt_transactions(data['transactions'], decode_instruments),
            strategy=decode_strategy(data['strategy']) if data.get('strategy') is not None else None,
            additional_results=AdditionalResults.from_dict_custom(data['additional_results'], decode_instruments)
            if data['additional_results'] is not None
            else None,
        )


BasicBacktestResponse = BacktestResponse
GenericBacktestResponse = BacktestResponse
