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

from __future__ import annotations

import copy
import dataclasses
import datetime as dt
import inspect
import json
import pickle
import sys
import threading
import types
from collections.abc import Mapping
from enum import Enum
from typing import Optional, Union

import numpy as np
import pytest
from dataclasses_json import dataclass_json
from dataclasses_json.stringcase import camelcase as dataclasses_json_camelcase
from dateutil.tz import tzutc
from pydantic import TypeAdapter, ValidationError

from gs_quant.base import (
    AnyMarket,
    Base,
    DictBase,
    DictLike,
    EnumBase,
    HashableDict,
    HashableMap,
    Market,
    Polymorphic,
    StaticUnion,
    _BaseMeta,
    _build_lock,
    _exclude_always,
    _exclude_none,
    _unvalidated,
    camelcase,
    gs_dataclass,
    name_field,
    renamed,
    static,
    static_field,
)
from gs_quant.context_base import ContextBase, ContextMeta
from gs_quant.json_convertors import Date, DateOrDateTime, DateOrTenor, DateTime, FloatOrStr, Time


class PayReceive(EnumBase, Enum):
    Pay = 'Pay'
    Receive = 'Receive'


class Currency(EnumBase, Enum):
    EUR = 'EUR'
    GBP = 'GBP'
    USD = 'USD'


class PrincipalExchange(EnumBase, Enum):
    Both = 'Both'
    First = 'First'


class DayCountFraction(EnumBase, Enum):
    ACT_360 = 'ACT/360'
    ACT_365_Fixed = 'ACT/365 (Fixed)'


class BusinessDayConvention(EnumBase, Enum):
    Following = 'Following'
    Modified_Following = 'Modified Following'


class SwapClearingHouse(EnumBase, Enum):
    CME = 'CME'
    LCH = 'LCH'


class AccrualConvention(EnumBase, Enum):
    Adjusted = 'Adjusted'
    Unadjusted = 'Unadjusted'


class AssetClass(EnumBase, Enum):
    Cash = 'Cash'
    FX = 'FX'
    Rates = 'Rates'


class AssetType(EnumBase, Enum):
    Option = 'Option'
    Swap = 'Swap'


class PricingLocation(EnumBase, Enum):
    LDN = 'LDN'
    NYC = 'NYC'


class TransactionCostScalingType(EnumBase, Enum):
    Notional = 'Notional'
    Quantity = 'Quantity'
    Vega = 'Vega'


class Instrument(Base):
    _discriminator = {'asset_class': 'assetClass', 'type_': 'type'}


@gs_dataclass
class IRSwap(Instrument):
    pay_or_receive: PayReceive | None = None
    termination_date: DateOrTenor | None = None
    notional_currency: Currency | None = None
    notional_amount: FloatOrStr | None = None
    effective_date: DateOrTenor | None = None
    principal_exchange: PrincipalExchange | None = None
    floating_rate_for_the_initial_calculation_period: float | None = None
    floating_rate_option: str | None = None
    floating_rate_designated_maturity: str | None = None
    floating_rate_spread: FloatOrStr | None = None
    floating_rate_frequency: str | None = None
    floating_rate_day_count_fraction: DayCountFraction | None = None
    floating_rate_business_day_convention: BusinessDayConvention | None = None
    fixed_rate: FloatOrStr | None = None
    fixed_rate_frequency: str | None = None
    fixed_rate_day_count_fraction: DayCountFraction | None = None
    fixed_rate_business_day_convention: BusinessDayConvention | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    clearing_house: SwapClearingHouse | None = None
    fixed_first_stub: DateOrTenor | None = None
    floating_first_stub: DateOrTenor | None = None
    fixed_last_stub: DateOrTenor | None = None
    floating_last_stub: DateOrTenor | None = None
    fixed_holidays: str | None = None
    floating_holidays: str | None = None
    roll_convention: str | None = None
    fixed_rate_accrual_convention: AccrualConvention | None = None
    floating_rate_accrual_convention: AccrualConvention | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.Swap, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXOption(Instrument):
    pair: str | None = None
    strike_price: FloatOrStr | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.Option, alias='type')
    name: str | None = name_field()


class DummyInstrument(Instrument):
    def __init__(self, dummy_result: str | float | None = None):
        super().__init__()
        self.dummy_result = dummy_result

    @property
    def dummy_result(self) -> str | float | None:
        return self.__dummy_result

    @dummy_result.setter
    def dummy_result(self, value: str | float | None):
        self.__dummy_result = value


@gs_dataclass
class FundParameters(Base):
    open_to_sma: bool | None = renamed('openToSMA')
    ISO: str | None = renamed('ISO')
    bid_ask_spread_30d: float | None = None
    name: str | None = name_field()


@gs_dataclass
class Identifier(Base):
    type_: str | None = renamed('type')
    value: str | None = None


class _ScenarioMeta(_BaseMeta, ContextMeta):
    pass


class Scenario(Base, ContextBase, metaclass=_ScenarioMeta):
    _discriminator = {'scenario_type': 'scenarioType'}


@gs_dataclass
class MarketDataPattern(Base):
    mkt_type: str | None = None
    mkt_asset: str | None = None
    mkt_point: tuple[str, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class MarketDataShock(Base):
    shock_type: str | None = None
    value: float | None = None
    name: str | None = name_field()


@gs_dataclass
class MarketDataPatternAndShock(Base):
    pattern: MarketDataPattern | None = None
    shock: MarketDataShock | None = None
    name: str | None = name_field()


@gs_dataclass
class MarketDataShockBasedScenario(Scenario):
    shocks: tuple[MarketDataPatternAndShock, ...] | None = None
    scenario_type: str | None = static('MarketDataShockBasedScenario')
    name: str | None = name_field()


@gs_dataclass
class RollFwd(Scenario):
    date: DateOrTenor | None = None
    realise_fwd: bool | None = None
    scenario_type: str | None = static('RollFwd')
    name: str | None = name_field()


@gs_dataclass
class CurveScenario(Scenario):
    market_data_pattern: MarketDataPattern | None = None
    parallel_shift: float | None = None
    scenario_type: str | None = static('CurveScenario')
    name: str | None = name_field()


@gs_dataclass
class UntaggedScenario(Scenario):
    level: float | None = None
    scenario_type: str | None = 'UntaggedScenario'
    name: str | None = name_field()


class ShockScenario(MarketDataShockBasedScenario):
    _overlay = True

    def __init__(self, shocks: Mapping, name: str | None = None):
        super().__init__(tuple(MarketDataPatternAndShock(p, s) for p, s in shocks.items()), name=name)


@gs_dataclass
class MarketDataScenario(Base):
    scenario: Polymorphic[Scenario] | None = None
    subtract_base: bool | None = False
    name: str | None = name_field()


@gs_dataclass
class MultiScenario(Base):
    scenarios: tuple[Polymorphic[Scenario], ...] | None = None
    name: str | None = name_field()


class RiskMeasureParameter(Base):
    _discriminator = {'parameter_type': 'parameterType'}


@gs_dataclass(order=True)
class CurrencyParameter(RiskMeasureParameter):
    value: str | None = None
    parameter_type: str | None = static('Currency')
    name: str | None = name_field()


@gs_dataclass(order=True)
class DoubleParameter(RiskMeasureParameter):
    value: float | None = None
    parameter_type: str | None = static('Double')
    name: str | None = name_field()


@gs_dataclass
class RiskMeasure(Base):
    asset_class: AssetClass | None = None
    measure_type: str | None = None
    unit: str | None = None
    value: FloatOrStr | None = None
    parameters: Polymorphic[RiskMeasureParameter] | None = None
    name: str | None = name_field()


class ParameterisedRiskMeasure(RiskMeasure):
    def __init__(self, asset_class=None, measure_type=None, unit=None, value=None, parameters=None, name=None):
        super().__init__(asset_class=asset_class, measure_type=measure_type, unit=unit, value=value, name=name)
        if parameters:
            if isinstance(parameters, RiskMeasureParameter):
                self.parameters = parameters
            else:
                raise TypeError(f'Unsupported parameter {parameters}')


@gs_dataclass
class HedgeTypes(Base):
    _discriminator = {'type_': 'type'}


@gs_dataclass
class DeltaHedge(HedgeTypes):
    model: str | None = None
    type_: str | None = static('DeltaHedge', alias='type')
    name: str | None = name_field()


@gs_dataclass
class CustomDeltaHedge(HedgeTypes):
    amount: float | None = None
    type_: str | None = static('CustomDeltaHedge', alias='type')
    name: str | None = name_field()


@gs_dataclass
class HedgeRequest(Base):
    hedge: Polymorphic[HedgeTypes] | None = None
    name: str | None = name_field()


class CostModel(Base):
    _discriminator = {'type': 'type'}
    _tag_aliases = {
        'fixed_cost_model': 'FixedCostModel',
        'scaled_cost_model': 'ScaledCostModel',
        'aggregate_cost_model': 'AggregateCostModel',
    }


@gs_dataclass
class FixedCostModel(CostModel):
    cost: float | None = 0.0
    type: str | None = static('FixedCostModel')


@gs_dataclass
class ScaledCostModel(CostModel):
    scaling_level: float | None = 0.0
    scaling_quantity_type: TransactionCostScalingType | None = TransactionCostScalingType.Quantity
    type: str | None = static('ScaledCostModel')


@gs_dataclass
class AggregateCostModel(CostModel):
    models: tuple[Polymorphic[CostModel], ...] | None = None
    type: str | None = static('AggregateCostModel')


@gs_dataclass
class TradingCosts(Base):
    entry: Polymorphic[CostModel] | None = None
    exit: Polymorphic[CostModel] | None = None


class CloseMarket(Market):
    def __init__(self, date: dt.date, location: PricingLocation):
        self.__date, self.__location = date, location

    @property
    def market(self):
        return None

    @property
    def location(self) -> PricingLocation:
        return self.__location

    def to_dict(self) -> dict:
        return {'date': self.__date, 'location': self.__location, 'marketType': 'CloseMarket'}


@gs_dataclass
class RiskPosition(Base):
    instrument: Polymorphic[Instrument] | None = None
    quantity: float | None = None
    name: str | None = name_field()


@gs_dataclass
class PricingDateAndMarketDataAsOf(Base):
    pricing_date: Date | None = None
    market_data_as_of: DateOrDateTime | None = None
    market: AnyMarket | None = None
    name: str | None = name_field()


@gs_dataclass
class RiskRequest(Base):
    positions: tuple[RiskPosition, ...] | None = None
    measures: tuple[RiskMeasure, ...] | None = None
    pricing_and_market_data_as_of: tuple[PricingDateAndMarketDataAsOf, ...] | None = None
    scenario: MarketDataScenario | None = None
    parameters: DictLike | None = None
    wait_for_results: bool | None = False
    name: str | None = name_field()


@gs_dataclass
class CurveShocks(Base):
    shocks: HashableMap[str, float] | None = None
    buckets: HashableMap[str, dict[str, float]] | None = None
    name: str | None = name_field()


@gs_dataclass
class DataQuery(Base):
    start_date: Date | None = None
    start_time: DateTime | None = None
    as_of: DateOrDateTime | None = None
    end_time: Time | None = None
    tenor: DateOrTenor | None = None
    strike: FloatOrStr | None = None
    name: str | None = name_field()


@gs_dataclass
class Op(Base):
    gte: Date | float | None = None
    lte: Date | float | None = None
    in_: Date | tuple[Date, ...] | None = renamed('in')


@gs_dataclass
class Later(Base):
    value: int | None = None


class _RelativeRiskMeasure(RiskMeasure):
    def __init__(self, to_market: Market, measure_type: str | None = None, name: str | None = None):
        super().__init__(measure_type=measure_type)
        self.__to_market = to_market
        self.name = name

    @property
    def to_market(self) -> Market:
        return self.__to_market


class PnlExplain(_RelativeRiskMeasure):
    def __init__(self, to_market: Market):
        super().__init__(to_market, measure_type='PnlExplain', name='PnlExplain')


@gs_dataclass
class TransactionCost(Base):
    entry: StaticUnion[CostModelFixed | CostModelPercentage] | None = None
    exits: tuple[StaticUnion[CostModelFixed | CostModelPercentage], ...] | None = None


@gs_dataclass
class CostModelFixed(Base):
    level: float | None = None
    model_type: str | None = static('Fixed', alias='type')


@gs_dataclass
class CostModelPercentage(Base):
    level: float | None = None
    model_type: str | None = static('Percentage', alias='type')


@gs_dataclass
class SwapLegs(Base):
    leg: StaticUnion[Union['FixedLeg', 'FloatLeg']] | None = None
    legs: tuple[StaticUnion[FixedLeg | FloatLeg] | None, ...] | None = None


@gs_dataclass
class FixedLeg(Base):
    rate: float | None = None
    kind: str | None = static('Leg')
    currency: str | None = static('USD', alias='ccy')
    leg_type: str | None = static('Fixed')


@gs_dataclass
class FloatLeg(Base):
    spread: float | None = None
    kind: str | None = static('Leg')
    currency: str | None = static('EUR')
    leg_type: str | None = static('Float')


@gs_dataclass
class CostlessLeg(Base):
    leg_type: str | None = static('Fixed')


def _deferred_class() -> type:
    @gs_dataclass
    class Deferred(Base):
        fixed_rate: float | None = None
        tag: str | None = static('deferred')
        tenor: str | None = None
        legs: tuple[str, ...] | None = dataclasses.field(default_factory=tuple)
        name: str | None = name_field()

    return Deferred


def _shim_classes(monkeypatch) -> tuple:
    @gs_dataclass
    class ShimHolder(Base):
        later: ShimLater | None = None
        id_: ShimLater | None = renamed('id')
        when: DateOrTenor | None = None
        scenario: Polymorphic[Scenario] | None = None
        kind: str | None = static('holder', alias='type')
        name: str | None = name_field()

    @gs_dataclass
    class ShimLater(Base):
        value: FloatOrStr | None = None
        name: str | None = name_field()

    @dataclass_json
    @dataclasses.dataclass
    class ConsumerPayload:
        holder: Optional[ShimHolder] = None
        swaps: Optional[dict[str, IRSwap]] = None

    # The classes' string annotations resolve in this module's namespace
    for cls in (ShimHolder, ShimLater, ConsumerPayload):
        monkeypatch.setitem(globals(), cls.__name__, cls)
    return ShimHolder, ShimLater, ConsumerPayload


SWAP_DICT = {
    'payOrReceive': PayReceive.Pay,
    'terminationDate': '10y',
    'notionalCurrency': Currency.USD,
    'notionalAmount': 1e6,
    'effectiveDate': '2021-03-04',
    'fixedRate': 0.01,
    'fee': 0.0,
    'assetClass': AssetClass.Rates,
    'type': AssetType.Swap,
}


def _swap() -> IRSwap:
    return IRSwap(PayReceive.Pay, '10y', Currency.USD, 1e6, dt.date(2021, 3, 4), fixed_rate=0.01, name='swap')


def _init_names(cls) -> list:
    return [f.name for f in dataclasses.fields(cls) if f.init]


def _shock_scenario(name: str | None = 'shock') -> ShockScenario:
    return ShockScenario({MarketDataPattern('IR', 'USD'): MarketDataShock('Override', 1.0)}, name=name)


def test_classes_build_on_first_use():
    deferred = _deferred_class()
    assert deferred.__pydantic_complete__ is False
    deferred()
    assert deferred.__pydantic_complete__ is True


_FIRST_USES = {
    'construct': lambda cls: cls(),
    'construct_with_kwargs': lambda cls: cls(fixed_rate=1),
    'from_dict': lambda cls: cls.from_dict({'fixedRate': 1}),
    'to_dict': lambda cls: _unvalidated(cls).to_dict(),
    'assign': lambda cls: setattr(_unvalidated(cls), 'tenor', '1y'),
    'validator': lambda cls: cls.__pydantic_validator__.title,
    'serializer': lambda cls: cls.__pydantic_serializer__.to_python,
    'core_schema': lambda cls: cls.__pydantic_core_schema__['type'],
}


@pytest.mark.parametrize('first_use', _FIRST_USES.values(), ids=_FIRST_USES.keys())
def test_first_use_waits_for_the_class_build_lock(first_use):
    deferred, errors = _deferred_class(), []

    def use():
        try:
            first_use(deferred)
        except Exception as e:
            errors.append(e)

    with _build_lock:
        thread = threading.Thread(target=use, daemon=True)
        thread.start()
        thread.join(0.2)
        assert thread.is_alive() and deferred.__pydantic_complete__ is False
    thread.join(30)
    assert not thread.is_alive()
    assert errors == [] and deferred.__pydantic_complete__ is True


def test_positional_construction():
    names = _init_names(IRSwap)
    assert len(dataclasses.fields(IRSwap)) == 33 and len(names) == 31
    assert names[-1] == 'name'
    swap = IRSwap('Pay', '10y', 'USD')
    assert (swap.pay_or_receive, swap.termination_date, swap.notional_currency) == (
        PayReceive.Pay,
        '10y',
        Currency.USD,
    )
    values = [None] * len(names)
    values[-1] = 'myname'
    named = IRSwap(*values)
    assert (named.name, named.asset_class, named.type_) == ('myname', AssetClass.Rates, AssetType.Swap)
    with pytest.raises(TypeError, match='takes 31 positional arguments but 32 were given'):
        IRSwap(*values, None)
    with pytest.raises(TypeError, match="multiple values for argument 'pay_or_receive'"):
        IRSwap('Pay', pay_or_receive='Receive')


def test_positional_mapping_before_and_after_the_build():
    deferred = _deferred_class()
    assert deferred.__pydantic_complete__ is False
    first = deferred(0.5, '1y', ['a'], 'nm')
    assert (first.fixed_rate, first.tenor, first.legs, first.name, first.tag) == (0.5, '1y', ('a',), 'nm', 'deferred')
    assert deferred.__pydantic_complete__ is True
    second = deferred(1, tenor='2y')
    assert (second.fixed_rate, second.tenor, second.legs) == (1.0, '2y', ())
    assert deferred(fixedRate=2).fixed_rate == 2.0
    with pytest.raises(TypeError):
        deferred(1, '1y', (), 'nm', 'extra')
    with pytest.raises(TypeError):
        deferred(1, fixed_rate=2)
    with pytest.raises(TypeError):
        deferred(tag='other')


def test_signatures_before_and_after_the_build():
    deferred = _deferred_class()
    assert deferred.__pydantic_complete__ is False
    before = inspect.signature(deferred)
    assert list(before.parameters) == ['fixed_rate', 'tenor', 'legs', 'name']
    assert [p.default for p in before.parameters.values()] == [None, None, None, None]
    assert before.return_annotation is inspect.Signature.empty
    deferred(0.5)
    assert deferred.__pydantic_complete__ is True
    assert inspect.signature(deferred) == before
    assert list(inspect.signature(IRSwap).parameters) == _init_names(IRSwap)

    class UserSwap(IRSwap):
        pass

    assert list(inspect.signature(UserSwap).parameters) == _init_names(IRSwap)


def test_signatures_of_hand_written_init_classes():
    assert list(inspect.signature(ParameterisedRiskMeasure).parameters) == [
        'asset_class',
        'measure_type',
        'unit',
        'value',
        'parameters',
        'name',
    ]
    assert list(inspect.signature(ShockScenario).parameters) == ['shocks', 'name']
    assert list(inspect.signature(PnlExplain).parameters) == ['to_market']
    assert list(inspect.signature(DummyInstrument).parameters) == ['dummy_result']
    assert all('_signature_cache' not in cls.__dict__ for cls in (ParameterisedRiskMeasure, ShockScenario, PnlExplain))

    @dataclasses.dataclass
    class CacheKey(Base):
        ccy: str = None
        legs: tuple = dataclasses.field(default_factory=tuple)

    assert list(inspect.signature(CacheKey).parameters) == ['ccy', 'legs']
    assert '_signature_cache' not in CacheKey.__dict__


UNQUOTED_FORWARD_REFERENCES = '''
import dataclasses


@dataclasses.dataclass
class CacheKey(Base):
    leg: Leg | None = None


@dataclasses.dataclass
class Leg(Base):
    tenor: str | None = None


@gs_dataclass
class Holder(Base):
    later: Later | None = None
    name: str | None = name_field()


@gs_dataclass
class Later(Base):
    value: int | None = None
'''


@pytest.mark.skipif(sys.version_info < (3, 14), reason='unquoted forward references need deferred annotations')
def test_signatures_with_unquoted_forward_references(monkeypatch):
    module = types.ModuleType('test_pydantic_base_unquoted_forward_references')
    module.__dict__.update(Base=Base, gs_dataclass=gs_dataclass, name_field=name_field)
    monkeypatch.setitem(sys.modules, module.__name__, module)
    # dont_inherit keeps this module's future import out of the compiled source
    exec(compile(UNQUOTED_FORWARD_REFERENCES, module.__name__, 'exec', dont_inherit=True), module.__dict__)
    assert list(inspect.signature(module.CacheKey).parameters) == ['leg']
    assert module.CacheKey(module.Leg('1y')).leg.tenor == '1y'
    assert list(inspect.signature(module.Holder).parameters) == ['later', 'name']
    assert module.Holder(module.Later(1)).to_dict() == {'later': {'value': 1}}


def test_camel_case_kwargs():
    assert IRSwap(notionalAmount=1e6, fixedRate=0.01) == IRSwap(notional_amount=1e6, fixed_rate=0.01)
    assert FundParameters(openToSMA=True).open_to_sma is True
    with pytest.raises(ValueError, match='notionalAmount and notional_amount both specified'):
        IRSwap(notionalAmount=1e6, notional_amount=2e6)
    with pytest.raises(TypeError):
        IRSwap(notAField=1)


def test_camel_case_attributes():
    swap = IRSwap('Pay', '10y', 'USD')
    assert swap.notionalCurrency is Currency.USD
    swap.fixedRate = 0.02
    assert swap.fixed_rate == 0.02
    assert swap.fixedRate == 0.02
    assert 'fixedRate' not in vars(swap)
    swap.notionalCurrency = 'EUR'
    assert swap.notional_currency is Currency.EUR
    with pytest.raises(AttributeError):
        _ = swap.notAField
    with pytest.raises(AttributeError):
        _ = swap._private


def test_non_field_state_survives_assignment():
    swap = IRSwap('Pay')
    swap.desk = 'rates'
    swap._IRSwap__resolution_key = 'key'
    swap.fixed_rate = 0.02
    swap.notionalCurrency = 'EUR'
    assert (swap.desk, swap._IRSwap__resolution_key) == ('rates', 'key')
    assert (swap.fixed_rate, swap.notional_currency) == (0.02, Currency.EUR)
    assert 'fixedRate' not in vars(swap) and 'notionalCurrency' not in vars(swap)


def test_non_field_state_survives_assignment_to_an_instance_missing_a_field():
    swap = IRSwap('Pay')
    del swap.__dict__['fee']
    swap.desk = 'rates'
    swap.fixed_rate = 0.02
    assert (swap.desk, swap.fixed_rate) == ('rates', 0.02)


def test_hand_written_init_state_survives_its_own_field_assignment():
    market = CloseMarket(dt.date(2021, 3, 3), PricingLocation.NYC)
    pnl = PnlExplain(market)
    assert (pnl.to_market, pnl.name, pnl.measure_type) == (market, 'PnlExplain', 'PnlExplain')
    pnl.unit = 'USD'
    assert pnl.to_market is market
    assert pnl.to_dict() == {'measureType': 'PnlExplain', 'unit': 'USD'}


def test_renamed_fields():
    swap = _swap()
    assert swap.type is swap.type_ is AssetType.Swap
    assert swap.to_dict()['type'] is AssetType.Swap
    assert swap.as_dict()['type'] is AssetType.Swap
    assert swap.as_dict(as_camel_case=True)['type'] is AssetType.Swap
    params = FundParameters(open_to_sma=True, ISO='PJM', bid_ask_spread_30d=1.5)
    assert params.openToSMA is True
    assert params.to_dict() == {'openToSMA': True, 'ISO': 'PJM', 'bidAskSpread30d': 1.5}
    assert params.as_dict() == {'openToSMA': True, 'ISO': 'PJM', 'bid_ask_spread_30d': 1.5}
    assert FundParameters.from_dict({'openToSMA': False, 'ISO': 'ERCOT'}) == FundParameters(False, 'ERCOT')


@pytest.mark.parametrize(
    'kwargs', ({'type_': 'a', 'type': 'b'}, {'type': 'a', 'type_': 'b'}), ids=('name_first', 'wire_name_first')
)
def test_renamed_field_given_both_names(kwargs):
    with pytest.raises(ValueError, match='type and type_ both specified'):
        Identifier(**kwargs)


def test_assignment_coercion():
    swap = IRSwap()
    swap.notional_currency = 'gbp'
    assert swap.notional_currency is Currency.GBP
    swap.pay_or_receive = 'Receive'
    assert swap.pay_or_receive is PayReceive.Receive
    pattern = MarketDataPattern(mkt_point=['a', 'b'])
    assert pattern.mkt_point == ('a', 'b')
    scenario = CurveScenario(market_data_pattern={'mktType': 'IR', 'mktAsset': 'USD'})
    assert scenario.market_data_pattern == MarketDataPattern('IR', 'USD')
    holder = MarketDataScenario()
    holder.scenario = {'scenarioType': 'RollFwd', 'date': '1m'}
    assert holder.scenario == RollFwd(date='1m')
    with pytest.raises(ValidationError):
        swap.notional_currency = 'XYZ'
    assert issubclass(ValidationError, ValueError)


def test_numeric_assignment():
    swap = IRSwap()
    swap.fixed_rate = 1
    assert type(swap.fixed_rate) is float
    swap.fee = np.float64(0.5)
    assert type(swap.fee) is float
    swap.notional_amount = np.int64(5)
    assert swap.notional_amount == 5.0
    assert type(swap.notional_amount) is float


def test_construction_parsing():
    swap = IRSwap(termination_date='2030-01-02', notional_amount='1e6')
    assert swap.termination_date == dt.date(2030, 1, 2)
    assert swap.notional_amount == 1e6
    request = RiskRequest(pricing_and_market_data_as_of=[{'pricingDate': '2021-03-04'}])
    assert request.pricing_and_market_data_as_of[0].pricing_date == dt.date(2021, 3, 4)


def test_static_fields():
    swap = IRSwap('Pay', '10y', 'USD')
    assert 'asset_class' not in _init_names(IRSwap)
    with pytest.raises(TypeError):
        IRSwap(asset_class='FX')
    with pytest.raises(TypeError):
        IRSwap(type='Option')
    for name in ('asset_class', 'assetClass', 'type', 'type_'):
        with pytest.raises(ValueError, match='cannot be set'):
            setattr(swap, name, 'FX')
    assert swap.to_dict()['assetClass'] is AssetClass.Rates
    assert swap.to_dict()['type'] is AssetType.Swap
    assert IRSwap.from_dict({'assetClass': 'FX', 'type': 'Option'}).asset_class is AssetClass.Rates
    assert static_field is static


def test_to_dict_shape():
    assert _swap().to_dict() == SWAP_DICT
    assert MarketDataPattern(mkt_point=('a', 'b')).to_dict() == {'mktPoint': ['a', 'b']}
    nested = MultiScenario(scenarios=(RollFwd(date='1m', name='named'),)).to_dict()
    assert nested == {'scenarios': [{'date': '1m', 'scenarioType': 'RollFwd'}]}


def test_to_dict_encode_json():
    expected = {k: v.value if hasattr(v, 'value') else v for k, v in SWAP_DICT.items()}
    assert _swap().to_dict(encode_json=True) == expected


def test_json_round_trip():
    swap = _swap()
    assert json.loads(swap.to_json()) == swap.to_dict(encode_json=True)
    assert IRSwap.from_json(swap.to_json()) == swap.clone(name=None)
    assert swap.to_json(sort_keys=True) == json.dumps(swap.to_dict(encode_json=True), sort_keys=True)


def test_from_dict_leniency():
    expected = IRSwap('Pay', '10y', 'EUR', fixed_rate=0.01)
    snake = {'pay_or_receive': 'Pay', 'termination_date': '10y', 'notional_currency': 'EUR', 'fixed_rate': 0.01}
    camel = {'payOrReceive': 'Pay', 'terminationDate': '10y', 'notionalCurrency': 'EUR', 'fixedRate': 0.01}
    mixed = {'pay_or_receive': 'Pay', 'terminationDate': '10y', 'notionalCurrency': 'EUR', 'fixed_rate': 0.01}
    assert IRSwap.from_dict(snake) == expected
    assert IRSwap.from_dict(camel) == expected
    assert IRSwap.from_dict({**mixed, 'notAField': 1}) == expected
    assert IRSwap.from_dict(camel, infer_missing=True) == expected
    typed = IRSwap.from_dict(
        {'payOrReceive': PayReceive.Pay, 'effectiveDate': dt.date(2021, 3, 4), 'notionalCurrency': Currency.EUR}
    )
    assert (typed.pay_or_receive, typed.effective_date, typed.notional_currency) == (
        PayReceive.Pay,
        dt.date(2021, 3, 4),
        Currency.EUR,
    )
    assert RiskRequest.from_dict({'waitForResults': 'false'}).wait_for_results is False


def test_from_dict_ignores_unknown_keys_in_both_spellings():
    assert IRSwap.from_dict({'unknownField': 'x', 'unknown_field': 1, 'payOrReceive': 'Pay'}) == IRSwap('Pay')
    with pytest.raises(ValueError, match='unknownField and unknown_field both specified'):
        IRSwap(unknownField='x', unknown_field=1)


def test_from_dict_returns_an_instance_it_is_given():
    swap, roll = _swap(), RollFwd(date='1m')
    assert IRSwap.from_dict(swap) is swap
    assert Scenario.from_dict(roll) is roll
    with pytest.raises(TypeError, match='expects a mapping'):
        IRSwap.from_dict(FXOption())


def test_from_dict_leaves_its_input_alone():
    payload = {
        'positions': [{'instrument': {'assetClass': 'Rates', 'type': 'Swap', 'payOrReceive': 'Pay'}, 'quantity': 2}],
        'scenario': {'scenario': {'scenarioType': 'RollFwd', 'date': '1m'}},
        'parameters': {'a': 1},
        'notAField': 1,
    }
    expected = copy.deepcopy(payload)
    RiskRequest.from_dict(payload)
    Instrument.from_dict(payload['positions'][0]['instrument'])
    assert payload == expected


def test_schema_is_gone():
    assert not hasattr(IRSwap, 'schema')
    assert not hasattr(_swap(), 'schema')


def test_helpers():
    swap = _swap()
    as_dict = swap.as_dict()
    assert as_dict['effective_date'] == dt.date(2021, 3, 4)
    assert as_dict['name'] == 'swap'
    assert 'notional_amount' in as_dict and 'principal_exchange' not in as_dict
    assert swap.as_dict(as_camel_case=True)['fixedRate'] == 0.01
    clone = swap.clone(fixed_rate=0.02)
    assert (clone.fixed_rate, clone.name, swap.fixed_rate) == (0.02, 'swap', 0.01)
    assert swap.clone(fixedRate=0.03).fixed_rate == 0.03
    with pytest.raises(TypeError):
        swap.clone(asset_class='FX')
    assert {'pay_or_receive', 'asset_class', 'type', 'name'} <= IRSwap.properties()
    assert IRSwap.properties() - IRSwap.properties_init() == {'asset_class', 'type'}
    assert IRSwap.default_instance() == IRSwap()
    target = MarketDataPattern()
    target.from_instance(MarketDataPattern('IR', 'USD', name='usd'))
    assert target == MarketDataPattern('IR', 'USD', name='usd')
    with pytest.raises(ValueError):
        target.from_instance(CurveScenario())


def test_name_semantics():
    swap = _swap()
    assert 'name' not in swap.to_dict()
    assert swap != swap.clone(name='other')
    assert hash(swap) != hash(swap.clone(name='other'))
    assert IRSwap.from_dict(swap.to_dict()).name is None
    assert RiskPosition(swap, name='position').to_dict() == {'instrument': SWAP_DICT}


def test_hash_repr():
    swap = _swap()
    assert {swap: 1}[_swap()] == 1
    before = hash(swap)
    swap.fixed_rate = 0.03
    assert hash(swap) != before
    assert hash(swap) == hash(_swap().clone(fixed_rate=0.03))
    assert repr(swap) == 'swap (IRSwap)'
    assert repr(MarketDataPattern('IR')).startswith(f'<{__name__}.MarketDataPattern object at ')
    assert repr(Identifier('a', 'b')).startswith(f'<{__name__}.Identifier object at ')


@pytest.mark.parametrize(
    'value',
    (_swap(), _shock_scenario(), RiskRequest(positions=(RiskPosition(_swap()),), parameters={'a': 1}), Later(1)),
    ids=lambda v: type(v).__name__,
)
def test_pickle_and_copy(value):
    for copied in (pickle.loads(pickle.dumps(value)), copy.copy(value), copy.deepcopy(value)):
        assert copied == value
        assert type(copied) is type(value)
        assert getattr(copied, 'name', None) == getattr(value, 'name', None)


def test_dataclass_protocol():
    swap = _swap()
    assert dataclasses.is_dataclass(IRSwap) and dataclasses.is_dataclass(swap)
    assert [f.name for f in dataclasses.fields(swap)][:3] == ['pay_or_receive', 'termination_date', 'notional_currency']
    replaced = dataclasses.replace(swap, fixed_rate=0.02)
    assert type(replaced) is IRSwap
    assert (replaced.fixed_rate, replaced.name) == (0.02, 'swap')
    assert dataclasses.asdict(swap)['notional_currency'] is Currency.USD
    assert dataclasses.fields(IRSwap)[-2].default is AssetType.Swap


def test_scenario_context():
    roll = RollFwd(date='1m', realise_fwd=True)
    shock = _shock_scenario()
    with roll:
        assert Scenario.current is roll
        with shock:
            assert Scenario.current is shock
            assert roll in Scenario.path and shock in Scenario.path
        assert Scenario.current is roll
    assert roll not in Scenario.path


def test_hand_written_init_subclass():
    measure = ParameterisedRiskMeasure(measure_type='Delta', parameters=CurrencyParameter('USD'), name='delta')
    assert measure.to_dict() == {'measureType': 'Delta', 'parameters': {'value': 'USD', 'parameterType': 'Currency'}}
    with pytest.raises(TypeError):
        ParameterisedRiskMeasure(measureType='Delta')
    decoded = ParameterisedRiskMeasure.from_dict(
        {'measureType': 'Vega', 'parameters': {'parameterType': 'Double', 'value': '2'}}
    )
    assert type(decoded) is ParameterisedRiskMeasure
    assert decoded.parameters == DoubleParameter(2.0)
    decoded.measureType = 'Gamma'
    assert decoded.measure_type == 'Gamma'
    decoded.pricing_state = 'free-form'
    assert decoded.pricing_state == 'free-form'
    assert type(pickle.loads(pickle.dumps(decoded))) is ParameterisedRiskMeasure


def test_order():
    assert CurrencyParameter('EUR') < CurrencyParameter('USD')
    assert sorted([DoubleParameter(2.0), DoubleParameter(1.0)]) == [DoubleParameter(1.0), DoubleParameter(2.0)]


def test_non_dataclass_subclass():
    dummy = DummyInstrument(3)
    assert (dummy.dummy_result, DummyInstrument(dummy_result='x').dummy_result) == (3, 'x')
    assert (dummy.to_dict(), dummy.to_dict(encode_json=True), dummy.to_json()) == ({}, {}, '{}')
    assert (dummy.as_dict(), DummyInstrument.properties(), DummyInstrument.properties_init()) == ({}, set(), set())
    assert pickle.loads(pickle.dumps(dummy)).dummy_result == 3
    assert RiskPosition(instrument=dummy).to_dict() == {'instrument': {}}
    assert RiskPosition(instrument=dummy).to_dict(encode_json=True) == {'instrument': {}}


def test_stdlib_dataclass_subclass_of_base():
    @dataclasses.dataclass(unsafe_hash=True)
    class CacheKey(Base):
        ccy: str = None
        tenor: Optional[str] = None

    key = CacheKey('USD', '1y')
    assert (key.ccy, key.tenor) == ('USD', '1y')
    assert (CacheKey(1, tenor=2).ccy, CacheKey(1, tenor=2).tenor) == (1, 2)
    with pytest.raises(TypeError):
        CacheKey(Ccy='USD')
    assert hash(key) == hash(CacheKey('USD', '1y'))
    assert [f.name for f in dataclasses.fields(key)] == ['ccy', 'tenor']
    assert key.as_dict() == {'ccy': 'USD', 'tenor': '1y'}
    assert (CacheKey('USD').to_dict(), key.to_json()) == ({'ccy': 'USD'}, '{"ccy": "USD", "tenor": "1y"}')
    assert CacheKey.from_dict({'ccy': 'EUR', 'unknown': 1}) == CacheKey('EUR')
    key.tenor = 2
    assert key.tenor == 2
    key.extra = 'free-form'
    assert key.extra == 'free-form'


def test_dataclass_json_subclass_of_base():
    @dataclass_json
    @dataclasses.dataclass
    class State(Base):
        ccy: str = None
        notional: Optional[float] = None

    assert State('USD', 1e6).to_dict() == {'ccy': 'USD', 'notional': 1e6}
    assert State.from_dict({'ccy': 'EUR'}) == State('EUR')


def test_gs_dataclass_alias_generators():
    @gs_dataclass(alias_generator=None)
    class SnakeCase(Base):
        start_date: Date | None = None
        class_type: str | None = static('snake')

    @gs_dataclass(alias_generator=lambda name: ''.join(part.title() for part in name.split('_')))
    class PascalCase(Base):
        start_date: Date | None = None

    assert SnakeCase(dt.date(2021, 3, 4)).to_dict() == {'start_date': '2021-03-04', 'class_type': 'snake'}
    assert SnakeCase.from_dict({'start_date': '2021-03-04'}).start_date == dt.date(2021, 3, 4)
    assert PascalCase(dt.date(2021, 3, 4)).to_dict() == {'StartDate': '2021-03-04'}
    assert PascalCase.from_dict({'StartDate': '2021-03-04'}) == PascalCase(dt.date(2021, 3, 4))


@pytest.mark.parametrize(
    'name', ('fixed_rate', 'bid_ask_spread_30d', 'ISO', 'rIC', 'type_', '_private', 'a.b-c d', 'x', '', 'iso_8601')
)
def test_camelcase_matches_dataclasses_json(name):
    assert camelcase(name) == dataclasses_json_camelcase(name)


def test_late_subclass_registration():
    with pytest.raises(ValueError):
        Scenario.from_dict({'scenarioType': 'LateScenario'})

    @gs_dataclass
    class LateScenario(Scenario):
        level: float | None = None
        scenario_type: str | None = static('LateScenario')

    assert Scenario.from_dict({'scenarioType': 'LateScenario', 'level': 2}) == LateScenario(2.0)
    assert MarketDataScenario.from_dict({'scenario': {'scenarioType': 'LateScenario'}}).scenario == LateScenario()


def test_breadth_first_precedence():
    class UserSwap(IRSwap):
        pass

    @gs_dataclass
    class DecoratedUserSwap(IRSwap):
        desk: str | None = None

    assert Instrument._members()[('rates', 'swap')] is IRSwap
    assert type(Instrument.from_dict({'assetClass': 'Rates', 'type': 'Swap'})) is IRSwap
    assert type(UserSwap.from_dict({'assetClass': 'Rates', 'type': 'Swap'})) is UserSwap


def test_a_sibling_marked_no_dispatch_leaves_its_shared_tag_to_the_other():
    @gs_dataclass
    class FirstSharedRoll(Scenario):
        days: int | None = None
        scenario_type: str | None = static('SharedRoll')
        _no_dispatch = True

    @gs_dataclass
    class SecondSharedRoll(Scenario):
        days: int | None = None
        months: int | None = None
        scenario_type: str | None = static('SharedRoll')

    assert Scenario._members()[('sharedroll',)] is SecondSharedRoll
    assert Scenario.from_dict({'scenarioType': 'SharedRoll', 'months': 2}) == SecondSharedRoll(months=2)
    assert FirstSharedRoll.from_dict({'days': 1}) == FirstSharedRoll(1)


def test_overlays():
    assert Scenario._members()[('marketdatashockbasedscenario',)] is ShockScenario
    scenario = MarketDataScenario(scenario=_shock_scenario())
    decoded = MarketDataScenario.from_dict(scenario.to_dict()).scenario
    assert type(decoded) is ShockScenario
    assert decoded == _shock_scenario(name=None)
    assert type(ShockScenario.from_dict(_shock_scenario().to_dict())) is ShockScenario

    class UserShockScenario(ShockScenario):
        pass

    assert Scenario._members()[('marketdatashockbasedscenario',)] is ShockScenario


def test_two_overlays_for_one_tag_raise():
    class Family(Base):
        _discriminator = {'kind': 'kind'}

    @gs_dataclass
    class Member(Family):
        kind: str | None = static('member')

    class FirstOverlay(Member):
        _overlay = True

    assert Family._members() == {('member',): FirstOverlay}

    class SecondOverlay(Member):
        _overlay = True

    with pytest.raises(TypeError, match='FirstOverlay and SecondOverlay both overlay'):
        Family.from_dict({'kind': 'member'})


def test_tag_aliases():
    assert CostModel.from_dict({'cost': 5.0, 'type': 'fixed_cost_model'}) == FixedCostModel(5.0)
    payload = {
        'entry': {'scalingLevel': 5.0, 'scalingQuantityType': 'Vega', 'type': 'scaled_cost_model'},
        'exit': {
            'models': [{'cost': 9.0, 'type': 'fixed_cost_model'}, {'scalingLevel': 7.0, 'type': 'ScaledCostModel'}],
            'type': 'aggregate_cost_model',
        },
    }
    costs = TradingCosts.from_dict(payload)
    assert costs.entry == ScaledCostModel(5.0, TransactionCostScalingType.Vega)
    assert costs.exit == AggregateCostModel((FixedCostModel(9.0), ScaledCostModel(7.0)))
    assert costs.to_dict(encode_json=True)['exit']['models'][0] == {'cost': 9.0, 'type': 'FixedCostModel'}
    assert TradingCosts.from_dict(costs.to_dict()) == costs
    with pytest.raises(ValueError):
        CostModel.from_dict({'type': 'Fixed_Cost_Model'})


def test_case_insensitive_tags():
    assert type(Scenario.from_dict({'scenarioType': 'rollfwd'})) is RollFwd
    assert type(Scenario.from_dict({'scenario_type': 'ROLLFWD'})) is RollFwd
    assert type(Instrument.from_dict({'assetClass': 'rates', 'type': 'SWAP'})) is IRSwap
    assert type(Instrument.from_dict({'asset_class': AssetClass.FX, 'type': AssetType.Option})) is FXOption
    assert type(CostModel.from_dict({'type': 'FIXEDCOSTMODEL'})) is FixedCostModel


def test_unknown_tag_error():
    with pytest.raises(ValueError, match="No Scenario subclass for {'scenarioType': 'nope'}"):
        Scenario.from_dict({'scenarioType': 'Nope'})
    with pytest.raises(ValueError, match='No Instrument subclass for'):
        Instrument.from_dict({'assetClass': 'Rates'})
    with pytest.raises(ValidationError):
        MarketDataScenario.from_dict({'scenario': {'scenarioType': 'Nope'}})


def test_family_members_and_bases():
    assert Scenario._is_family_base() and HedgeTypes._is_family_base() and Instrument._is_family_base()
    assert not RollFwd._is_family_base() and not ShockScenario._is_family_base()
    assert not DummyInstrument._is_family_base()
    assert DummyInstrument._discriminator_key() is None
    assert UntaggedScenario._discriminator_key() is None
    assert UntaggedScenario not in Scenario._members().values()
    with pytest.raises(ValueError):
        Scenario.from_dict({'scenarioType': 'UntaggedScenario'})


def test_plain_class_and_dataclass_family_bases():
    assert not dataclasses.is_dataclass(Scenario) and dataclasses.is_dataclass(HedgeTypes)
    request = HedgeRequest.from_dict({'hedge': {'type': 'CustomDeltaHedge', 'amount': 1.5}})
    assert request.hedge == CustomDeltaHedge(1.5)
    assert type(HedgeTypes.from_dict({'type': 'DeltaHedge', 'model': 'Smile'})) is DeltaHedge
    assert HedgeRequest(hedge=DeltaHedge('Smile')).to_dict() == {'hedge': {'model': 'Smile', 'type': 'DeltaHedge'}}
    assert HedgeRequest(hedge=HedgeTypes()).to_dict() == {'hedge': {}}
    assert type(MarketDataScenario.from_dict({'scenario': {'scenarioType': 'CurveScenario'}}).scenario) is (
        CurveScenario
    )


def test_property_level_union_discriminated_over_statics():
    by_wire_name = TransactionCost.from_dict(
        {
            'entry': {'type': 'Percentage', 'level': 0.1},
            'exits': [{'type': 'fixed', 'level': 2}, {'level': 3, 'type': 'PERCENTAGE'}],
        }
    )
    assert by_wire_name.entry == CostModelPercentage(0.1)
    assert by_wire_name.exits == (CostModelFixed(2.0), CostModelPercentage(3.0))
    assert TransactionCost.from_dict({'entry': {'model_type': 'Fixed', 'level': 1}}).entry == CostModelFixed(1.0)
    from_instances = TransactionCost(entry=CostModelPercentage(0.5), exits=[CostModelFixed(1), CostModelPercentage(2)])
    assert [type(m) for m in (from_instances.entry, *from_instances.exits)] == [
        CostModelPercentage,
        CostModelFixed,
        CostModelPercentage,
    ]
    from_instances.entry = {'type': 'Fixed', 'level': 4}
    assert from_instances.entry == CostModelFixed(4.0)
    assert from_instances.to_dict() == {
        'entry': {'level': 4.0, 'type': 'Fixed'},
        'exits': [{'level': 1.0, 'type': 'Fixed'}, {'level': 2.0, 'type': 'Percentage'}],
    }
    assert TransactionCost.from_dict(from_instances.to_dict()) == from_instances
    with pytest.raises(ValidationError, match='union_tag_invalid'):
        TransactionCost.from_dict({'entry': {'type': 'Unknown', 'level': 1}})
    with pytest.raises(ValidationError, match='union_tag_not_found'):
        TransactionCost.from_dict({'entry': {'level': 1}})


def test_static_union_picks_the_first_static_every_member_shares_with_distinct_tags():
    legs = SwapLegs.from_dict({'leg': {'legType': 'float', 'spread': 1}, 'legs': [{'leg_type': 'Fixed'}, None]})
    assert legs.leg == FloatLeg(1.0)
    assert legs.legs == (FixedLeg(), None)
    assert SwapLegs(leg=FixedLeg(0.5)).to_dict() == {
        'leg': {'rate': 0.5, 'kind': 'Leg', 'ccy': 'USD', 'legType': 'Fixed'}
    }
    with pytest.raises(ValidationError, match='union_tag_not_found'):
        SwapLegs.from_dict({'leg': {'kind': 'Leg', 'ccy': 'USD'}})


def test_static_union_members_may_be_forward_references(monkeypatch):
    @gs_dataclass
    class LegHolder(Base):
        leg: StaticUnion[LaterLeg | FloatLeg] | None = None
        quoted: StaticUnion[Union['LaterLeg', 'FloatLeg']] | None = None

    LegHolder._wire_names()
    assert LegHolder.__pydantic_complete__ is False

    @gs_dataclass
    class LaterLeg(Base):
        leg_type: str | None = static('Later')

    monkeypatch.setitem(globals(), 'LaterLeg', LaterLeg)
    holder = LegHolder(leg={'legType': 'later'}, quoted={'legType': 'Float', 'spread': 2})
    assert (type(holder.leg), holder.quoted) == (LaterLeg, FloatLeg(2.0))


def test_static_union_without_a_discriminating_static_fails_its_build(monkeypatch):
    @gs_dataclass
    class Ambiguous(Base):
        leg: StaticUnion[FixedLeg | CostlessLeg] | None = None

    with pytest.raises(TypeError, match='No static field tells FixedLeg, CostlessLeg apart'):
        Ambiguous(leg={'legType': 'Fixed'})


def test_runtime_type_serialisation():
    holder = MarketDataScenario(scenario=RollFwd(date='1m', realise_fwd=True))
    assert holder.to_dict() == {
        'scenario': {'date': '1m', 'realiseFwd': True, 'scenarioType': 'RollFwd'},
        'subtractBase': False,
    }
    assert TypeAdapter(MarketDataScenario).dump_python(holder) == {
        'scenario': {'date': '1m', 'realiseFwd': True, 'scenarioType': 'RollFwd'},
        'subtract_base': False,
    }
    multi = MultiScenario(scenarios=(RollFwd(date='1m'), _shock_scenario()))
    assert MultiScenario.from_dict(multi.to_dict()) == MultiScenario(
        scenarios=(RollFwd(date='1m'), _shock_scenario(name=None))
    )
    position = RiskPosition(FXOption('EURUSD', 'ATMF'))
    assert position.to_dict(encode_json=True) == {
        'instrument': {'pair': 'EURUSD', 'strikePrice': 'ATMF', 'assetClass': 'FX', 'type': 'Option'}
    }
    assert type(RiskPosition.from_dict(position.to_dict()).instrument) is FXOption


def test_nested_container_round_trip():
    request = RiskRequest(
        positions=(RiskPosition(_swap(), 2.0), RiskPosition(FXOption('EURUSD'))),
        measures=(RiskMeasure(measure_type='Delta', parameters=CurrencyParameter('USD')),),
        pricing_and_market_data_as_of=(PricingDateAndMarketDataAsOf(dt.date(2021, 3, 4), '2021-03-03'),),
        scenario=MarketDataScenario(scenario=RollFwd(date='1m')),
        parameters={'riskModel': 'x'},
    )
    assert RiskRequest.from_json(request.to_json()) == RiskRequest.from_dict(request.to_dict())
    assert RiskRequest.from_dict(request.to_dict()).positions[0].instrument == _swap().clone(name=None)
    assert request.to_dict(encode_json=True)['pricingAndMarketDataAsOf'] == [
        {'pricingDate': '2021-03-04', 'marketDataAsOf': '2021-03-03'}
    ]


def test_dict_like():
    assert RiskRequest(parameters={'a': 1}).parameters == DictBase({'a': 1})
    assert type(RiskRequest(parameters={'a': 1}).parameters) is DictBase
    assert RiskRequest(parameters=MarketDataPattern('IR')).parameters == DictBase({'mktType': 'IR'})
    assert RiskRequest(parameters={'a': 1}).to_dict() == {'parameters': {'a': 1}, 'waitForResults': False}
    assert hash(RiskRequest(parameters={'a': 1})) == hash(RiskRequest(parameters={'a': 1}))
    with pytest.raises(ValidationError):
        RiskRequest(parameters=5)


def test_hashable_map_validates_and_hashes():
    shocks = CurveShocks(shocks={'1y': '5.0', '5y': -2})

    assert shocks.shocks == {'1y': 5.0, '5y': -2.0}
    assert type(shocks.shocks) is HashableDict
    assert hash(shocks) == hash(CurveShocks(shocks={'5y': -2.0, '1y': 5.0}))
    assert {shocks: 'price'}[CurveShocks.from_dict({'shocks': {'5y': -2.0, '1y': 5.0}})] == 'price'
    assert json.loads(shocks.to_json()) == {'shocks': {'1y': 5.0, '5y': -2.0}}
    with pytest.raises(ValidationError):
        CurveShocks(shocks={'1y': 'not-a-number'})


def test_hashable_map_assignment_and_nested_maps_stay_hashable():
    shocks = CurveShocks()
    shocks.shocks = {'1y': '1'}
    shocks.buckets = {'USD': {'5y': 1.0, '1y': 2.0}}

    assert type(shocks.shocks) is HashableDict
    assert type(shocks.buckets) is HashableDict
    assert hash(shocks) == hash(CurveShocks(shocks={'1y': 1.0}, buckets={'USD': {'1y': 2.0, '5y': 1.0}}))
    assert type(copy.deepcopy(shocks).shocks) is HashableDict
    assert type(pickle.loads(pickle.dumps(shocks)).buckets) is HashableDict
    with pytest.raises(ValidationError):
        shocks.shocks = {'1y': 'not-a-number'}


def test_hashable_dict_hash_ignores_item_order():
    first = HashableDict({'shocks': {'1y': 5.0, '5y': -2.0}, 'currency': 'USD'})
    reordered = HashableDict({'currency': 'USD', 'shocks': {'5y': -2.0, '1y': 5.0}})

    assert first == reordered
    assert hash(first) == hash(reordered)


def test_any_market():
    priced = PricingDateAndMarketDataAsOf(
        pricing_date=dt.date(2021, 3, 4), market=CloseMarket(dt.date(2021, 3, 3), PricingLocation.NYC)
    )
    assert priced.to_dict() == {
        'pricingDate': '2021-03-04',
        'market': {'date': dt.date(2021, 3, 3), 'location': PricingLocation.NYC, 'marketType': 'CloseMarket'},
    }
    assert json.loads(priced.to_json()) == {
        'pricingDate': '2021-03-04',
        'market': {'date': '2021-03-03', 'location': 'NYC', 'marketType': 'CloseMarket'},
    }
    with pytest.raises(ValidationError, match='Cannot decode a Market from dict'):
        PricingDateAndMarketDataAsOf.from_dict({'market': {'marketType': 'CloseMarket'}})


@pytest.mark.parametrize(
    'value, expected',
    (
        ('2020-07-28', dt.date(2020, 7, 28)),
        ('28Jul20', dt.date(2020, 7, 28)),
        ('28Jul2020', dt.date(2020, 7, 28)),
        ('28-Jul-20', dt.date(2020, 7, 28)),
        ('28/07/2020', dt.date(2020, 7, 28)),
        (44040.0, dt.date(2020, 7, 28)),
        (np.float64(44040.0), dt.date(2020, 7, 28)),
        (59.0, dt.date(1900, 2, 28)),
        (61.0, dt.date(1900, 3, 1)),
        ('10y', '10y'),
        ('ATMF', 'ATMF'),
        ('3m3', '3m3'),
        ('', ''),
        (dt.date(2021, 3, 4), dt.date(2021, 3, 4)),
        (None, None),
    ),
)
def test_date_or_tenor_codec(value, expected):
    query = DataQuery.from_dict({'tenor': value})
    assert query.tenor == expected
    assert DataQuery(tenor=value).tenor == expected
    encoded = expected.isoformat() if isinstance(expected, dt.date) else expected
    assert query.to_dict().get('tenor') == encoded
    assert query.to_dict(encode_json=True).get('tenor') == encoded


@pytest.mark.parametrize(
    'value, expected',
    (
        (1.5, 1.5),
        (5, 5.0),
        (np.int64(5), 5.0),
        (np.float64(0.5), 0.5),
        ('5', 5.0),
        ('ATMF', 'ATMF'),
        (None, None),
    ),
)
def test_float_or_str_codec(value, expected):
    decoded = DataQuery.from_dict({'strike': value}).strike
    assert decoded == expected
    assert type(decoded) is type(expected)
    assert DataQuery(strike=value).to_dict().get('strike') == expected


def test_date_codec():
    assert DataQuery.from_dict({'startDate': '28/07/2020'}).start_date == dt.date(2020, 7, 28)
    assert DataQuery(start_date=dt.date(2020, 7, 28)).to_dict() == {'startDate': '2020-07-28'}
    assert DataQuery(start_date=dt.date(2020, 7, 28)).to_dict(encode_json=True) == {'startDate': '2020-07-28'}


def test_datetime_codec():
    assert DataQuery.from_dict({'startTime': 1614834367123}).start_time == dt.datetime.fromtimestamp(1614834367.123)
    assert DataQuery(start_time=np.int64(1614834367123)).start_time == dt.datetime.fromtimestamp(1614834367.123)
    parsed = DataQuery.from_dict({'startTime': '2021-03-04T05:06:07.123456789Z'}).start_time
    assert parsed == dt.datetime(2021, 3, 4, 5, 6, 7, 123456, tzinfo=tzutc())
    naive = DataQuery(start_time=dt.datetime(2021, 3, 4, 5, 6, 7, 123456))
    assert naive.to_dict()['startTime'] == '2021-03-04T05:06:07.123Z'
    aware = DataQuery(start_time=dt.datetime(2021, 3, 4, 5, 6, 7, tzinfo=dt.timezone.utc))
    assert aware.to_dict(encode_json=True)['startTime'] == '2021-03-04T05:06:07.000+00:00'


def test_date_or_datetime_codec():
    assert DataQuery(as_of='2021-03-04').as_of == dt.date(2021, 3, 4)
    as_datetime = DataQuery(as_of='2021-03-04T05:06:07.123Z').as_of
    assert as_datetime == dt.datetime(2021, 3, 4, 5, 6, 7, 123000, tzinfo=tzutc())
    assert DataQuery(as_of=dt.datetime(2021, 3, 4, 5, 6, 7)).to_dict()['asOf'] == '2021-03-04T05:06:07.000Z'
    assert DataQuery(as_of=dt.date(2021, 3, 4)).to_dict()['asOf'] == '2021-03-04'


def test_time_codec():
    assert DataQuery.from_dict({'endTime': '09:17:34'}).end_time == dt.time(9, 17, 34)
    assert DataQuery(end_time=dt.time(10, 7, 57)).to_dict() == {'endTime': '10:07:57'}


@pytest.mark.parametrize(
    'field, value',
    (
        ('tenor', 5),
        ('tenor', [1]),
        ('strike', [1.5]),
        ('start_date', '10y'),
        ('start_date', 5),
        ('start_time', 1.5),
        ('as_of', 5),
        ('end_time', 5),
    ),
)
def test_codec_errors_are_validation_errors(field, value):
    with pytest.raises(ValidationError):
        DataQuery(**{field: value})
    with pytest.raises(ValueError):
        DataQuery.from_dict({field: value})


@pytest.mark.parametrize('field', ('start_date', 'start_time', 'as_of', 'end_time', 'tenor', 'strike'))
def test_codecs_accept_none(field):
    assert getattr(DataQuery.from_dict({camelcase(field): None}), field) is None
    assert DataQuery(**{field: None}).to_dict() == {}


def test_composite_union_decoded():
    op = Op.from_dict({'gte': '2021-03-04', 'lte': 1.5, 'in': ['2021-03-04', '05Mar21']})
    assert (op.gte, op.lte, op.in_) == (dt.date(2021, 3, 4), 1.5, (dt.date(2021, 3, 4), dt.date(2021, 3, 5)))
    assert op.to_dict() == {'gte': '2021-03-04', 'lte': 1.5, 'in': ['2021-03-04', '2021-03-05']}
    assert Op(in_='2021-03-04').in_ == dt.date(2021, 3, 4)


def test_codec_types_standalone():
    assert TypeAdapter(DateOrTenor).validate_python('28Jul20') == dt.date(2020, 7, 28)
    assert TypeAdapter(DateOrTenor).dump_python(dt.date(2020, 7, 28)) == '2020-07-28'
    assert TypeAdapter(FloatOrStr | None).validate_python(None) is None
    assert TypeAdapter(Date).dump_python(dt.date(2020, 7, 28), mode='json') == '2020-07-28'


def test_dataclasses_json_shim_with_a_consumer_class_touching_first(monkeypatch):
    ShimHolder, ShimLater, ConsumerPayload = _shim_classes(monkeypatch)
    assert ShimHolder.__pydantic_complete__ is False and ShimLater.__pydantic_complete__ is False
    decoded = ConsumerPayload.from_dict(
        {
            'holder': {
                'id': {'value': '1.5'},
                'when': '2021-03-04',
                'scenario': {'scenarioType': 'RollFwd', 'date': '1m'},
                'type': 'other',
            },
            'swaps': {'a': {'payOrReceive': 'Pay', 'fixedRate': 0.01, 'assetClass': 'Rates', 'type': 'Swap'}},
        }
    )
    assert decoded.holder == ShimHolder(id_=ShimLater(1.5), when=dt.date(2021, 3, 4), scenario=RollFwd(date='1m'))
    assert decoded.swaps == {'a': IRSwap('Pay', fixed_rate=0.01)}

    payload = ConsumerPayload(
        ShimHolder(id_=ShimLater(2), when=dt.date(2021, 3, 4), scenario=RollFwd(date='1m'), name='n'), {'a': _swap()}
    )
    assert payload.to_dict() == {
        'holder': {
            'id': {'value': 2.0},
            'when': '2021-03-04',
            'scenario': {'date': '1m', 'scenarioType': 'RollFwd'},
            'type': 'holder',
        },
        'swaps': {'a': SWAP_DICT},
    }
    assert json.loads(payload.to_json())['swaps']['a'] == _swap().to_dict(encode_json=True)
    assert ConsumerPayload.from_json(payload.to_json()) == ConsumerPayload(
        payload.holder.clone(name=None), {'a': _swap().clone(name=None)}
    )


def test_dataclasses_json_metadata(monkeypatch):
    ShimHolder, _, _ = _shim_classes(monkeypatch)
    metadata = {f.name: f.metadata['dataclasses_json'] for f in dataclasses.fields(ShimHolder)}
    assert {name: meta['letter_case'](name) for name, meta in metadata.items()} == {
        'later': 'later',
        'id_': 'id',
        'when': 'when',
        'scenario': 'scenario',
        'kind': 'type',
        'name': 'name',
    }
    assert metadata['name']['exclude'] is _exclude_always
    assert all(meta['exclude'] is _exclude_none for name, meta in metadata.items() if name != 'name')
    assert {name for name, meta in metadata.items() if 'decoder' in meta} == {'when', 'scenario'}
    assert metadata['when']['decoder']('28Jul20') == dt.date(2020, 7, 28)
    assert metadata['when']['encoder'](dt.date(2020, 7, 28)) == '2020-07-28'
    assert metadata['scenario']['decoder']({'scenarioType': 'RollFwd'}) == RollFwd()
    assert metadata['scenario']['encoder'](RollFwd(date='1m')) == {'date': '1m', 'scenarioType': 'RollFwd'}
    assert dataclasses.fields(ShimHolder)[1].metadata['alias'] == 'id'


def test_subclass_decoration_keeps_the_parent_field_metadata():
    @gs_dataclass
    class Parent(Base):
        fixed_rate: float | None = None

    @gs_dataclass(alias_generator=None)
    class Child(Parent):
        pass

    parent_field, child_field = dataclasses.fields(Parent)[0], dataclasses.fields(Child)[0]
    assert parent_field is not child_field
    assert parent_field.metadata['dataclasses_json']['letter_case']('fixed_rate') == 'fixedRate'
    assert child_field.metadata['dataclasses_json']['letter_case']('fixed_rate') == 'fixed_rate'
    assert (Parent(0.1).to_dict(), Child(0.1).to_dict()) == ({'fixedRate': 0.1}, {'fixed_rate': 0.1})


def test_wire_names_and_metadata_wait_for_a_complete_build(monkeypatch):
    namespace = {
        '__module__': __name__,
        '__annotations__': {'later': 'InjectedLater | None', 'name': 'str | None'},
        'later': renamed('laterValue'),
        'name': name_field(),
    }
    unresolved = gs_dataclass(type('Unresolved', (Base,), namespace))
    metadata = unresolved.__dataclass_fields__['later'].metadata['dataclasses_json']
    assert dict(unresolved._wire_names()) == {'later': 'laterValue', 'name': 'name'}
    assert metadata['letter_case']('later') == 'laterValue'
    assert unresolved.__pydantic_complete__ is False
    assert '_wire_names_cache' not in unresolved.__dict__

    monkeypatch.setitem(globals(), 'InjectedLater', Later)
    assert dict(unresolved._wire_names()) == {'later': 'laterValue', 'name': 'name'}
    assert unresolved.__pydantic_complete__ is True
    assert '_wire_names_cache' in unresolved.__dict__
    assert unresolved(later={'value': 1}).to_dict() == {'laterValue': {'value': 1}}
    assert metadata['letter_case']('later') == 'laterValue'
