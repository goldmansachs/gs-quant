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

import dataclasses
import datetime as dt
import json

import pandas as pd
import pytest
from pandas.testing import assert_frame_equal, assert_series_equal

from gs_quant.api.gs.backtests_xasset.request import BasicBacktestRequest, GenericBacktestRequest, RiskRequest
from gs_quant.api.gs.backtests_xasset.response import BacktestResponse, RiskResponse
from gs_quant.api.gs.backtests_xasset.response_datatypes.backtest_datatypes import (
    AdditionalResults,
    AggregateCostModel,
    Configuration,
    CostAggregationType,
    DateConfig,
    ExpiryDateMode,
    FixedCostModel,
    HedgeRiskMeasure,
    Model,
    RiskProviderEnum,
    RiskRequestParameters,
    RollDateMode,
    ScaledCostModel,
    StrategyHedge,
    Trade,
    TradeEvent,
    TradingCosts,
    Transaction,
    TransactionCostConfig,
    TransactionCostScalingType,
    TransactionDirection,
)
from gs_quant.api.gs.backtests_xasset.response_datatypes.risk_result import (
    RefType,
    RiskResults,
    RiskResultsByDate,
    RiskResultsError,
)
from gs_quant.api.gs.backtests_xasset.response_datatypes.risk_result_datatypes import (
    DefnValuesWithData,
    DictsWithData,
    FloatWithData,
    MatrixWithData,
    RiskResultWithData,
    StringWithData,
    VectorWithData,
)
from gs_quant.common import Currency, PricingLocation
from gs_quant.instrument import EqOption, IRSwap
from gs_quant.risk import DollarPrice, IRDelta, Price
from gs_quant.target.backtests import BacktestTradingQuantityType, EquityMarketModel, FlowVolBacktestMeasure
from gs_quant.test import dataclass_test_utils as utils

pytestmark = [
    pytest.mark.filterwarnings('ignore:.*value of non-optional type:RuntimeWarning'),
    pytest.mark.filterwarnings('error:Pydantic serializer warnings'),
]

FIRST, SECOND = dt.date(2021, 3, 4), dt.date(2021, 3, 5)


def _option() -> EqOption:
    return EqOption('.SPX', dt.date(2021, 6, 18), 'ATMF', 'Call', 'European', number_of_options=10.0)


def _swap() -> IRSwap:
    return IRSwap('Pay', '10y', 'USD', fixed_rate=0.01)


def _trade_event() -> TradeEvent:
    return TradeEvent(TransactionDirection.Exit, 1.5, 'trade_1')


def _risk_results_by_date() -> RiskResultsByDate:
    return RiskResultsByDate(
        {RefType.LEG_ID: 'leg', RefType.RISK_MEASURE: 'measure'},
        {FIRST: FloatWithData('USD', 1.5), SECOND: StringWithData(None, 'abc')},
    )


def _transaction() -> Transaction:
    return Transaction((_option(),), 51.5, 0.5, Currency.USD, TransactionDirection.Entry, 2.0)


def _risk_measure_refs() -> dict:
    return {'price': Price, 'dollar': DollarPrice, 'delta': IRDelta(currency='USD', aggregation_level='Type')}


def _additional_results() -> AdditionalResults:
    return AdditionalResults({FIRST: (_option(),)}, {FIRST: 1.5}, 3, {FIRST: (_trade_event(),)}, {SECOND: ()})


SAMPLES = {
    DateConfig: DateConfig(FIRST, SECOND, '1m', 'NYC'),
    Trade: Trade((_option(),), '1m', (FIRST,), '3m', (SECOND,), {FIRST: 2.0}, BacktestTradingQuantityType.notional),
    FixedCostModel: FixedCostModel(1.5),
    ScaledCostModel: ScaledCostModel(2.0, TransactionCostScalingType.Vega),
    AggregateCostModel: AggregateCostModel(
        (FixedCostModel(1.0), AggregateCostModel((ScaledCostModel(1.0),), CostAggregationType.Max)),
        CostAggregationType.Sum,
    ),
    Model: ScaledCostModel(3.0, TransactionCostScalingType.Delta),
    TradingCosts: TradingCosts(ScaledCostModel(1.0), FixedCostModel(2.0)),
    TransactionCostConfig: TransactionCostConfig(TradingCosts(), TradingCosts(exit=FixedCostModel(1.0))),
    RiskRequestParameters: RiskRequestParameters(
        ExpiryDateMode.Listed, EquityMarketModel.SFK, RiskProviderEnum.EqVolRiskProvider
    ),
    Configuration: Configuration(
        PricingLocation.NYC, EquityMarketModel.SFK, True, RollDateMode.Listed, ExpiryDateMode.OTC, True, Currency.EUR
    ),
    StrategyHedge: StrategyHedge(HedgeRiskMeasure.Delta, '1w', 50.0),
    RiskRequest: RiskRequest(
        FIRST,
        SECOND,
        dt.timedelta(hours=1),
        (FIRST, dt.datetime(2021, 3, 4, 10, 30)),
        (_swap(),),
        (Price,),
        RiskRequestParameters(risk_provider=RiskProviderEnum.Default),
        True,
    ),
    BasicBacktestRequest: BasicBacktestRequest(
        DateConfig(FIRST, SECOND),
        (Trade((_option(),), '1m', (FIRST,), '1m', None, 1.0),),
        (FlowVolBacktestMeasure.PNL,),
        TransactionCostConfig(TradingCosts()),
        Configuration(),
        StrategyHedge(),
        RiskProviderEnum.Default,
    ),
    GenericBacktestRequest: GenericBacktestRequest(
        utils.eleven_trigger_strategy(), (FIRST, SECOND), Configuration(result_currency=Currency.USD), (Price,)
    ),
    Transaction: _transaction(),
    TradeEvent: _trade_event(),
    AdditionalResults: _additional_results(),
    RiskResults: RiskResults({RefType.LEG_ID: 'leg'}),
    RiskResultsByDate: _risk_results_by_date(),
    RiskResultsError: RiskResultsError({RefType.LEG_ID: 'leg'}, 'failed', 'trace'),
    RiskResultWithData: DictsWithData(None, {'a': 1.0}),
    FloatWithData: FloatWithData('USD', 1.5),
    StringWithData: StringWithData(None, 'abc'),
    VectorWithData: VectorWithData('USD', pd.Series([1.0, 2.0], index=[FIRST, SECOND], name='pv')),
    MatrixWithData: MatrixWithData(None, pd.DataFrame([[1.0, 2.0]], index=[FIRST], columns=['a', 'b'])),
    DefnValuesWithData: DefnValuesWithData(None, _swap()),
    DictsWithData: DictsWithData(None, {'a': 1.0}),
    RiskResponse: RiskResponse({'leg': _swap()}, _risk_measure_refs(), (_risk_results_by_date(),)),
    BacktestResponse: BacktestResponse(
        {FlowVolBacktestMeasure.PNL: {FIRST: FloatWithData(None, 1.5)}},
        {FIRST: (_option(),)},
        {FIRST: (_transaction(),)},
        utils.eleven_trigger_strategy(),
        _additional_results(),
    ),
}


def _id(cls) -> str:
    return cls.__name__


def test_samples_cover_every_dto():
    assert len(SAMPLES) == 29
    assert all(dataclasses.is_dataclass(cls) and isinstance(sample, cls) for cls, sample in SAMPLES.items())


def _without_leg_names(value):
    if isinstance(value, (Trade, RiskRequest)):
        assert [leg.name for leg in value.legs] == [f'leg_{i}' for i in range(len(value.legs))]
        return dataclasses.replace(value, legs=tuple(leg.clone(name=None) for leg in value.legs))
    if isinstance(value, BasicBacktestRequest):
        return dataclasses.replace(value, trades=tuple(_without_leg_names(t) for t in value.trades))
    return value


def _assert_same_values(cls, decoded, sample):
    if isinstance(sample, VectorWithData):
        assert_series_equal(decoded.result, sample.result, check_index_type=False)
    elif isinstance(sample, MatrixWithData):
        assert_frame_equal(decoded.result, sample.result, check_index_type=False)
    else:
        assert _without_leg_names(decoded) == sample


@pytest.mark.parametrize('cls', SAMPLES, ids=_id)
def test_from_dict_round_trip(cls):
    sample = SAMPLES[cls]
    decoded = cls.from_dict(sample.to_dict())
    assert type(decoded) is type(sample)
    assert decoded.to_dict() == sample.to_dict()
    _assert_same_values(cls, decoded, sample)


@pytest.mark.parametrize('cls', SAMPLES, ids=_id)
def test_from_json_round_trip(cls):
    sample = SAMPLES[cls]
    decoded = cls.from_json(sample.to_json())
    assert type(decoded) is type(sample)
    assert json.loads(decoded.to_json()) == json.loads(sample.to_json())
    _assert_same_values(cls, decoded, sample)


def test_risk_measure_refs_keep_names_and_parameters():
    refs = _risk_measure_refs()
    response = RiskResponse(riskMeasureRefs=refs)
    assert response.to_dict()['riskMeasureRefs']['price'] == {'measureType': Price.measure_type, 'name': 'Price'}
    for decoded in (RiskResponse.from_dict(response.to_dict()), RiskResponse.from_json(response.to_json())):
        assert decoded.riskMeasureRefs == refs
        assert [m.name for m in decoded.riskMeasureRefs.values()] == ['Price', 'DollarPrice', 'IRDelta']
        assert decoded.riskMeasureRefs['delta'].parameters == refs['delta'].parameters


def test_nulls_are_kept_where_2x_wrote_them():
    assert DateConfig().to_dict() == {'startDate': None, 'endDate': None, 'frequency': '1b', 'holidayCalendar': None}
    assert RiskRequest().to_dict() == {}
    assert Configuration().to_dict() == {'cashAccrual': False, 'combineRollSignalEntries': False}
    assert json.loads(TradingCosts().to_json()) == {'entry': {'cost': 0.0, 'type': 'FixedCostModel'}, 'exit': None}
    request = BasicBacktestRequest(DateConfig(), (), ())
    assert set(request.to_dict()) == {'dates', 'trades', 'measures'}
    assert FloatWithData().to_dict() == {'unit': None, 'result': None, 'type': 'float'}


def test_nested_instruments_drop_their_own_nulls():
    leg = Trade((_option(),)).to_dict()['legs'][0]
    assert None not in leg.values()
    assert leg['assetClass'] is not None


def test_orjson_dumps_responses_by_attribute_name():
    orjson = pytest.importorskip('orjson')
    option = orjson.OPT_NON_STR_KEYS | orjson.OPT_SERIALIZE_NUMPY
    assert orjson.loads(orjson.dumps(FloatWithData(result=1.5), option=option)) == {
        'unit': None,
        'result': 1.5,
        'type': 'float',
    }
    response = BacktestResponse({FlowVolBacktestMeasure.PNL: {FIRST: FloatWithData(result=1.5)}})
    assert orjson.loads(orjson.dumps(response, option=option)) == {
        'measures': {'PNL': {'2021-03-04': {'unit': None, 'result': 1.5, 'type': 'float'}}},
        'portfolio': None,
        'transactions': None,
        'strategy': None,
        'additional_results': None,
    }
    assert orjson.loads(orjson.dumps(FixedCostModel(2.0)))['type'] == 'FixedCostModel'
