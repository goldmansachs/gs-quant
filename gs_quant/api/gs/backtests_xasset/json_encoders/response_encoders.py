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

import dataclasses
import datetime as dt
from collections.abc import Mapping
from typing import Any, Union

import pandas as pd

from gs_quant.api.gs.backtests_xasset.json_encoders.response_datatypes.generic_datatype_encoders import (
    decode_inst,
    decode_inst_tuple,
)
from gs_quant.api.gs.backtests_xasset.json_encoders.response_datatypes.risk_result_datatype_encoders import (
    encode_dataframe_result,
    encode_series_result,
)
from gs_quant.api.gs.backtests_xasset.json_encoders.response_datatypes.risk_result_encoders import (
    decode_risk_result,
    decode_risk_result_with_data,
)
from gs_quant.api.gs.backtests_xasset.response_datatypes.backtest_datatypes import Transaction, TransactionDirection
from gs_quant.api.gs.backtests_xasset.response_datatypes.risk_result_datatypes import (
    DefnValuesWithData,
    RiskResultWithData,
)
from gs_quant.base import _unvalidated
from gs_quant.common import Currency, CurrencyName, RiskMeasure
from gs_quant.json_convertors import encode_callable
from gs_quant.json_convertors_common import decode_risk_measure, encode_risk_measure
from gs_quant.priceable import PriceableImpl
from gs_quant.target.backtests import FlowVolBacktestMeasure

_XASSET_PACKAGE = 'gs_quant.api.gs.backtests_xasset.'


def _named_leg(leg: Any) -> Any:
    if leg is None or isinstance(leg, Mapping):
        return leg
    encoded = leg.to_dict()
    return {**encoded, 'properties': {**encoded.get('properties', {}), 'name': leg.name}}


def _set_attributes(obj: Any) -> dict:
    # orjson writes a stdlib dataclass from its __dict__, which never holds an init=False field's class default
    return {f.name: getattr(obj, f.name) for f in dataclasses.fields(obj) if f.init}


def _dto_attributes(dto: Any) -> dict:
    # Imported here because response.py imports this module
    from gs_quant.api.gs.backtests_xasset.response import RiskResponse

    values = {f.name: getattr(dto, f.name) for f in dataclasses.fields(dto)}
    if isinstance(dto, RiskResponse) and dto.legRefs is not None:
        values['legRefs'] = {k: _named_leg(v) for k, v in dto.legRefs.items()}
    elif isinstance(dto, DefnValuesWithData) and dataclasses.is_dataclass(dto.result):
        values['result'] = _set_attributes(dto.result)
    return values


def encode_response_obj(data: Any) -> dict:
    if isinstance(data, RiskMeasure):
        return encode_risk_measure(data)
    if isinstance(data, pd.Series):
        return encode_series_result(data)
    if isinstance(data, pd.DataFrame):
        return encode_dataframe_result(data)
    if dataclasses.is_dataclass(data) and type(data).__module__.startswith(_XASSET_PACKAGE):
        return _dto_attributes(data)
    if callable(data):
        return encode_callable(data)
    if hasattr(data, 'to_dict'):
        return data.to_dict()
    raise TypeError(f'Type is not JSON serializable: {type(data).__name__}')


def decode_leg_refs(d: dict) -> dict[str, PriceableImpl]:
    return {k: decode_inst(v) for k, v in d.items()}


def decode_risk_measure_refs(d: dict) -> dict[str, RiskMeasure]:
    return {k: decode_risk_measure(v) for k, v in d.items()}


def decode_result_tuple(results: tuple):
    return tuple(decode_risk_result(r) for r in results)


def decode_basic_bt_measure_dict(results: dict) -> dict[FlowVolBacktestMeasure, dict[dt.date, RiskResultWithData]]:
    return {
        FlowVolBacktestMeasure(k): {dt.date.fromisoformat(d): decode_risk_result_with_data(r) for d, r in v.items()}
        for k, v in results.items()
    }


def decode_basic_bt_transactions(
    results: dict, decode_instruments: bool = True
) -> dict[dt.date, tuple[Transaction, ...]]:
    def to_ccy(s: str) -> Union[Currency, CurrencyName, str]:
        if s in [x.value for x in Currency]:
            return Currency(s)
        elif s in [x.value for x in CurrencyName]:
            return CurrencyName(s)
        else:
            return s

    def transaction(t: dict) -> Transaction:
        t = Transaction._normalise_kwargs(t, strict=False)
        values = {
            'portfolio': decode_inst_tuple(t['portfolio']) if decode_instruments else t['portfolio'],
            'portfolio_price': t.get('portfolio_price'),
            'cost': t.get('cost'),
            'currency': to_ccy(t['currency']) if t.get('currency') else None,
            'direction': TransactionDirection(t['direction']) if t.get('direction') else None,
            'quantity': t.get('quantity'),
        }
        return Transaction(**values) if decode_instruments else _unvalidated(Transaction, **values)

    return {dt.date.fromisoformat(k): tuple(transaction(t) for t in v) for k, v in results.items()}
