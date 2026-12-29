"""
Copyright 2018 Goldman Sachs.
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

import json
import pathlib

import pytest
from pandas.testing import assert_frame_equal, assert_series_equal
from pydantic import ValidationError

from gs_quant.api.gs.backtests_xasset.json_encoders.response_encoders import encode_response_obj
from gs_quant.api.gs.backtests_xasset.response import BacktestResponse, RiskResponse
from gs_quant.api.gs.backtests_xasset.response_datatypes.backtest_datatypes import Transaction
from gs_quant.api.gs.backtests_xasset.response_datatypes.risk_result_datatypes import MatrixWithData, VectorWithData
from gs_quant.instrument import Instrument
from gs_quant.test.api.backtests_xasset import wire_samples as samples

orjson = pytest.importorskip('orjson')

pytestmark = pytest.mark.filterwarnings('ignore:.*value of non-optional type:RuntimeWarning')

WIRE = pathlib.Path(__file__).parent / 'resources' / 'wire'
OPTION = orjson.OPT_PASSTHROUGH_DATACLASS | orjson.OPT_SERIALIZE_NUMPY | orjson.OPT_NON_STR_KEYS
RESPONSES = {
    'backtest_response': samples.backtest_response,
    'risk_response': samples.risk_response,
    'resolved_instrument_response': samples.resolved_instrument_response,
}


def _render(response) -> bytes:
    return orjson.dumps(response, option=OPTION, default=encode_response_obj)


def _today(name: str) -> bytes:
    return (WIRE / f'{name}.json').read_bytes().rstrip(b'\n')


def _unnamed(instruments) -> tuple:
    return tuple(i.clone(name=None) for i in instruments)


def _shape_like_today(response):
    if isinstance(response, RiskResponse):
        response.legRefs = {
            k: {**v.to_dict(), 'properties': {**v.to_dict().get('properties', {}), 'name': v.name}}
            for k, v in response.legRefs.items()
        }
        return response.serializable()
    response.portfolio = {k: tuple(i.to_dict() for i in v) for k, v in response.portfolio.items()}
    response.additional_results.hedges = {
        k: tuple(i.to_dict() for i in v) for k, v in response.additional_results.hedges.items()
    }
    for transactions in response.transactions.values():
        for t in transactions:
            t.portfolio = tuple(i.to_dict() if isinstance(i, Instrument) else i for i in t.portfolio)
    response.strategy = response.strategy.to_dict()
    return response


@pytest.mark.parametrize('name', RESPONSES)
def test_encoder_writes_todays_payload(name):
    assert _render(RESPONSES[name]()) == _today(name)


@pytest.mark.parametrize('name', RESPONSES)
def test_shaping_before_encoding_changes_nothing(name):
    assert _render(_shape_like_today(RESPONSES[name]())) == _today(name)


def test_encoder_keeps_its_other_conversions():
    assert encode_response_obj(min) == {'module': 'builtins', 'qualname': 'min'}
    assert encode_response_obj(samples.swap()) == samples.swap().to_dict()
    with pytest.raises(TypeError, match='Type is not JSON serializable: object'):
        encode_response_obj(object())


def _assert_backtest_values(decoded: BacktestResponse):
    expected = samples.backtest_response()
    assert decoded.measures == expected.measures
    assert decoded.portfolio == {k: _unnamed(v) for k, v in expected.portfolio.items()}
    assert decoded.transactions == {
        k: tuple(Transaction(**{**vars(t), 'portfolio': _unnamed(t.portfolio)}) for t in v)
        for k, v in expected.transactions.items()
    }
    assert decoded.strategy == expected.strategy
    hedges = {k: _unnamed(v) for k, v in expected.additional_results.hedges.items()}
    assert decoded.additional_results == type(expected.additional_results)(
        **{**vars(expected.additional_results), 'hedges': hedges}
    )


def test_backtest_wire_decodes_to_the_original_values():
    payload = json.loads(_today('backtest_response'))
    _assert_backtest_values(BacktestResponse.from_dict(payload))
    _assert_backtest_values(BacktestResponse.from_dict_custom(payload))


def test_backtest_wire_decodes_without_instruments():
    payload = json.loads(_today('backtest_response'))
    decoded = BacktestResponse.from_dict_custom(json.loads(_today('backtest_response')), decode_instruments=False)
    expected = samples.backtest_response()
    first = samples.FIRST.isoformat()
    assert decoded.measures == expected.measures
    assert decoded.portfolio == {samples.FIRST: payload['portfolio'][first], samples.SECOND: []}
    assert [t.portfolio for t in decoded.transactions[samples.FIRST]] == [
        t['portfolio'] for t in payload['transactions'][first]
    ]
    assert decoded.transactions[samples.FIRST][0].portfolio_price == 51.5
    assert decoded.strategy == expected.strategy
    assert decoded.additional_results.hedges == {samples.FIRST: payload['additional_results']['hedges'][first]}
    assert decoded.additional_results.hedge_pnl == payload['additional_results']['hedge_pnl']
    assert decoded.additional_results.trade_events == expected.additional_results.trade_events
    assert _render(decoded) == _today('backtest_response')


def test_risk_wire_decodes_to_the_original_values():
    decoded = RiskResponse.from_dict(json.loads(_today('risk_response')))
    expected = samples.risk_response()
    assert decoded.legRefs == expected.legRefs
    assert [leg.name for leg in decoded.legRefs.values()] == ['swap_leg', None]
    assert decoded.riskMeasureRefs == expected.riskMeasureRefs
    assert decoded.results[0] == expected.results[0]
    assert decoded.results[2:] == expected.results[2:]
    pandas_results, expected_pandas = decoded.results[1], expected.results[1]
    assert pandas_results.refs == expected_pandas.refs
    assert list(pandas_results.result) == list(expected_pandas.result)
    vector, matrix = pandas_results.result.values()
    expected_vector, expected_matrix = expected_pandas.result.values()
    assert isinstance(vector, VectorWithData) and isinstance(matrix, MatrixWithData)
    assert_series_equal(vector.result, expected_vector.result, check_index_type=False)
    assert_frame_equal(matrix.result, expected_matrix.result, check_index_type=False)
    assert _render(decoded) == _today('risk_response')


def test_resolved_instrument_results_keep_todays_undecodable_shape():
    payload = json.loads(_today('resolved_instrument_response'))
    resolved = payload['results'][0]['result'][samples.FIRST.isoformat()]['result']
    assert resolved['name'] == 'swap_leg' and 'asset_class' not in resolved and 'type_' not in resolved
    with pytest.raises(ValidationError, match='assetClass/asset_class not specified'):
        RiskResponse.from_dict(payload)
