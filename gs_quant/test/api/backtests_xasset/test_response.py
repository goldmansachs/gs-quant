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

import copy
import dataclasses
import datetime as dt
import json
import warnings

import pytest

from gs_quant.api.gs.backtests_xasset.response import (
    BacktestResponse,
    BasicBacktestResponse,
    GenericBacktestResponse,
    RiskResponse,
)
from gs_quant.api.gs.backtests_xasset.response_datatypes.backtest_datatypes import (
    AdditionalResults,
    TradeEvent,
    Transaction,
    TransactionDirection,
)
from gs_quant.api.gs.backtests_xasset.response_datatypes.risk_result import (
    RefType,
    RiskResultsByDate,
    RiskResultsError,
)
from gs_quant.api.gs.backtests_xasset.response_datatypes.risk_result_datatypes import FloatWithData
from gs_quant.backtests.strategy import Strategy
from gs_quant.common import Currency
from gs_quant.instrument import EqOption, Instrument, IRSwap
from gs_quant.risk import Price
from gs_quant.target.backtests import FlowVolBacktestMeasure
from gs_quant.test import dataclass_test_utils as utils

pytestmark = pytest.mark.filterwarnings('ignore:.*value of non-optional type:RuntimeWarning')

DAY = dt.date(2025, 5, 1)


def _option(name=None) -> EqOption:
    return EqOption('.SPX', dt.date(2025, 12, 19), 5000.0, 'Call', 'European', number_of_options=1.0, name=name)


def _wire_backtest_response() -> dict:
    option = _option().to_dict(encode_json=True)
    return {
        'measures': {'PNL': {DAY.isoformat(): {'unit': None, 'result': 1.5, 'type': 'float'}}},
        'portfolio': {DAY.isoformat(): [option]},
        'transactions': {
            DAY.isoformat(): [
                {
                    'portfolio': [option],
                    'portfolio_price': 100,
                    'cost': 0.5,
                    'currency': 'USD',
                    'direction': 'Entry',
                    'quantity': 25,
                }
            ]
        },
        'strategy': utils.eleven_trigger_strategy().to_dict(),
        'additional_results': {
            'hedges': {DAY.isoformat(): [option]},
            'hedge_pnl': {DAY.isoformat(): 2.5},
            'no_of_calculations': 3,
            'trade_events': {DAY.isoformat(): [{'direction': 'Exit', 'price': 1.5, 'trade_id': 't1'}]},
            'hedge_events': {},
        },
    }


def _named_backtest_response() -> BacktestResponse:
    return BacktestResponse(
        measures={FlowVolBacktestMeasure.PNL: {DAY: FloatWithData(result=1.5)}},
        portfolio={DAY: (_option('Action1_option'),)},
        transactions={DAY: (Transaction((_option('Action1_option'),), 100, 0.5, 'USD', 'Entry', 25),)},
        strategy=utils.eleven_trigger_strategy(),
        additional_results=AdditionalResults(
            hedges={DAY: (_option('hedge_0'),)},
            hedge_pnl={DAY: 2.5},
            trade_events={DAY: (TradeEvent('Entry', 1.0),)},
            hedge_events={},
        ),
    )


def _named_risk_response() -> RiskResponse:
    return RiskResponse(
        legRefs={'leg_a': IRSwap('Pay', '10y', 'USD', name='my_swap')},
        riskMeasureRefs={'measure_a': Price},
        results=(
            RiskResultsByDate(
                {RefType.LEG_ID: 'leg_a', RefType.RISK_MEASURE: 'measure_a'}, {DAY: FloatWithData(result=1.0)}
            ),
            RiskResultsError({RefType.LEG_ID: 'leg_a'}, 'failed', 'trace'),
        ),
    )


def test_response_types():
    cls = (RiskResponse, BacktestResponse, BasicBacktestResponse, GenericBacktestResponse)
    for c in cls:
        assert dataclasses.is_dataclass(c)
    # Verify backward compatibility aliases
    assert BasicBacktestResponse is BacktestResponse
    assert GenericBacktestResponse is BacktestResponse


def test_custom_decoding_with_instruments():
    response = BacktestResponse.from_dict_custom(_wire_backtest_response())
    assert type(response.portfolio[DAY][0]) is EqOption
    transaction = response.transactions[DAY][0]
    assert type(transaction.portfolio[0]) is EqOption
    assert (transaction.portfolio_price, transaction.currency, transaction.direction) == (
        100.0,
        Currency.USD,
        TransactionDirection.Entry,
    )
    assert type(response.strategy) is Strategy
    assert response.additional_results.hedge_pnl == {DAY: 2.5}
    assert response.additional_results.trade_events == {DAY: (TradeEvent('Exit', 1.5, 't1'),)}


def test_custom_decoding_keeps_raw_instruments():
    payload = _wire_backtest_response()
    response = BacktestResponse.from_dict_custom(copy.deepcopy(payload), decode_instruments=False)
    raw_option = payload['portfolio'][DAY.isoformat()][0]
    assert response.portfolio == {DAY: [raw_option]}
    transaction = response.transactions[DAY][0]
    assert transaction.portfolio == [raw_option]
    assert (transaction.portfolio_price, transaction.quantity) == (100, 25)
    assert type(transaction.portfolio_price) is int
    assert response.additional_results.hedges == {DAY: [raw_option]}
    assert response.additional_results.hedge_pnl == {DAY.isoformat(): 2.5}
    assert type(response.strategy) is Strategy
    with warnings.catch_warnings():
        warnings.simplefilter('error', UserWarning)
        encoded = response.to_dict()
        assert encoded['portfolio'] == {DAY: [raw_option]}
        assert encoded['transactions'][DAY][0]['portfolio'] == [raw_option]
        assert json.loads(response.to_json())['additionalResults']['hedges'] == {DAY.isoformat(): [raw_option]}


def test_custom_decoding_reads_both_key_spellings():
    response = _named_backtest_response()
    camel = response.to_dict(encode_json=True)
    assert 'additionalResults' in camel
    undecoded = BacktestResponse.from_dict_custom(camel, decode_instruments=False)
    assert undecoded.transactions[DAY][0].portfolio_price == 100.0
    assert undecoded.additional_results.hedge_pnl == {DAY.isoformat(): 2.5}
    assert BacktestResponse.from_dict_custom(camel).to_dict() == response.to_dict()


def test_construction_from_decoded_values_keeps_them():
    response = BacktestResponse.from_dict_custom(_wire_backtest_response())
    rebuilt = BasicBacktestResponse(measures=response.measures, portfolio=response.portfolio)
    assert rebuilt.measures == response.measures
    assert rebuilt.portfolio[DAY][0] is response.portfolio[DAY][0]
    risk = _named_risk_response()
    again = RiskResponse(legRefs=risk.legRefs, results=risk.results)
    assert again.legRefs['leg_a'] is risk.legRefs['leg_a']
    assert again.results == risk.results
    assert again.legRefs['leg_a'].name == 'my_swap'


def test_responses_with_named_instruments_round_trip():
    for response in (_named_backtest_response(), _named_risk_response()):
        cls = type(response)
        assert cls.from_dict(response.to_dict()).to_dict() == response.to_dict()
        assert json.loads(cls.from_json(response.to_json()).to_json()) == json.loads(response.to_json())
    legs = _named_risk_response().to_dict()['legRefs']
    assert legs == {'leg_a': IRSwap('Pay', '10y', 'USD').to_dict()}


def _shape_backtest_response(response: BacktestResponse) -> BacktestResponse:
    response.portfolio = {k: tuple(i.to_dict() for i in v) for k, v in response.portfolio.items()}
    response.additional_results.hedges = {
        k: tuple(i.to_dict() for i in v) for k, v in response.additional_results.hedges.items()
    }
    for transactions in response.transactions.values():
        for t in transactions:
            t.portfolio = tuple(i.to_dict() if isinstance(i, Instrument) else i for i in t.portfolio)
    response.strategy = response.strategy.to_dict()
    return response


def _shape_risk_response(response: RiskResponse) -> RiskResponse:
    response.legRefs = {
        k: {**v.to_dict(), 'properties': {**v.to_dict().get('properties', {}), 'name': v.name}}
        for k, v in response.legRefs.items()
    }
    return response


def test_shaping_by_assigning_encoded_values_keeps_the_payload():
    expected = _named_backtest_response().to_dict()
    shaped = _shape_backtest_response(_named_backtest_response())
    assert type(shaped.portfolio[DAY][0]) is EqOption
    assert type(shaped.strategy) is Strategy
    assert shaped.to_dict() == expected
    assert json.loads(shaped.to_json()) == json.loads(_named_backtest_response().to_json())
    risk = _named_risk_response()
    assert _shape_risk_response(_named_risk_response()).to_dict() == risk.to_dict()


def test_serializable_is_a_no_op():
    response = _named_risk_response()
    expected = response.to_dict()
    assert response.serializable() is response
    assert response.to_dict() == expected
    assert type(response.legRefs['leg_a']) is IRSwap


def test_risk_response_decodes_by_shape():
    response = RiskResponse.from_dict(
        {
            'legRefs': {'leg_a': IRSwap('Pay', '10y', 'USD').to_dict(encode_json=True), 'leg_b': {}},
            'riskMeasureRefs': {'measure_a': {'name': 'Price', 'measureType': 'PV'}},
            'results': [
                {
                    'refs': {'legId': 'leg_a', 'riskMeasure': 'measure_a'},
                    'result': {'2024-06-11T10:00:00': {'type': 'float', 'result': 1}},
                },
                {'refs': {'legId': 'leg_b'}, 'error': 'failed', 'trace_id': 'trace'},
            ],
        }
    )
    assert type(response.legRefs['leg_a']) is IRSwap and response.legRefs['leg_b'] is None
    assert response.riskMeasureRefs == {'measure_a': Price}
    by_date, error = response.results
    assert by_date.result == {dt.datetime(2024, 6, 11, 10): FloatWithData(result=1.0)}
    assert (type(error), error.trace_id) == (RiskResultsError, 'trace')
    assert response.to_dict()['results'][1] == {
        'refs': {RefType.LEG_ID: 'leg_b'},
        'error': 'failed',
        'traceId': 'trace',
    }
