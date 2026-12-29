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
import dataclasses
import datetime as dt
import json
import pathlib
import pickle
import subprocess
import sys
import warnings
from typing import Optional

import pytest
from dataclasses_json import LetterCase, config, dataclass_json

import gs_quant
from gs_quant.api.gs.backtests_xasset.response_datatypes.backtest_datatypes import (
    Configuration,
    DateConfig,
    FixedCostModel,
    StrategyHedge,
    Trade,
    TradingCosts,
    TransactionCostConfig,
)
from gs_quant.base import Base, gs_dataclass
from gs_quant.common import AssetClass, AssetType, Currency, PayReceive, RiskPosition
from gs_quant.instrument import Instrument, IRSwap
from gs_quant.test import dataclass_test_utils as utils
from gs_quant.workflow import CustomDeltaHedge, DeltaHedge, HedgeModel, HedgeTypes, WorkflowEntitlements


@dataclass_json
@dataclasses.dataclass
class _ConsumerResponse:
    entitlements: Optional[WorkflowEntitlements] = None
    leg: Optional[IRSwap] = None
    legs: Optional[dict[str, Instrument]] = dataclasses.field(
        default=None,
        metadata=config(
            encoder=lambda d: d and {k: v.to_dict() for k, v in d.items()},
            decoder=lambda d: d and {k: Instrument.from_dict(v) for k, v in d.items()},
        ),
    )


def test_dataclasses_replace_and_fields():
    swap = utils.irswap()
    replaced = dataclasses.replace(swap, fixed_rate=0.02)
    assert (type(replaced), replaced.fixed_rate, replaced.name) == (IRSwap, 0.02, 'swap')
    names = [f.name for f in dataclasses.fields(swap)]
    assert names[:3] == ['pay_or_receive', 'termination_date', 'notional_currency']
    assert set(IRSwap.__dataclass_fields__) == set(names), 'D-8: quantity_ is a class attribute of InstrumentBase'


def test_orjson_dumps_instrument():
    orjson = pytest.importorskip('orjson')
    swap = utils.irswap()
    native = json.loads(orjson.dumps(swap))
    assert native['pay_or_receive'] == 'Pay'
    assert native['effective_date'] == '2021-03-04'
    assert native['fixed_rate'] == 0.01
    assert 'principal_exchange' in native and native['principal_exchange'] is None
    assert json.loads(orjson.dumps(swap.to_dict(encode_json=True))) == swap.to_dict(encode_json=True)


def test_stdlib_dataclass_subclass_of_base():
    @dataclasses.dataclass(unsafe_hash=True)
    class CacheKey(Base):
        ccy: str = None
        tenor: Optional[str] = None

    key = CacheKey('USD', '1y')
    assert (key.ccy, key.tenor) == ('USD', '1y')
    assert hash(key) == hash(CacheKey('USD', '1y'))
    assert [f.name for f in dataclasses.fields(key)] == ['ccy', 'tenor']
    assert key.as_dict() == {'ccy': 'USD', 'tenor': '1y'}
    key.tenor = 2
    assert key.tenor == 2, "D-29: a consumer's stdlib dataclass leaves its assignments unvalidated"


@dataclasses.dataclass
class _TaggedSwap(IRSwap):
    trade_tag: str | None = None


@dataclasses.dataclass
class _DeskSwap(_TaggedSwap):
    desk: str | None = None


@dataclasses.dataclass(unsafe_hash=True)
class _NotedPosition(RiskPosition):
    book_note: str | None = None


@dataclasses.dataclass
class _LabelledDates(DateConfig):
    run_label: str | None = None


def _tagged_swap(**kwargs) -> _TaggedSwap:
    return _TaggedSwap(PayReceive.Pay, '10y', Currency.USD, fixed_rate=0.01, name='leg', trade_tag='x').clone(**kwargs)


def test_stdlib_dataclass_subclass_of_generated_class_constructs():
    names = [f.name for f in dataclasses.fields(_TaggedSwap) if f.init]
    assert names[-2:] == ['name', 'trade_tag']
    assert _TaggedSwap(trade_tag='x').trade_tag == 'x'
    swap = _TaggedSwap(PayReceive.Pay, '10y', Currency.USD, fixed_rate=0.01)
    assert (swap.pay_or_receive, swap.termination_date, swap.fixed_rate, swap.trade_tag) == (
        PayReceive.Pay,
        '10y',
        0.01,
        None,
    )
    values = [None] * len(names)
    values[0], values[-1] = PayReceive.Receive, 'y'
    positional = _TaggedSwap(*values)
    assert (positional.pay_or_receive, positional.name, positional.trade_tag) == (PayReceive.Receive, None, 'y')
    deeper = _DeskSwap(PayReceive.Pay, trade_tag='x', desk='d')
    assert (deeper.pay_or_receive, deeper.trade_tag, deeper.desk) == (PayReceive.Pay, 'x', 'd')

    assert _NotedPosition(book_note='n').book_note == 'n'
    position = _NotedPosition(swap, 'leg', 2.0)
    assert (position.instrument, position.instrument_name, position.quantity, position.book_note) == (
        swap,
        'leg',
        2.0,
        None,
    )
    assert _NotedPosition(swap, 'leg', 2.0, None, 'n').book_note == 'n'


def test_stdlib_dataclass_subclass_of_generated_class_coerces_inherited_fields():
    swap = _TaggedSwap('pay', '10y', 'usd', trade_tag=5)
    assert (swap.pay_or_receive, swap.notional_currency) == (PayReceive.Pay, Currency.USD), 'D-12'
    assert swap.trade_tag == 5, 'D-29: a field the subclass adds is stored as given'
    assert swap == _TaggedSwap(PayReceive.Pay, '10y', Currency.USD, trade_tag=5)
    swap.notional_currency = 'gbp'
    swap.fixedRate = 1
    assert (swap.notional_currency, swap.fixed_rate, type(swap.fixed_rate)) == (Currency.GBP, 1.0, float)
    assert swap.trade_tag == 5, "assigning an inherited field keeps the subclass's own field"
    swap.tradeTag = 'y'
    assert swap.trade_tag == 'y'
    assert not {'fixedRate', 'tradeTag'} & vars(swap).keys()
    with pytest.raises(ValueError, match='cannot be set'):
        swap.asset_class = 'FX'

    position = _NotedPosition(quantity='2', book_note='n')
    position.instrument = {'assetClass': 'Rates', 'type': 'Swap', 'payOrReceive': 'Rec'}
    assert (position.quantity, position.instrument, position.book_note) == (2.0, IRSwap('Rec'), 'n')


def test_pydantic_subclasses_of_generated_class_keep_validated_assignment():
    @gs_dataclass
    class DecoratedSwap(_TaggedSwap):
        desk: str | None = None

    class UndecoratedSwap(IRSwap):
        pass

    for cls in (IRSwap, DecoratedSwap, UndecoratedSwap):
        swap = cls()
        swap.notional_currency = 'gbp'
        assert swap.notional_currency is Currency.GBP, cls.__name__
    decorated = DecoratedSwap(trade_tag=5)
    decorated.desk = 6
    assert (decorated.trade_tag, decorated.desk) == ('5', '6')


def test_stdlib_dataclass_subclass_of_generated_class_serialises_its_own_fields():
    swap = _tagged_swap()
    assert swap.to_dict() == {
        'payOrReceive': PayReceive.Pay,
        'terminationDate': '10y',
        'notionalCurrency': Currency.USD,
        'fixedRate': 0.01,
        'fee': 0.0,
        'assetClass': AssetClass.Rates,
        'type': AssetType.Swap,
        'tradeTag': 'x',
    }
    assert json.loads(swap.to_json())['tradeTag'] == 'x'
    assert _DeskSwap(fixed_rate=0.01, trade_tag='x', desk='d').to_dict()['desk'] == 'd'
    assert RiskPosition(instrument=swap).to_dict() == {'instrument': swap.to_dict()}
    assert _NotedPosition(swap, quantity=2.0, book_note='n').to_dict() == {
        'instrument': swap.to_dict(),
        'quantity': 2.0,
        'bookNote': 'n',
    }
    unset = _TaggedSwap(PayReceive.Pay, '10y')
    assert 'tradeTag' not in unset.to_dict(), 'an unset field the subclass adds is omitted, where 2.x wrote null'
    assert 'tradeTag' not in json.loads(unset.to_json())
    assert 'bookNote' not in _NotedPosition(unset).to_dict()

    with warnings.catch_warnings():
        warnings.simplefilter('error')
        from_strings = _TaggedSwap('Pay', '10y', 'usd', trade_tag='x')
        assert from_strings.to_dict(encode_json=True)['notionalCurrency'] == 'USD'
        assert json.loads(_NotedPosition(from_strings, quantity='2').to_json())['quantity'] == 2.0


def test_stdlib_dataclass_subclass_of_a_null_keeping_class():
    dates = _LabelledDates('2021-01-04', dt.date(2021, 3, 4))
    assert dates.start_date == dt.date(2021, 1, 4)
    assert dates.to_dict(encode_json=True) == {
        'startDate': '2021-01-04',
        'endDate': '2021-03-04',
        'frequency': '1b',
        'holidayCalendar': None,
    }
    labelled = dates.clone(run_label='r')
    labelled.frequency = '1m'
    assert labelled.to_dict(encode_json=True)['runLabel'] == 'r'


def test_stdlib_dataclass_subclass_of_a_class_with_required_or_factory_fields():
    @dataclasses.dataclass
    class NotedCosts(TransactionCostConfig):
        note: str | None = None

    @gs_dataclass
    class Basket(Base):
        weight: float | None = None
        members: tuple[str, ...] = dataclasses.field(default_factory=tuple)

    @dataclasses.dataclass
    class NotedBasket(Basket):
        note: str | None = None

    costs = NotedCosts({'entry': {'type': 'FixedCostModel', 'cost': '1.5'}}, note='n')
    assert (costs.trade_cost_model, costs.note) == (TradingCosts(FixedCostModel(1.5)), 'n')
    assert NotedCosts.from_dict(costs.to_dict()) == costs
    assert (NotedBasket('2').weight, NotedBasket('2').members) == (2.0, ())
    basket = NotedBasket('2', ['a', 'b'], 'n')
    assert (basket.weight, basket.members, basket.note) == (2.0, ('a', 'b'), 'n')
    assert NotedBasket.from_dict(basket.to_dict()) == basket


def test_stdlib_dataclass_subclass_of_generated_class_decodes_its_own_fields():
    swap = _tagged_swap()
    decoded = _TaggedSwap.from_dict(swap.to_dict())
    assert type(decoded) is _TaggedSwap
    assert decoded == swap.clone(name=None)
    assert _TaggedSwap.from_json(swap.to_json()) == swap.clone(name=None)
    assert _TaggedSwap.from_dict({'payOrReceive': 'Rec', 'trade_tag': 'y'}) == _TaggedSwap('Rec', trade_tag='y')
    deeper = _DeskSwap(fixed_rate=0.01, trade_tag='x', desk='d')
    assert _DeskSwap.from_dict(deeper.to_dict()) == deeper
    position = _NotedPosition(utils.irswap().clone(name=None), quantity=2.0, book_note='n')
    assert _NotedPosition.from_dict(position.to_dict()) == position


def test_stdlib_dataclass_subclass_of_generated_class_keeps_the_dataclass_protocol():
    swap = _tagged_swap()
    assert swap == _tagged_swap()
    assert swap != _tagged_swap(trade_tag='y')
    assert swap != swap.clone(name='other')
    with pytest.raises(TypeError):
        hash(swap)
    position = _NotedPosition(utils.irswap(), quantity=2.0, book_note='n')
    assert hash(position) == hash(copy.copy(position))
    assert hash(position) != hash(position.clone(book_note='m'))
    assert repr(swap).startswith('_TaggedSwap(pay_or_receive=Pay, ')
    assert repr(swap).endswith("name='leg', trade_tag='x')")
    for copied in (pickle.loads(pickle.dumps(swap)), copy.copy(swap), copy.deepcopy(swap)):
        assert type(copied) is _TaggedSwap
        assert copied == swap
    clone = swap.clone(fixedRate=0.02, trade_tag='y')
    assert (type(clone), clone.fixed_rate, clone.trade_tag, clone.name) == (_TaggedSwap, 0.02, 'y', 'leg'), 'D-29'
    replaced = dataclasses.replace(swap, trade_tag='z', notional_currency='eur')
    assert (type(replaced), replaced.notional_currency, replaced.trade_tag) == (_TaggedSwap, Currency.EUR, 'z')


def test_dataclass_json_subclass_of_base():
    @dataclass_json
    @dataclasses.dataclass
    class State(Base):
        ccy: str = None
        notional: Optional[float] = None

    assert State('USD', 1e6).to_dict() == {'ccy': 'USD', 'notional': 1e6}
    assert State.from_dict({'ccy': 'EUR'}) == State('EUR')


def test_consumer_dataclass_json_class_nesting_gs_quant_types():
    decoded = _ConsumerResponse.from_dict(
        {
            'entitlements': {'version': 1, 'readers': [{'type': 'user', 'value': 'abc'}]},
            'leg': {
                'payOrReceive': 'Pay',
                'terminationDate': '10y',
                'fixedRate': 0.01,
                'assetClass': 'Rates',
                'type': 'Swap',
            },
            'legs': {'a': {'payOrReceive': 'Rec', 'terminationDate': '5y', 'assetClass': 'Rates', 'type': 'Swap'}},
        }
    )
    assert decoded.entitlements.readers[0].type_ == 'user'
    assert type(decoded.leg) is IRSwap
    assert (decoded.leg.pay_or_receive, decoded.leg.fixed_rate) == (PayReceive.Pay, 0.01)
    assert type(decoded.legs['a']) is IRSwap, 'D-11: the consumer declares its own Instrument codec'
    assert decoded.legs['a'].pay_or_receive is PayReceive.Receive

    swap = utils.irswap()
    response = _ConsumerResponse(WorkflowEntitlements(version=1), swap, {'a': swap})
    encoded = response.to_dict()
    assert encoded['entitlements'] == {'version': 1}
    assert encoded['leg'] == swap.to_dict()
    assert encoded['legs'] == {'a': swap.to_dict()}
    assert encoded['leg']['notionalCurrency'] is Currency.USD
    unnamed = swap.clone(name=None)
    expected = _ConsumerResponse(WorkflowEntitlements(version=1), unnamed, {'a': unnamed})
    assert _ConsumerResponse.from_json(response.to_json()) == expected


@dataclass_json(letter_case=LetterCase.CAMEL)
@dataclasses.dataclass
class _ConsumerCacheEntry:
    dates: DateConfig = None
    trades: tuple[Trade, ...] = None
    transaction_costs: Optional[TransactionCostConfig] = None
    configuration: Optional[Configuration] = None
    runner: Optional[str] = None
    hedge: Optional[StrategyHedge] = None


def test_consumer_dataclass_json_class_nesting_xasset_types():
    option = utils.eq_option().clone(expiration_date=dt.date(2021, 6, 18))
    entry = _ConsumerCacheEntry(
        DateConfig(dt.date(2021, 1, 4), dt.date(2021, 3, 4)),
        (Trade((option,), '1m', (dt.date(2021, 1, 4),), '1m', None, 1.0),),
        TransactionCostConfig(TradingCosts(FixedCostModel(1.0))),
        Configuration(),
        'basic',
        StrategyHedge(),
    )
    encoded = json.loads(entry.to_json())
    assert encoded['dates'] == {
        'startDate': '2021-01-04',
        'endDate': '2021-03-04',
        'frequency': '1b',
        'holidayCalendar': None,
    }
    assert encoded['trades'][0]['exitDates'] is None
    assert encoded['trades'][0]['legs'] == [option.to_dict(encode_json=True)]
    assert encoded['transactionCosts'] == {
        'tradeCostModel': {'entry': {'cost': 1.0, 'type': 'FixedCostModel'}, 'exit': None},
        'hedgeCostModel': None,
    }
    assert encoded['configuration'] == {'cashAccrual': False, 'combineRollSignalEntries': False}
    assert encoded['hedge'] == {'risk': 'Delta', 'frequency': '1b', 'riskPercentage': 100.0}
    decoded = _ConsumerCacheEntry.from_json(entry.to_json())
    assert decoded.trades[0].legs == (option.clone(name='leg_0'),)
    assert json.loads(decoded.to_json()) == encoded


def test_consumer_decoder_keyed_by_static_type_defaults():
    by_type = {
        next(f.default for f in dataclasses.fields(cls) if f.name in ('type', 'type_')): cls
        for cls in HedgeTypes.__subclasses__()
    }

    def decode(value: dict) -> HedgeTypes:
        return by_type[value['type']].from_dict(value)

    assert by_type == {'CustomDeltaHedge': CustomDeltaHedge, 'DeltaHedge': DeltaHedge}
    assert decode({'type': 'CustomDeltaHedge', 'amount': 1.5}) == CustomDeltaHedge(amount=1.5)
    assert decode({'type': 'DeltaHedge', 'model': 'Smile'}) == DeltaHedge(model=HedgeModel.Smile)


_SHIM_SCRIPT = """
import dataclasses, datetime as dt, json
from typing import Optional
from dataclasses_json import dataclass_json
from gs_quant.workflow import MarketRefOverride, WorkflowEntitlements


@dataclass_json
@dataclasses.dataclass
class Consumer:
    entitlements: Optional[WorkflowEntitlements] = None
    override: Optional[MarketRefOverride] = None


built = [WorkflowEntitlements.__pydantic_complete__, MarketRefOverride.__pydantic_complete__]
decoded = Consumer.from_dict(
    {
        'entitlements': {'version': 1, 'readers': [{'type': 'user', 'value': 'abc'}]},
        'override': {'asset': 'SPX', 'mktRefOverrideType': 'Spot', 'refDate': '2021-03-04'},
    }
)
print(json.dumps({
    'built_before_decoding': built,
    'decoded': [decoded.entitlements.readers[0].type_, decoded.override.ref_date == dt.date(2021, 3, 4)],
    'encoded': json.loads(decoded.to_json()),
}))
"""


def test_consumer_dataclass_json_class_decodes_before_anything_built_the_nested_classes():
    root = pathlib.Path(gs_quant.__file__).parents[1]
    result = subprocess.run([sys.executable, '-c', _SHIM_SCRIPT], capture_output=True, text=True, check=True, cwd=root)
    outcome = json.loads(result.stdout.splitlines()[-1])
    assert outcome['built_before_decoding'] == [False, False]
    assert outcome['decoded'] == ['user', True]
    assert outcome['encoded'] == {
        'entitlements': {'version': 1, 'readers': [{'type': 'user', 'value': 'abc'}]},
        'override': {'asset': 'SPX', 'mktRefOverrideType': 'Spot', 'refDate': '2021-03-04'},
    }
