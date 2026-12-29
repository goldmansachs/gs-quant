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

import pytest
from pydantic import ValidationError

from gs_quant.api.gs.backtests_xasset.response_datatypes.backtest_datatypes import (
    AdditionalResults,
    AggregateCostModel,
    Configuration,
    CostAggregationType,
    DateConfig,
    FixedCostModel,
    Model,
    ScaledCostModel,
    Trade,
    TradingCosts,
    Transaction,
    TransactionCostConfig,
    TransactionCostScalingType,
    basic_tc_tuple_decoder,
    tcm_decoder,
)
from gs_quant.common import Currency, CurrencyName
from gs_quant.instrument import EqOption


def test_request_types():
    cls = (Transaction, AdditionalResults, DateConfig, Trade, TransactionCostConfig, Configuration)
    for c in cls:
        assert dataclasses.is_dataclass(c)


def test_model_addition():
    f1 = FixedCostModel(1)
    f2 = FixedCostModel(2)
    s1 = ScaledCostModel(10, TransactionCostScalingType.Vega)
    s2 = ScaledCostModel(20, TransactionCostScalingType.Vega)
    s3 = ScaledCostModel(20, TransactionCostScalingType.Delta)
    assert f1 + f2 == FixedCostModel(3)
    assert s1 + s2 == ScaledCostModel(30, TransactionCostScalingType.Vega)
    assert f1 + s1 == AggregateCostModel((f1, s1), CostAggregationType.Sum)
    assert f2 + s2 == AggregateCostModel((f2, s2), CostAggregationType.Sum)
    assert (f1 + s1) + (f2 + s2) == AggregateCostModel((f1, s1, f2, s2), CostAggregationType.Sum)
    assert s1 + s3 == AggregateCostModel((s1, s3), CostAggregationType.Sum)
    assert AggregateCostModel((f1, s1), CostAggregationType.Min) + AggregateCostModel(
        (f2, s2), CostAggregationType.Min
    ) == AggregateCostModel((f1, s1, f2, s2), CostAggregationType.Min)
    with pytest.raises(TypeError):
        s1 + 1
    with pytest.raises(TypeError):
        s1 + 'a'
    with pytest.raises(TypeError):
        s1 + AggregateCostModel((f1,), CostAggregationType.Sum)
    with pytest.raises(TypeError):
        AggregateCostModel((f1, s1), CostAggregationType.Min) + AggregateCostModel((f2, s2), CostAggregationType.Max)


@pytest.mark.parametrize('tag', ('ScaledCostModel', 'scaled_cost_model', 'scaledcostmodel', 'SCALEDCOSTMODEL'))
def test_cost_model_tags_through_trading_costs(tag):
    costs = TradingCosts.from_dict({'entry': {'scalingLevel': 2, 'scalingQuantityType': 'Vega', 'type': tag}})
    assert costs.entry == ScaledCostModel(2.0, TransactionCostScalingType.Vega)
    assert costs.to_dict()['entry']['type'] == 'ScaledCostModel'


def test_cost_model_alias_spellings_are_exact():
    with pytest.raises(ValidationError, match='No Model subclass'):
        TradingCosts.from_dict({'entry': {'type': 'Fixed_Cost_Model'}})


def test_model_needs_a_tag():
    with pytest.raises(ValueError, match='No Model subclass'):
        Model.from_dict({})
    with pytest.raises(TypeError):
        Model()


def test_aggregate_nested_in_aggregate_decodes():
    inner = {
        'models': [{'cost': 1, 'type': 'fixed_cost_model'}],
        'aggregationType': 'Max',
        'type': 'AggregateCostModel',
    }
    outer = AggregateCostModel.from_dict({'models': [inner], 'aggregationType': 'Sum'})
    assert outer.models == (AggregateCostModel((FixedCostModel(1.0),), CostAggregationType.Max),)
    assert AggregateCostModel.from_dict(outer.to_dict()) == outer


def test_cost_model_decoders_wrap_family_dispatch():
    assert tcm_decoder(None) is None
    assert tcm_decoder({'type': 'aggregate_cost_model', 'models': [], 'aggregationType': 'Sum'}) == AggregateCostModel(
        (), CostAggregationType.Sum
    )
    assert basic_tc_tuple_decoder([{'cost': 1, 'type': 'FixedCostModel'}, ScaledCostModel(2)]) == (
        FixedCostModel(1),
        ScaledCostModel(2),
    )
    assert basic_tc_tuple_decoder(None) is None


def test_cost_model_static_type():
    assert FixedCostModel().type == 'FixedCostModel'
    with pytest.raises(TypeError):
        ScaledCostModel(type='FixedCostModel')
    with pytest.raises(TypeError):
        FixedCostModel(1.0, 'FixedCostModel')
    with pytest.raises(ValueError, match='cannot be set'):
        AggregateCostModel((), CostAggregationType.Sum).type = 'FixedCostModel'


def test_cost_model_algebra_keeps_replace_and_hashing():
    model = ScaledCostModel(1, TransactionCostScalingType.Vega)
    assert dataclasses.replace(model, scaling_level=2) == ScaledCostModel(2.0, TransactionCostScalingType.Vega)
    assert hash(model) == hash(ScaledCostModel(1.0, TransactionCostScalingType.Vega))
    model.set_scaling_property('3')
    assert model.scaling_level == 3.0
    with pytest.raises(ValidationError):
        model.set_scaling_property('lots')
    assert len({FixedCostModel(1), FixedCostModel(1.0), FixedCostModel(2)}) == 2


def test_trade_names_legs_only_when_decoding():
    option = EqOption('.SPX', '3m', 'ATMF', 'Call', 'European')
    trade = Trade(legs=(option,))
    assert trade.legs[0] is option and option.name is None
    decoded = Trade.from_dict({'legs': [option.to_dict(), {**option.to_dict(), 'name': 'leg_0'}]})
    assert [leg.name for leg in decoded.legs] == ['leg_1', 'leg_0']
    assert decoded.legs == (option.clone(name='leg_1'), option.clone(name='leg_0'))


def test_trade_quantity_by_date():
    trade = Trade.from_dict({'quantity': {'2021-03-04': 2}})
    assert trade.quantity == {dt.date(2021, 3, 4): 2.0}
    assert Trade(quantity=trade.quantity).quantity == trade.quantity
    assert Trade.from_dict({'quantity': '1.5'}).quantity == 1.5


def test_transaction_currency_decodes_left_to_right():
    assert Transaction((), currency='USD').currency is Currency.USD
    assert Transaction((), currency=CurrencyName.Euro.value).currency is CurrencyName.Euro
    assert Transaction((), currency='not a currency').currency == 'not a currency'


def test_date_config_frequency():
    assert DateConfig(frequency=dt.timedelta(hours=1)).to_dict()['frequency'] == 3600
    assert DateConfig.from_dict({'frequency': 3600}).frequency == dt.timedelta(hours=1)
    assert DateConfig.from_dict({'frequency': '1m'}).frequency == '1m'
