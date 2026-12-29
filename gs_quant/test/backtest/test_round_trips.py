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

import copy
import datetime as dt
import json
import pickle

import pandas as pd
import pytest
from pydantic import ValidationError

import gs_quant.backtests.actions as actions_module
from gs_quant.backtests.actions import (
    Action,
    AddScaledTradeAction,
    AddTradeAction,
    AddWeightedTradeAction,
    EarlyExitPositionLimitScaledAction,
    EnterPositionQuantityScaledAction,
    ExitAllPositionsAction,
    ExitPositionAction,
    ExitTradeAction,
    HedgeAction,
    ScalingActionType,
)
from gs_quant.backtests.backtest_objects import (
    AggregateTransactionModel,
    CashAccrualModel,
    ConstantCashAccrualModel,
    ConstantTransactionModel,
    DataCashAccrualModel,
    OisFixingCashAccrualModel,
    PnlAttribute,
    PnlDefinition,
    ScaledTransactionModel,
    TransactionAggType,
    TransactionModel,
)
from gs_quant.backtests.backtest_utils import CustomDuration
from gs_quant.backtests.data_sources import DataSource, GenericDataSource, GsDataSource, MissingDataStrategy
from gs_quant.backtests.strategy import Strategy
from gs_quant.backtests.triggers import (
    AggregateTrigger,
    AggregateTriggerRequirements,
    AggType,
    DateTrigger,
    DateTriggerRequirements,
    EventTrigger,
    EventTriggerRequirements,
    IntradayPeriodicTrigger,
    IntradayTriggerRequirements,
    MeanReversionTrigger,
    MeanReversionTriggerRequirements,
    MktTrigger,
    MktTriggerRequirements,
    NotTrigger,
    NotTriggerRequirements,
    PeriodicTrigger,
    PeriodicTriggerRequirements,
    PortfolioTrigger,
    PortfolioTriggerRequirements,
    RiskTriggerRequirements,
    StrategyRiskTrigger,
    TradeCountTrigger,
    TradeCountTriggerRequirements,
    Trigger,
    TriggerDirection,
    TriggerRequirements,
)
from gs_quant.base import gs_dataclass, static
from gs_quant.instrument import FXForward
from gs_quant.markets.portfolio import Portfolio
from gs_quant.risk import DollarPrice, FXDelta, FXDeltaLocalCcy, FXSpot
from gs_quant.risk.transform import ResultWithInfoAggregator
from gs_quant.test import dataclass_test_utils as utils

D1, D2, D3 = dt.date(2021, 3, 4), dt.date(2021, 6, 4), dt.date(2021, 4, 1)


def _gs_data_source():
    return GsDataSource('DATASET', 'ASSET', D1, D2, 'price')


def _generic_data_source():
    return GenericDataSource(pd.Series({D1: 0.98, D3: 1.0, D2: 1.04}), MissingDataStrategy.fill_forward)


def _scaled_cost():
    return ScaledTransactionModel(FXDelta(aggregation_level='type'), 0.1)


def _aggregate_cost():
    return AggregateTransactionModel(
        (ConstantTransactionModel(2), AggregateTransactionModel((ScaledTransactionModel('notional_amount', 0.1),))),
        TransactionAggType.MAX,
    )


def _periodic():
    return PeriodicTriggerRequirements(D1, D2, '1m', (D3,))


def _add_trade():
    return AddTradeAction(utils.fx_option(), '1m', 'AddTrade', _scaled_cost(), None, (D3,))


REQUIREMENTS = {
    PeriodicTriggerRequirements: _periodic,
    IntradayTriggerRequirements: lambda: IntradayTriggerRequirements(dt.time(9, 30), dt.time(10, 30), 15.0),
    MktTriggerRequirements: lambda: MktTriggerRequirements(_generic_data_source(), 1.1, TriggerDirection.BELOW),
    RiskTriggerRequirements: lambda: RiskTriggerRequirements(
        DollarPrice, -1.5, TriggerDirection.ABOVE, ResultWithInfoAggregator(risk_col='value')
    ),
    AggregateTriggerRequirements: lambda: AggregateTriggerRequirements(
        (_periodic(), DateTriggerRequirements((D1,))), AggType.ANY_OF
    ),
    NotTriggerRequirements: lambda: NotTriggerRequirements(_periodic()),
    DateTriggerRequirements: lambda: DateTriggerRequirements((D1, dt.datetime(2021, 3, 5, 9, 30)), True),
    PortfolioTriggerRequirements: lambda: PortfolioTriggerRequirements('len', 2.0, TriggerDirection.EQUAL),
    MeanReversionTriggerRequirements: lambda: MeanReversionTriggerRequirements(_gs_data_source(), 1.5, 3, 5),
    TradeCountTriggerRequirements: lambda: TradeCountTriggerRequirements(3.0, TriggerDirection.ABOVE),
    EventTriggerRequirements: lambda: EventTriggerRequirements('CPI', 1, 'US', 'USD', ('source',), D1, D2),
}
TRIGGERS = {
    PeriodicTrigger: PeriodicTriggerRequirements,
    IntradayPeriodicTrigger: IntradayTriggerRequirements,
    MktTrigger: MktTriggerRequirements,
    StrategyRiskTrigger: RiskTriggerRequirements,
    AggregateTrigger: AggregateTriggerRequirements,
    NotTrigger: NotTriggerRequirements,
    DateTrigger: DateTriggerRequirements,
    PortfolioTrigger: PortfolioTriggerRequirements,
    MeanReversionTrigger: MeanReversionTriggerRequirements,
    TradeCountTrigger: TradeCountTriggerRequirements,
    EventTrigger: EventTriggerRequirements,
}
ACTIONS = {
    AddTradeAction: _add_trade,
    AddScaledTradeAction: lambda: AddScaledTradeAction(
        utils.fx_option(),
        dt.timedelta(days=5),
        'AddScaled',
        ScalingActionType.risk_measure,
        FXDelta(aggregation_level='type'),
        {D1: 2.0, D2: 3},
        _aggregate_cost(),
        ConstantTransactionModel(1),
        (D3,),
        {D1: utils.irswap(), D2: Portfolio((utils.fx_option(),), name='dated')},
    ),
    AddWeightedTradeAction: lambda: AddWeightedTradeAction(
        Portfolio((utils.fx_option(), utils.irswap()), name='weighted'),
        CustomDuration(('3m', D2, dt.timedelta(hours=1)), min),
        'AddWeighted',
        FXDelta,
        5e4,
        ScaledTransactionModel('notional_amount', 0.1),
    ),
    EnterPositionQuantityScaledAction: lambda: EnterPositionQuantityScaledAction(
        utils.eq_option(), D2, 'EnterQuantity', {D1: 2.0}
    ),
    ExitPositionAction: lambda: ExitPositionAction('ExitPosition'),
    ExitTradeAction: lambda: ExitTradeAction(('a', 'b'), 'ExitTrade', ConstantTransactionModel(1.5)),
    ExitAllPositionsAction: lambda: ExitAllPositionsAction('a', 'ExitAll'),
    HedgeAction: lambda: HedgeAction(
        FXDelta(aggregation_level='type'),
        FXForward(pair='USDJPY', settlement_date='2y', name='hedge'),
        '1m',
        'Hedge',
        'USD-1',
        transaction_cost=_scaled_cost(),
        risk_transformation=ResultWithInfoAggregator(),
        holiday_calendar=(D3,),
        risk_percentage=50.0,
    ),
    EarlyExitPositionLimitScaledAction: lambda: EarlyExitPositionLimitScaledAction(
        utils.fx_option(), '1m', 'EarlyExit', early_exits=(D3,), max_concurrent_pos=2
    ),
}
TRANSACTION_MODELS = {
    ConstantTransactionModel: lambda: ConstantTransactionModel(2.5),
    ScaledTransactionModel: _scaled_cost,
    AggregateTransactionModel: _aggregate_cost,
}
CASH_ACCRUAL_MODELS = {
    ConstantCashAccrualModel: lambda: ConstantCashAccrualModel(0.05, False),
    DataCashAccrualModel: lambda: DataCashAccrualModel(_gs_data_source(), False),
    OisFixingCashAccrualModel: lambda: OisFixingCashAccrualModel('-6m', D2),
}
DATA_SOURCES = {GsDataSource: _gs_data_source, GenericDataSource: _generic_data_source}
INSTANCES = {
    **REQUIREMENTS,
    **{trigger: (lambda t=trigger, r=req: t(REQUIREMENTS[r](), _add_trade())) for trigger, req in TRIGGERS.items()},
    **ACTIONS,
    **TRANSACTION_MODELS,
    **CASH_ACCRUAL_MODELS,
    **DATA_SOURCES,
    PnlAttribute: lambda: PnlAttribute('delta', FXDeltaLocalCcy, FXSpot, 1.0, True),
    PnlDefinition: lambda: PnlDefinition((PnlAttribute('delta', FXDeltaLocalCcy, FXSpot, 1.0),)),
    CustomDuration: lambda: CustomDuration(('3m', 'expiration_date', D2, dt.timedelta(seconds=90.5)), max),
    Strategy: lambda: Strategy(
        utils.irswap(), PeriodicTrigger(_periodic(), _add_trade()), ConstantCashAccrualModel(0.01)
    ),
}


def _ids(classes):
    return [cls.__name__ for cls in classes]


def test_custom_duration_is_importable_from_actions():
    assert actions_module.CustomDuration is CustomDuration


def test_every_class_that_can_round_trip_has_a_case():
    assert len(INSTANCES) == 43


@pytest.mark.parametrize('cls', INSTANCES, ids=_ids(INSTANCES))
def test_round_trip(cls):
    instance = INSTANCES[cls]()
    assert type(instance) is cls
    assert cls.from_dict(instance.to_dict()) == instance
    assert cls.from_json(instance.to_json()) == instance


def _through(holder, field_name, value):
    decoded = holder.from_dict(holder.to_dict())
    found = getattr(decoded, field_name)
    found = found[0] if isinstance(found, tuple) else found
    assert type(found) is type(value)
    assert found == value
    assert type(holder.from_json(holder.to_json())) is type(holder)


@pytest.mark.parametrize('trigger', TRIGGERS, ids=_ids(TRIGGERS))
def test_trigger_through_strategy(trigger):
    value = INSTANCES[trigger]()
    _through(Strategy(None, value), 'triggers', value)


@pytest.mark.parametrize('action', ACTIONS, ids=_ids(ACTIONS))
def test_action_through_trigger(action):
    value = ACTIONS[action]()
    _through(PeriodicTrigger(_periodic(), value), 'actions', value)


@gs_dataclass(alias_generator=None)
class _AnyRequirementsTrigger(Trigger):
    class_type: str | None = static('any_requirements_trigger')


@pytest.mark.parametrize('requirements', REQUIREMENTS, ids=_ids(REQUIREMENTS))
def test_requirements_through_base_fields(requirements):
    value = REQUIREMENTS[requirements]()
    _through(_AnyRequirementsTrigger(value), 'trigger_requirements', value)
    _through(AggregateTriggerRequirements((value,)), 'triggers', value)
    _through(NotTriggerRequirements(value), 'trigger', value)


@pytest.mark.parametrize('source', DATA_SOURCES, ids=_ids(DATA_SOURCES))
def test_data_source_through_base_fields(source):
    value = DATA_SOURCES[source]()
    _through(MktTriggerRequirements(value), 'data_source', value)
    _through(MeanReversionTriggerRequirements(value), 'data_source', value)
    _through(EventTriggerRequirements('CPI', data_source=value), 'data_source', value)
    _through(DataCashAccrualModel(value), 'data_source', value)


@pytest.mark.parametrize('model', TRANSACTION_MODELS, ids=_ids(TRANSACTION_MODELS))
def test_transaction_model_through_cost_fields(model):
    value = TRANSACTION_MODELS[model]()
    _through(AddTradeAction(utils.fx_option(), name='Costed', transaction_cost=value), 'transaction_cost', value)
    _through(
        HedgeAction(FXDelta, utils.fx_option(), name='Hedge', transaction_cost_exit=value),
        'transaction_cost_exit',
        value,
    )
    _through(AggregateTransactionModel((value,)), 'transaction_models', value)


@pytest.mark.parametrize('model', CASH_ACCRUAL_MODELS, ids=_ids(CASH_ACCRUAL_MODELS))
def test_cash_accrual_model_through_strategy(model):
    value = CASH_ACCRUAL_MODELS[model]()
    _through(Strategy(None, None, value), 'cash_accrual', value)


def test_members_defined_after_import_decode_through_their_base():
    @gs_dataclass(alias_generator=None, frozen=True)
    class LaterCost(TransactionModel):
        rate: float | None = None
        class_type: str | None = static('later_cost')

    @gs_dataclass(alias_generator=None)
    class LaterSource(DataSource):
        level: float | None = None
        class_type: str | None = static('later_source')

    @gs_dataclass(alias_generator=None)
    class LaterAccrual(CashAccrualModel):
        rate: float | None = None
        class_type: str | None = static('later_accrual')

    action = AddTradeAction(utils.fx_option(), name='Later', transaction_cost=LaterCost(0.5))
    strategy = Strategy(None, MktTrigger(MktTriggerRequirements(LaterSource(2.0)), action), LaterAccrual(0.1))
    decoded = Strategy.from_dict(json.loads(strategy.to_json()))
    assert decoded == strategy
    assert type(decoded.triggers[0].actions[0].transaction_cost) is LaterCost
    assert type(decoded.triggers[0].trigger_requirements.data_source) is LaterSource
    assert type(decoded.cash_accrual) is LaterAccrual


@pytest.mark.parametrize('tag', (None, 'not_a_trigger'), ids=('missing', 'unknown'))
def test_family_field_needs_a_known_tag(tag):
    payload = {'triggers': [{} if tag is None else {'class_type': tag}]}
    with pytest.raises(ValidationError, match='No Trigger subclass'):
        Strategy.from_dict(payload)
    with pytest.raises(ValidationError, match='No Action subclass'):
        PeriodicTrigger.from_dict({'actions': [{} if tag is None else {'class_type': tag}]})


@pytest.mark.parametrize(
    'payload, expected',
    (
        ({'class_type': 'cash_accrual_model', 'rate': 0.05, 'annual': False}, ConstantCashAccrualModel(0.05, False)),
        (
            {'class_type': 'cash_accrual_model', 'data_source': _gs_data_source().to_dict(), 'annual': True},
            DataCashAccrualModel(_gs_data_source(), True),
        ),
    ),
    ids=('constant', 'data'),
)
def test_legacy_cash_accrual_tag(payload, expected):
    decoded = Strategy.from_dict({'cash_accrual': payload}).cash_accrual
    assert type(decoded) is type(expected)
    assert decoded == expected


def test_nulls_kept_as_written_before():
    written = AddTradeAction(utils.fx_option(), name='Nulls').to_dict()
    assert written['holiday_calendar'] is None
    assert written['trade_duration'] is None
    assert PeriodicTriggerRequirements().to_dict() == {'class_type': 'periodic_trigger_requirements'}
    assert PeriodicTrigger().to_dict() == {'actions': [], 'class_type': 'periodic_trigger'}
    assert GsDataSource('D', None).to_dict() == {
        'data_set': 'D',
        'asset_id': None,
        'min_date': None,
        'max_date': None,
        'value_header': 'rate',
        'class_type': 'gs_data_source',
    }
    assert MktTriggerRequirements().to_dict() == {'data_source': None, 'class_type': 'mkt_trigger_requirements'}
    assert AggregateTransactionModel(aggregate_type=None).to_dict() == {
        'transaction_models': [],
        'class_type': 'aggregate_transaction_model',
    }


def test_positional_construction_keeps_its_order():
    option = utils.fx_option()
    assert AddTradeAction(option, '1m').trade_duration == '1m'
    hedge = HedgeAction(FXDelta, option, '1m')
    assert (hedge.risk, hedge.trade_duration) == (FXDelta, '1m')
    requirements = PeriodicTriggerRequirements(D1, D2, '1m', [D3])
    assert (requirements.start_date, requirements.end_date, requirements.frequency, requirements.calendar) == (
        D1,
        D2,
        '1m',
        (D3,),
    )
    source = GsDataSource('D', 'A', D1, D2)
    assert (source.data_set, source.asset_id, source.min_date, source.max_date) == ('D', 'A', D1, D2)
    models = [ConstantTransactionModel(1), ScaledTransactionModel('notional_amount', 0.1)]
    aggregate = AggregateTransactionModel(models, TransactionAggType.MAX)
    assert (aggregate.transaction_models, aggregate.aggregate_type) == (tuple(models), TransactionAggType.MAX)


def test_single_values_construct_list_fields():
    action = _add_trade()
    trigger = PeriodicTrigger(_periodic(), action)
    assert trigger.actions == (action,)
    assert Strategy(None, trigger).triggers == (trigger,)
    assert Strategy(utils.irswap(), None).initial_portfolio == (utils.irswap(),)


@pytest.mark.parametrize(
    'value',
    (utils.irswap(), (utils.irswap(), utils.fx_option()), Portfolio((utils.irswap(),), name='dated')),
    ids=('instrument', 'instruments', 'portfolio'),
)
def test_dated_priceables_keep_their_names(value):
    action = AddScaledTradeAction(name='Dated', dated_priceables={D1: value})
    for decoded in (AddScaledTradeAction.from_dict(action.to_dict()), AddScaledTradeAction.from_json(action.to_json())):
        assert decoded == action
        assert type(decoded.dated_priceables[D1]) is type(action.dated_priceables[D1])


def test_dated_priceables_decode_unnamed_camel_case_instruments():
    swap = utils.irswap().clone(name=None)
    decoded = AddScaledTradeAction.from_dict({'name': 'Dated', 'dated_priceables': {'2021-03-04': swap.to_dict()}})
    assert decoded.dated_priceables == {D1: swap}


def _mkt_trigger(data_source):
    requirements = {'class_type': 'mkt_trigger_requirements', 'data_source': data_source}
    return {'class_type': 'mkt_trigger', 'trigger_requirements': requirements}


@pytest.mark.parametrize(
    'trigger',
    (
        _mkt_trigger({'class_type': 'generic_data_source'}),
        _mkt_trigger({'class_type': 'generic_data_source', 'data_set': {}}),
        {'class_type': 'periodic_trigger', 'actions': [{'class_type': 'hedge_action', 'name': 'Hedge'}]},
        {
            'class_type': 'intraday_periodic_trigger',
            'trigger_requirements': {'class_type': 'intraday_trigger_requirements'},
        },
    ),
    ids=('series_missing', 'series_empty', 'hedge_priceables_missing', 'intraday_times_missing'),
)
def test_member_post_init_error_decodes_as_a_validation_error(trigger):
    with pytest.raises(ValidationError):
        Strategy.from_dict({'triggers': [trigger]})


def test_given_transaction_cost_is_kept():
    cost = _aggregate_cost()
    action = AddTradeAction(utils.fx_option(), name='Kept', transaction_cost=cost)
    assert action.transaction_cost is cost
    assert action.transaction_cost_exit is cost


def test_aggregate_requirements_from_triggers():
    triggers = [PeriodicTrigger(_periodic()), DateTrigger(DateTriggerRequirements((D1,)))]
    requirements = AggregateTriggerRequirements(triggers)
    assert requirements.triggers == tuple(t.trigger_requirements for t in triggers)
    requirements.triggers = triggers[:1]
    assert requirements.triggers == (triggers[0].trigger_requirements,)
    negated = NotTriggerRequirements(triggers[1])
    assert negated.trigger == triggers[1].trigger_requirements


def test_round_trip_keeps_names_and_action_count():
    strategy = utils.eleven_trigger_strategy()
    count = actions_module.action_count
    decoded = Strategy.from_dict(strategy.to_dict())
    assert actions_module.action_count == count
    names = [
        [(a.name, [p.name for p in getattr(a, 'priceables', None) or ()]) for a in t.actions] for t in decoded.triggers
    ]
    assert names == [
        [(a.name, [p.name for p in getattr(a, 'priceables', None) or ()]) for a in t.actions] for t in strategy.triggers
    ]


def test_from_dict_leaves_its_payload_untouched():
    payload = json.loads(utils.eleven_trigger_strategy().to_json())
    sent = copy.deepcopy(payload)
    Strategy.from_dict(payload)
    assert payload == sent


def test_deepcopy_of_a_strategy():
    strategy = utils.eleven_trigger_strategy()
    copied = copy.deepcopy(strategy)
    assert copied == strategy
    assert copied.triggers[0] is not strategy.triggers[0]


def test_pickle_within_the_same_version():
    action = AddTradeAction(utils.fx_option(), '1m', name='Pickled', transaction_cost=ScaledTransactionModel())
    strategy = Strategy(None, PeriodicTrigger(_periodic(), action))
    loaded = pickle.loads(pickle.dumps(strategy))
    assert loaded == strategy
    assert loaded.triggers[0].actions[0].transaction_cost == ScaledTransactionModel()
    assert type(loaded.triggers[0].actions[0].transaction_cost) is ScaledTransactionModel


def test_family_bases_are_not_members():
    for base in (Action, TriggerRequirements, Trigger, DataSource, TransactionModel, CashAccrualModel):
        with pytest.raises(ValueError, match=f'No {base.__name__} subclass'):
            base.from_dict({})
