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

import pandas as pd
import pytest
from pandas._testing import assert_series_equal

from gs_quant.api.gs.backtests_xasset.json_encoders.response_datatypes.risk_result_encoders import (
    decode_risk_result,
    map_result_to_datatype,
)
from gs_quant.api.gs.backtests_xasset.response_datatypes.risk_result import (
    RefType,
    RiskResultsByDate,
)
from gs_quant.api.gs.backtests_xasset.response_datatypes.risk_result_datatypes import (
    FloatWithData,
    MatrixWithData,
    StringWithData,
    VectorWithData,
)


def test_map_result_to_datatype():
    assert map_result_to_datatype(5) == FloatWithData
    assert map_result_to_datatype(5.0) == FloatWithData
    assert map_result_to_datatype("abc") == StringWithData
    assert map_result_to_datatype(pd.Series([])) == VectorWithData
    assert map_result_to_datatype(pd.DataFrame([])) == MatrixWithData


@pytest.mark.parametrize(
    'keys, expected_keys',
    [
        (['2024-06-11', '2024-06-12'], (dt.date(2024, 6, 11), dt.date(2024, 6, 12))),
        (
            ['2024-06-11T10:00:00', '2024-06-11T11:00:00'],
            (dt.datetime(2024, 6, 11, 10), dt.datetime(2024, 6, 11, 11)),
        ),
        (
            ['2024-06-11', '2024-06-12T14:30:00+00:00'],
            (dt.date(2024, 6, 11), dt.datetime(2024, 6, 12, 14, 30, tzinfo=dt.timezone.utc)),
        ),
        (
            ['2024-06-12T14:30:00+00:00', '2024-06-11'],
            (dt.datetime(2024, 6, 12, 14, 30, tzinfo=dt.timezone.utc), dt.date(2024, 6, 11)),
        ),
        (
            [dt.date(2024, 6, 11), dt.datetime(2024, 6, 12, 14, 30, tzinfo=dt.timezone.utc)],
            (dt.date(2024, 6, 11), dt.datetime(2024, 6, 12, 14, 30, tzinfo=dt.timezone.utc)),
        ),
    ],
    ids=('daily', 'intraday', 'daily-then-live', 'live-then-daily', 'already-decoded'),
)
def test_decode_risk_result(keys, expected_keys):
    encoded_series_result = {'index': ('a', 'b', 'c'), 'name': 'test', 'values': (1, 2, 3)}
    risk_result = {
        'refs': {'legId': 'uuid_1', 'riskMeasure': 'uuid_2'},
        'result': {k: {'unit': 'EUR', 'result': encoded_series_result, 'type': 'vector'} for k in keys},
    }
    decoded = decode_risk_result(risk_result)
    assert isinstance(decoded, RiskResultsByDate)
    assert decoded.refs == {RefType.LEG_ID: 'uuid_1', RefType.RISK_MEASURE: 'uuid_2'}
    assert isinstance(decoded.result, dict)
    assert tuple(decoded.result) == expected_keys
    for key in expected_keys:
        assert isinstance(decoded.result[key], VectorWithData)
        assert decoded.result[key].unit == 'EUR'
        assert_series_equal(
            decoded.result[key].result,
            pd.Series(data=[1, 2, 3], index=['a', 'b', 'c'], name='test'),
        )
