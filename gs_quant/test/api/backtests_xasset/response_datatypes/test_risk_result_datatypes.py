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
import json

import numpy as np
import pandas as pd
import pytest

from gs_quant.api.gs.backtests_xasset.response_datatypes.risk_result_datatypes import (
    DefnValuesWithData,
    DictsWithData,
    FloatWithData,
    MatrixWithData,
    RiskResultWithData,
    StringWithData,
    VectorWithData,
)


def test_request_types():
    cls = (RiskResultWithData, FloatWithData, StringWithData, VectorWithData, MatrixWithData)
    for c in cls:
        assert dataclasses.is_dataclass(c)
        assert issubclass(c, RiskResultWithData)


def test_arithmetics():
    assert FloatWithData(result=2) + FloatWithData(result=3) == FloatWithData(result=5)
    assert FloatWithData(result=2) - FloatWithData(result=3) == FloatWithData(result=-1)
    assert FloatWithData(result=2) * FloatWithData(result=3) == FloatWithData(result=6)
    assert FloatWithData(result=2, unit='EUR') / FloatWithData(result=3, unit='EUR') == FloatWithData(
        result=2 / 3, unit='EUR'
    )
    assert 3.0 + FloatWithData(result=2, unit='EUR') == FloatWithData(result=5, unit='EUR')
    with pytest.raises(TypeError):
        FloatWithData(result=2) + 'a'
    with pytest.raises(ValueError):
        FloatWithData(result=2, unit='EUR') + FloatWithData(result=3, unit='USD')

    assert StringWithData(result='ab') + StringWithData(result='cd') == StringWithData(result='abcd')
    assert StringWithData(result='ab') + 'cd' == StringWithData(result='abcd')


def test_float_result_is_stored_as_a_float():
    result = FloatWithData(result=2, unit='EUR')
    assert type(result.result) is float
    with pytest.raises(TypeError):
        3 + result


def test_unit_can_be_the_dict_pricing_returns():
    unit = {'United States Dollar': 1.0}
    assert FloatWithData(result=1.5, unit=unit).unit == unit
    assert RiskResultWithData.from_dict({'type': 'float', 'result': 1.5, 'unit': unit}) == FloatWithData(
        result=1.5, unit=unit
    )


def test_family_dispatch_by_static_type():
    assert RiskResultWithData.from_dict({'type': 'Vector', 'result': None}) == VectorWithData()
    assert type(RiskResultWithData.from_dict({'type': 'defn'})) is DefnValuesWithData
    assert RiskResultWithData.from_dict({'type': 'dict', 'result': {'a': 1}}) == DictsWithData(result={'a': 1})
    with pytest.raises(ValueError, match='No RiskResultWithData subclass'):
        RiskResultWithData.from_dict({})
    with pytest.raises(ValueError, match='No RiskResultWithData subclass'):
        RiskResultWithData.from_dict({'type': 'float_with_data'})


def test_static_type():
    assert 'type' not in {f.name for f in dataclasses.fields(FloatWithData) if f.init}
    with pytest.raises(TypeError):
        FloatWithData(type='string')
    with pytest.raises(TypeError):
        FloatWithData('EUR', 1.0, 'string')
    with pytest.raises(ValueError, match='cannot be set'):
        FloatWithData().type = 'string'
    assert FloatWithData.from_dict({'type': 'string', 'result': 1}).type == 'float'


def test_none_pandas_results_serialise():
    assert VectorWithData().to_dict() == {'unit': None, 'result': None, 'type': 'vector'}
    assert json.loads(MatrixWithData().to_json()) == {'unit': None, 'result': None, 'type': 'matrix'}


def test_pandas_results_serialise_as_json():
    series = pd.Series(np.array([1, 2]), index=[dt.date(2024, 6, 12), dt.date(2024, 6, 13)], name='pv')
    assert json.loads(VectorWithData(result=series).to_json())['result'] == {
        'index': ['2024-06-12', '2024-06-13'],
        'name': 'pv',
        'values': [1, 2],
    }
    frame = pd.DataFrame(np.array([[1.5, 2.5]]), columns=['a', 'b'])
    assert json.loads(MatrixWithData(result=frame).to_json())['result'] == {
        'index': [0],
        'columns': ['a', 'b'],
        'values': [[1.5, 2.5]],
    }
