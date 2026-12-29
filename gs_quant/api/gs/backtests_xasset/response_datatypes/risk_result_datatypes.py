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

from collections.abc import Mapping
from typing import Annotated, Any

import numpy as np
import pandas as pd
import pydantic_core
from pydantic import PlainSerializer, SerializationInfo

from gs_quant.api.gs.backtests_xasset.json_encoders.response_datatypes.risk_result_datatype_encoders import (
    decode_dataframe_result,
    decode_series_result,
    encode_dataframe_result,
    encode_series_result,
)
from gs_quant.base import Polymorphic, _KeepsNones, gs_dataclass, static
from gs_quant.json_convertors import _validator
from gs_quant.priceable import PriceableImpl


def _decoding_mappings(decode):
    def validate(value: Any) -> Any:
        return decode(value) if isinstance(value, Mapping) else value

    return _validator(validate)


def _numpy_item(value: Any) -> Any:
    if isinstance(value, np.generic):
        return value.item()
    raise TypeError(f'Type is not JSON serializable: {type(value).__name__}')


def _encoding(encode):
    def serialize(value: Any, info: SerializationInfo) -> Any:
        out = encode(value)
        return pydantic_core.to_jsonable_python(out, fallback=_numpy_item) if info.mode == 'json' else out

    return PlainSerializer(serialize)


@gs_dataclass(repr=True)
class RiskResultWithData(_KeepsNones):
    _discriminator = {'type': 'type'}

    unit: str | dict | None = None

    def check_can_aggregate(self, other):
        if isinstance(other, RiskResultWithData):
            if self.unit != other.unit:
                raise ValueError(f'Cannot aggregate risk results with different units: {self.unit}, {other.unit}')
        else:
            if not isinstance(other, type(self.result)):
                raise TypeError(f'Incorrect type for other operand {type(other)}')

    def __add__(self, other):
        self.check_can_aggregate(other)
        other_operand = other.result if isinstance(other, RiskResultWithData) else other
        return type(self)(unit=self.unit, result=self.result + other_operand)

    def __radd__(self, other):
        self.check_can_aggregate(other)
        other_operand = other.result if isinstance(other, RiskResultWithData) else other
        return type(self)(unit=self.unit, result=other_operand + self.result)

    def __sub__(self, other):
        self.check_can_aggregate(other)
        other_operand = other.result if isinstance(other, RiskResultWithData) else other
        return type(self)(unit=self.unit, result=self.result - other_operand)

    def __mul__(self, other):
        self.check_can_aggregate(other)
        other_operand = other.result if isinstance(other, RiskResultWithData) else other
        return type(self)(unit=self.unit, result=self.result * other_operand)

    def __rmul__(self, other):
        self.check_can_aggregate(other)
        other_operand = other.result if isinstance(other, RiskResultWithData) else other
        return type(self)(unit=self.unit, result=other_operand * self.result)

    def __truediv__(self, other):
        self.check_can_aggregate(other)
        other_operand = other.result if isinstance(other, RiskResultWithData) else other
        return type(self)(unit=self.unit, result=self.result / other_operand)


@gs_dataclass(repr=True)
class FloatWithData(RiskResultWithData):
    result: float | None = None
    type: str | None = static('float')


@gs_dataclass(repr=True)
class StringWithData(RiskResultWithData):
    result: str | None = None
    type: str | None = static('string')


@gs_dataclass(repr=True)
class VectorWithData(RiskResultWithData):
    result: Annotated[pd.Series, _decoding_mappings(decode_series_result), _encoding(encode_series_result)] | None = (
        None
    )
    type: str | None = static('vector')


@gs_dataclass(repr=True)
class MatrixWithData(RiskResultWithData):
    result: (
        Annotated[pd.DataFrame, _decoding_mappings(decode_dataframe_result), _encoding(encode_dataframe_result)] | None
    ) = None
    type: str | None = static('matrix')


@gs_dataclass(repr=True)
class DefnValuesWithData(RiskResultWithData):
    result: Polymorphic[PriceableImpl] | None = None
    type: str | None = static('defn')


@gs_dataclass(repr=True)
class DictsWithData(RiskResultWithData):
    result: dict | None = None
    type: str | None = static('dict')
