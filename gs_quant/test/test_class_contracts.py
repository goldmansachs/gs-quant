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
import inspect
import json
import pathlib
import subprocess
import sys
import typing
import warnings

import pytest
from pydantic import ValidationError

import gs_quant
import gs_quant.api.gs.backtests_xasset.request  # noqa: F401
import gs_quant.api.gs.backtests_xasset.response  # noqa: F401
import gs_quant.backtests.actions  # noqa: F401
import gs_quant.backtests.backtest_objects  # noqa: F401
import gs_quant.backtests.backtest_utils  # noqa: F401
import gs_quant.backtests.data_sources  # noqa: F401
import gs_quant.backtests.strategy  # noqa: F401
import gs_quant.backtests.triggers  # noqa: F401
import gs_quant.data.fields  # noqa: F401
import gs_quant.instrument  # noqa: F401
import gs_quant.risk.core  # noqa: F401
import gs_quant.risk.transform  # noqa: F401
import gs_quant.workflow  # noqa: F401
from gs_quant.backtests.actions import Action
from gs_quant.backtests.backtest_objects import CashAccrualModel, TransactionModel
from gs_quant.backtests.data_sources import DataSource
from gs_quant.backtests.triggers import Trigger, TriggerRequirements
from gs_quant.base import Base, DictBase, HashableDict, Scenario
from gs_quant.common import Currency, MarketDataPattern
from gs_quant.test import dataclass_test_utils as utils

CLASSES = utils.generated_classes(utils.generated_modules())
utils.fill_field_caches_subclasses_first(CLASSES)

pytestmark = pytest.mark.filterwarnings('ignore:.*value of non-optional type:RuntimeWarning')


FAMILY_BASES = tuple(cls for cls in CLASSES if cls._is_family_base())
HAND_WRITTEN = tuple(
    sorted(
        (
            cls
            for cls in utils.subclasses(Base)
            if '__pydantic_fields__' in cls.__dict__
            and cls.__module__.startswith('gs_quant.')
            and not cls.__module__.startswith(('gs_quant.target.', 'gs_quant.test.'))
        ),
        key=lambda c: (c.__module__, c.__name__),
    )
)
POPULATED_CLASSES = tuple(cls for cls in CLASSES if cls not in FAMILY_BASES)
KNOWN_FAILURES = ()

_XASSET = 'gs_quant.api.gs.backtests_xasset.'
_DATATYPES = _XASSET + 'response_datatypes.'
_BACKTESTS = 'gs_quant.backtests.'
_ACTIONS = (
    'Action',
    'AddScaledTradeAction',
    'AddTradeAction',
    'AddWeightedTradeAction',
    'EarlyExitPositionLimitScaledAction',
    'EnterPositionQuantityScaledAction',
    'ExitAllPositionsAction',
    'ExitPositionAction',
    'ExitTradeAction',
    'HedgeAction',
    'RebalanceAction',
)
_TRIGGER_KINDS = (
    'Aggregate',
    'Date',
    'Event',
    'MeanReversion',
    'Mkt',
    'Not',
    'Portfolio',
    'TradeCount',
)
_TRIGGERS = (
    'Trigger',
    'TriggerRequirements',
    'OrdersGeneratorTrigger',
    'IntradayPeriodicTrigger',
    'IntradayTriggerRequirements',
    'PeriodicTrigger',
    'PeriodicTriggerRequirements',
    'RiskTriggerRequirements',
    'StrategyRiskTrigger',
    *(f'{kind}Trigger' for kind in _TRIGGER_KINDS),
    *(f'{kind}TriggerRequirements' for kind in _TRIGGER_KINDS),
)
_BACKTEST_OBJECTS = (
    'AggregateTransactionModel',
    'CashAccrualModel',
    'ConstantCashAccrualModel',
    'ConstantTransactionModel',
    'DataCashAccrualModel',
    'OisFixingCashAccrualModel',
    'PnlAttribute',
    'PnlDefinition',
    'ScaledTransactionModel',
    'TransactionModel',
)
PORTED_BACKTESTS = frozenset(
    {
        *(_BACKTESTS + f'actions.{name}' for name in _ACTIONS),
        *(_BACKTESTS + f'triggers.{name}' for name in _TRIGGERS),
        *(_BACKTESTS + f'backtest_objects.{name}' for name in _BACKTEST_OBJECTS),
        *(_BACKTESTS + f'data_sources.{name}' for name in ('DataSource', 'GenericDataSource', 'GsDataSource')),
        _BACKTESTS + 'backtest_utils.CustomDuration',
        _BACKTESTS + 'strategy.Strategy',
    }
)
PORTED_HAND_WRITTEN = frozenset(
    {
        'gs_quant.data.fields.AssetMeasure',
        'gs_quant.risk.core.MQVSValidationTarget',
        'gs_quant.risk.core.MQVSValidatorDefn',
        'gs_quant.risk.transform.ResultWithInfoAggregator',
        *(_XASSET + f'request.{name}' for name in ('BasicBacktestRequest', 'GenericBacktestRequest', 'RiskRequest')),
        *(_XASSET + f'response.{name}' for name in ('BacktestResponse', 'RiskResponse')),
        *(
            _DATATYPES + f'backtest_datatypes.{name}'
            for name in (
                'AdditionalResults',
                'AggregateCostModel',
                'Configuration',
                'DateConfig',
                'FixedCostModel',
                'Model',
                'RiskRequestParameters',
                'ScaledCostModel',
                'StrategyHedge',
                'Trade',
                'TradeEvent',
                'TradingCosts',
                'Transaction',
                'TransactionCostConfig',
            )
        ),
        *(_DATATYPES + f'risk_result.{name}' for name in ('RiskResults', 'RiskResultsByDate', 'RiskResultsError')),
        *PORTED_BACKTESTS,
        *(
            _DATATYPES + f'risk_result_datatypes.{name}'
            for name in (
                'DefnValuesWithData',
                'DictsWithData',
                'FloatWithData',
                'MatrixWithData',
                'RiskResultWithData',
                'StringWithData',
                'VectorWithData',
            )
        ),
    }
)
NEEDS_ARGUMENTS = frozenset(
    {
        'gs_quant.risk.core.MQVSValidatorDefn',
        _XASSET + 'request.BasicBacktestRequest',
        *(
            _DATATYPES + f'backtest_datatypes.{name}'
            for name in ('AggregateCostModel', 'Model', 'TradeEvent', 'Transaction', 'TransactionCostConfig')
        ),
        *(_DATATYPES + f'risk_result.{name}' for name in ('RiskResults', 'RiskResultsByDate', 'RiskResultsError')),
        _BACKTESTS + 'backtest_objects.PnlAttribute',
        _BACKTESTS + 'backtest_objects.PnlDefinition',
        _BACKTESTS + 'backtest_utils.CustomDuration',
        _BACKTESTS + 'data_sources.GsDataSource',
    }
)
RAISES_WHEN_BARE = frozenset(
    {
        _BACKTESTS + 'actions.HedgeAction',
        _BACKTESTS + 'actions.RebalanceAction',
        _BACKTESTS + 'data_sources.GenericDataSource',
        _BACKTESTS + 'triggers.IntradayTriggerRequirements',
    }
)
NAMED_WHEN_BARE = frozenset(
    _BACKTESTS + f'actions.{name}' for name in _ACTIONS if name not in ('Action', 'HedgeAction', 'RebalanceAction')
)
BACKTEST_FAMILY_BASES = (Action, CashAccrualModel, DataSource, TransactionModel, TriggerRequirements)


def _qualified(cls) -> str:
    return f'{cls.__module__}.{cls.__qualname__}'


def _needs_arguments(cls) -> bool:
    return inspect.isabstract(cls) or any(
        f.init and f.default is dataclasses.MISSING and f.default_factory is dataclasses.MISSING
        for f in dataclasses.fields(cls)
    )


BARE_HAND_WRITTEN = tuple(
    cls
    for cls in HAND_WRITTEN
    if not _needs_arguments(cls) and _qualified(cls) not in RAISES_WHEN_BARE | NAMED_WHEN_BARE
)


def _params(invariant: str) -> list:
    classes = POPULATED_CLASSES if invariant in utils.POPULATED else CLASSES
    return utils.class_params(invariant, classes, KNOWN_FAILURES)


@pytest.mark.parametrize('cls', _params('payload'))
def test_payload_populates_every_field(cls):
    utils.check_payload_populates_every_field(cls)


@pytest.mark.parametrize('cls', _params('repr'))
def test_default_instance_and_repr(cls):
    utils.check_default_instance_and_repr(cls)


@pytest.mark.parametrize('cls', _params('positional'))
def test_positional_construction(cls):
    utils.check_positional_construction(cls)


@pytest.mark.parametrize('cls', _params('kwargs'))
def test_camel_case_kwargs(cls):
    utils.check_camel_case_kwargs(cls)


@pytest.mark.parametrize('cls', _params('attributes'))
def test_attributes_by_both_names(cls):
    utils.check_attributes_by_both_names(cls)


@pytest.mark.parametrize('cls', _params('round_trip'))
def test_round_trip(cls):
    utils.check_round_trip(cls)


@pytest.mark.parametrize('cls', _params('wire_names'))
def test_wire_names(cls):
    utils.check_wire_names(cls)


@pytest.mark.parametrize('cls', _params('hash'))
def test_hash_survives_deepcopy(cls):
    utils.check_hash_survives_deepcopy(cls)


@pytest.mark.parametrize('cls', _params('pickle'))
def test_pickle_round_trip(cls):
    utils.check_pickle_round_trip(cls)


@pytest.mark.parametrize('cls', _params('replace'))
def test_replace_matches_clone(cls):
    utils.check_replace_matches_clone(cls)


@pytest.mark.parametrize('cls', _params('dataclass'))
def test_dataclass_fields_match_properties(cls):
    utils.check_dataclass_fields_match_properties(cls)


@pytest.mark.parametrize('cls', utils.class_params('defaults', CLASSES + BARE_HAND_WRITTEN, KNOWN_FAILURES))
def test_bare_instance_matches_default_instance(cls):
    utils.check_bare_instance_matches_default_instance(cls)


def test_hand_written_classes_are_covered():
    assert PORTED_HAND_WRITTEN <= {_qualified(cls) for cls in HAND_WRITTEN}
    assert len(PORTED_BACKTESTS) == 51
    assert {_qualified(cls) for cls in HAND_WRITTEN if _needs_arguments(cls)} == NEEDS_ARGUMENTS
    assert RAISES_WHEN_BARE | NAMED_WHEN_BARE <= {_qualified(cls) for cls in HAND_WRITTEN if not _needs_arguments(cls)}


def _hand_written(names) -> list:
    return [cls for cls in HAND_WRITTEN if _qualified(cls) in names]


@pytest.mark.parametrize('cls', _hand_written(RAISES_WHEN_BARE), ids=lambda c: c.__name__)
def test_bare_instance_raises_in_post_init(cls):
    with pytest.raises((TypeError, AttributeError)):
        cls()


@pytest.mark.parametrize('cls', _hand_written(NAMED_WHEN_BARE), ids=lambda c: c.__name__)
def test_bare_instance_matches_default_instance_with_a_name(cls):
    with warnings.catch_warnings():
        warnings.simplefilter('error')
        instance = cls(name='named')
        defaults = {f.name: None if f.default is dataclasses.MISSING else f.default for f in utils.init_fields(cls)}
        assert instance == cls(**{**defaults, 'name': 'named'})
        instance.to_dict()
        instance.to_dict(encode_json=True)


@pytest.mark.parametrize('cls', [cls for cls in HAND_WRITTEN if _needs_arguments(cls)], ids=lambda c: c.__name__)
def test_bare_construction_needs_arguments(cls):
    with pytest.raises(TypeError if inspect.isabstract(cls) else ValidationError):
        cls()


@pytest.mark.parametrize('holder, fld, member', utils.family_params(CLASSES, KNOWN_FAILURES))
def test_family_member_round_trips_through_base_field(holder, fld, member):
    utils.check_family_member_round_trips_through_base_field(holder, fld, member)


@pytest.mark.parametrize('cls', FAMILY_BASES + BACKTEST_FAMILY_BASES, ids=lambda c: c.__name__)
def test_family_base_needs_a_member_tag_to_decode(cls):
    assert cls().to_dict() == {}
    assert hash(cls()) == hash(cls())
    with pytest.raises(ValueError, match=f'No {cls.__name__} subclass for'):
        cls.from_dict({})


def test_trigger_needs_a_member_tag_to_decode():
    with pytest.raises(ValueError, match='No Trigger subclass for'):
        Trigger.from_dict({})


@dataclasses.dataclass
class _UnionTypeAnnotations:
    rate: 'float | None' = None
    tenor: 'dt.date | str | None' = None
    level: 'dt.date | float | None' = None
    tags: 'tuple[str, ...] | None' = None
    currency: 'Currency | None' = None
    weights: 'dict[str, float] | None' = None
    pattern: 'MarketDataPattern | None' = None


@dataclasses.dataclass
class _TypingUnionAnnotations:
    rate: typing.Optional[float] = None
    tenor: typing.Optional[typing.Union[dt.date, str]] = None
    level: typing.Optional[typing.Union[dt.date, float]] = None
    tags: typing.Optional[tuple[str, ...]] = None
    currency: typing.Optional[Currency] = None
    weights: typing.Optional[dict[str, float]] = None
    pattern: typing.Optional[MarketDataPattern] = None


def test_payload_builder_reads_both_union_spellings():
    union_type = utils.payload(_UnionTypeAnnotations)
    assert set(union_type) == {f.name for f in dataclasses.fields(_UnionTypeAnnotations)}
    assert union_type == utils.payload(_TypingUnionAnnotations)


@dataclasses.dataclass
class _DictFields:
    overrides: typing.Optional[HashableDict] = None
    parameters: typing.Optional[DictBase] = None


def test_payload_builder_samples_hashable_dicts():
    sent = utils.payload(_DictFields)
    assert sent == {'overrides': {'k': 1.0}, 'parameters': {'k': 1.0}}
    assert set(sent) == utils.expected_payload_keys(_DictFields)


def test_parameterised_generics_are_not_classes():
    assert utils.is_class(Scenario)
    generics = (tuple[Scenario, ...], dict[str, float], typing.Optional[Scenario], float | None, typing.Any)
    assert not any(utils.is_class(tp) for tp in generics)
    assert utils.family_base_of(typing.Optional[tuple[Scenario, ...]]) is Scenario
    assert utils.family_base_of(tuple[tuple[Scenario, ...], ...]) is None


@dataclasses.dataclass
class _QuotedSelfReference:
    children: typing.Optional[tuple['_QuotedSelfReference', ...]] = None


def test_type_hints_resolve_quoted_names_in_builtin_generics():
    hint = utils.type_hints(_QuotedSelfReference)['children']
    assert hint == typing.Optional[tuple[_QuotedSelfReference, ...]]
    assert utils.payload(_QuotedSelfReference) == {'children': [{'children': [{}]}]}


_IMPORT_ORDER_CASES = {
    'Scenario': ('gs_quant.base', 'Scenario', 'gs_quant.risk', 'RollFwd', "date='1m', realise_fwd=True"),
    'RiskMeasureParameter': (
        'gs_quant.base',
        'RiskMeasureParameter',
        'gs_quant.common',
        'CurrencyParameter',
        "value='USD'",
    ),
}

_IMPORT_ORDER_SCRIPT = """
import dataclasses, json
from {parent_module} import {parent}
{parent}.properties()
from {module} import {cls}
obj = {cls}({kwargs})
print(json.dumps({{
    'as_dict': sorted(obj.as_dict()),
    'set_fields': sorted(f.name for f in dataclasses.fields(obj) if getattr(obj, f.name) is not None),
    'properties': sorted({cls}.properties()),
    'fields': sorted(f.name for f in dataclasses.fields({cls})),
}}))
"""


@pytest.mark.parametrize('case', _IMPORT_ORDER_CASES)
def test_parent_touched_first_keeps_subclass_fields(case):
    parent_module, parent, module, cls, kwargs = _IMPORT_ORDER_CASES[case]
    script = _IMPORT_ORDER_SCRIPT.format(
        parent_module=parent_module, parent=parent, module=module, cls=cls, kwargs=kwargs
    )
    root = pathlib.Path(gs_quant.__file__).parents[1]
    result = subprocess.run([sys.executable, '-c', script], capture_output=True, text=True, check=True, cwd=root)
    seen = json.loads(result.stdout.splitlines()[-1])
    assert seen['as_dict'] == seen['set_fields']
    assert seen['properties'] == seen['fields']


_BUILD_SCRIPT = """
import dataclasses, importlib, inspect, json, pkgutil
from pydantic.dataclasses import rebuild_dataclass
import gs_quant.target


def generated_classes():
    for info in pkgutil.iter_modules(gs_quant.target.__path__):
        module = importlib.import_module(f'gs_quant.target.{info.name}')
        for cls in vars(module).values():
            if isinstance(cls, type) and cls.__module__ == module.__name__ and dataclasses.is_dataclass(cls):
                yield cls


def init_names(cls):
    return [f.name for f in dataclasses.fields(cls) if f.init]


def check(cls, problems):
    name = cls.__qualname__
    if cls.__pydantic_complete__:
        problems.append(f'{name} was built before first use')
    signature = list(inspect.signature(cls).parameters)
    rebuild_dataclass(cls, raise_errors=True)
    if not cls.__pydantic_complete__:
        problems.append(f'{name} did not build')
    if list(inspect.signature(cls).parameters) != signature or signature != init_names(cls):
        problems.append(f'{name} signature changed with the build')
    instance = cls()
    renamed = {n: w for n, w in cls._wire_names().items() if n != w and n in init_names(cls)}
    for field_name, wire in renamed.items():
        if getattr(cls(**{wire: None}), field_name) is not None:
            problems.append(f'{name}({wire}=None)')
    for kwargs in ({'not_a_field': 1}, *({f.name: f.default} for f in dataclasses.fields(cls) if not f.init)):
        try:
            cls(**kwargs)
            problems.append(f'{name} accepted {sorted(kwargs)}')
        except TypeError:
            pass
    for f in dataclasses.fields(cls):
        if not f.init:
            try:
                setattr(instance, f.name, f.default)
                problems.append(f'{name}.{f.name} accepted assignment')
            except ValueError:
                pass


problems, built = [], 0
for cls in generated_classes():
    if '__pydantic_fields__' in cls.__dict__:
        check(cls, problems)
        built += 1
print(json.dumps({'built': built, 'problems': problems}))
"""


def _run_fresh(script: str) -> dict:
    root = pathlib.Path(gs_quant.__file__).parents[1]
    command = [sys.executable, '-c', script]
    result = subprocess.run(command, capture_output=True, text=True, check=True, cwd=root, timeout=120)
    return json.loads(result.stdout.splitlines()[-1])


def test_every_generated_class_defers_its_build_and_builds_completely():
    outcome = _run_fresh(_BUILD_SCRIPT)
    assert outcome['problems'] == []
    assert outcome['built'] == sum('__pydantic_fields__' in cls.__dict__ for cls in CLASSES) > 600


_CONCURRENT_FIRST_USE_SCRIPT = """
import json, threading, warnings
import gs_quant.instrument as instruments
from gs_quant.base import _unvalidated
from gs_quant.common import RiskPosition
from gs_quant.instrument import Instrument

warnings.simplefilter('ignore')
classes = sorted(
    {c for c in vars(instruments).values()
     if isinstance(c, type) and issubclass(c, Instrument) and '__pydantic_fields__' in c.__dict__},
    key=lambda c: c.__name__,
)
payloads = [
    {'assetClass': c.__dataclass_fields__['asset_class'].default.value,
     'type': c.__dataclass_fields__['type_'].default.value}
    for c in classes
]
unbuilt = [_unvalidated(c) for c in classes]
first_uses = (
    lambda i: classes[i](),
    lambda i: Instrument.from_dict(payloads[i]),
    lambda i: setattr(unbuilt[i], 'name', 'x'),
    lambda i: unbuilt[i].to_dict(),
    lambda i: RiskPosition.from_dict({'instrument': payloads[i]}),
)
barrier = threading.Barrier(len(first_uses))
errors = []


def use_every_class(use):
    barrier.wait()
    for i in range(len(classes)):
        try:
            use(i)
        except Exception as e:
            errors.append(f'{classes[i].__name__}: {e!r}')


threads = [threading.Thread(target=use_every_class, args=(use,)) for use in first_uses]
for t in threads:
    t.start()
for t in threads:
    t.join()
unassignable = []
for cls in classes:
    try:
        cls().name = 'y'
    except Exception as e:
        unassignable.append(f'{cls.__name__}: {e!r}')
print(json.dumps({
    'classes': len(classes),
    'built': sum(c.__pydantic_complete__ for c in classes),
    'errors': errors,
    'unassignable': unassignable,
}))
"""


def test_concurrent_first_use_leaves_every_class_assignable():
    outcome = _run_fresh(_CONCURRENT_FIRST_USE_SCRIPT)
    assert outcome['errors'] == []
    assert outcome['unassignable'] == []
    assert outcome['built'] == outcome['classes'] > 100


_GENERATED_INSTRUMENTS_FIRST_SCRIPT = """
import json
import gs_quant.target.instrument
from gs_quant.common import RiskPosition
from gs_quant.instrument import Instrument

swap = {'assetClass': 'Rates', 'type': 'Swap', 'payOrReceive': 'Pay'}
print(json.dumps([
    type(Instrument.from_dict(swap)).__name__,
    type(Instrument.from_dict({'assetClass': 'Cash', 'type': 'Currency'})).__name__,
    type(RiskPosition.from_dict({'instrument': swap}).instrument).__name__,
]))
"""


def test_instruments_decode_when_the_generated_module_is_imported_first():
    assert _run_fresh(_GENERATED_INSTRUMENTS_FIRST_SCRIPT) == ['IRSwap', 'Forward', 'IRSwap']
