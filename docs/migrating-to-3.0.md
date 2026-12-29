# Migrating to gs-quant 3.0

gs-quant 3.0 replaces dataclasses-json with pydantic. The generated and hand-written classes stay dataclasses, with the
same names, modules, constructors and `to_dict`/`from_dict`/`to_json`/`from_json` methods. This guide lists what
changes and what you can fix on 2.x now.

## 1. At a glance

| When | What reaches you |
|---|---|
| Now, on 2.x | gs-quant 2.3.0 carries regenerated classes ([§4](#4-already-in-2x-the-regenerated-classes)) |
| 3.0.0 | everything in [§5](#5-what-changes-in-30) |
| 3.1 | the dataclasses-json metadata shim ([D-17](#d-17-the-dataclasses-json-metadata-shim-30-only)) and the deprecated `optional_*_config` literals ([D-19](#d-19-removed-names)) are removed |

No 2.x releases are planned after 3.0. Staying on 2.x means staying on the last 2.x release.

### What to do on 2.x now

Each of these works on 2.x and on 3.0:

1. Move to pydantic ≥ 2.11 ([§3.1](#31-pydantic--211-and-python--310)).
2. Declare dataclasses-json and marshmallow yourself if you import them ([§3.2](#32-declare-dataclasses-json-and-marshmallow-yourself)).
3. Give your dataclasses-json fields their own codecs where they hold dates, gs-quant classes or float-or-string
   values ([D-11](#d-11-no-global-codecs), [D-17](#d-17-the-dataclasses-json-metadata-shim-30-only)).
4. Replace removed and deprecated names ([D-19](#d-19-removed-names)).
5. Catch `ValueError` as well as `TypeError` around construction and decoding ([D-14](#d-14-pydantics-defaults)).
6. Read annotations with `typing.get_type_hints` ([D-22](#d-22-string-annotations)).
7. Convert values yourself in stdlib `@dataclass` subclasses of `Base` ([D-29](#d-29-other-changes)).
8. Construct `VisualStructuringReport` with keyword arguments only, and don't pass `report_type`
   ([D-29](#d-29-other-changes)).
9. If you're not ready when 3.0 ships, pin below 3 with a separate requirement entry ([§3.3](#33-not-ready-pin-below-3-as-a-separate-entry)).

## 2. How to read the before/after examples

"2.x" is today's behaviour and "3.0" is the new one. A fix labelled **2.x and 3.0** can land now. A fix labelled
**3.0 only** can't, and says why.

## 3. Before you upgrade

### 3.1 pydantic ≥ 2.11 and Python ≥ 3.10

gs-quant 3.0 depends on `pydantic>=2.11,<3` (today pydantic is only in the `mcp` extra) and keeps Python ≥ 3.10.
Older pydantic makes importing ~2,300 classes too slow. On Python 3.14 you need a pydantic newer than 2.11,
because 2.11 doesn't support 3.14.

**Fix (2.x and 3.0):** move to pydantic ≥ 2.11 now. gs-quant 2.x doesn't constrain pydantic.

### 3.2 Declare dataclasses-json and marshmallow yourself

3.0 drops dataclasses-json and marshmallow from gs-quant's runtime dependencies. If your code
imports `dataclasses_json` or `marshmallow` and you get them only through gs-quant, imports fail after the upgrade.

**Fix (2.x and 3.0):** add them to your own requirements.

### 3.3 Not ready? Pin below 3 as a separate entry

Add the upper bound as its **own** requirement entry. Don't merge it into the existing specifier:

```toml
# Before
dependencies = ["gs-quant>=2.2.9"]

# After
dependencies = ["gs-quant>=2.2.9", "gs-quant<3"]
```

```text
# requirements.txt / requirements.in
gs-quant==2.2.9
gs-quant<3
```

Delete the extra entry when you're ready. Recent pip and uv accept the same package twice.

## 4. Already in 2.x: the regenerated classes

The generated classes were regenerated from the current service definitions. You meet this in the first
gs-quant release after 2.2.9: gs-quant 2.3.0 is the first to contain the regenerated classes. Most changes are new classes and fields.
The ones that can break code:

| Change | Fix |
|---|---|
| `gs_quant.target.data.DBConfig` is now `SnowflakeConfig`, with the same fields plus `name` and the same wire form | import `SnowflakeConfig`. `DBConfig` stays importable from `gs_quant.data.dataset` as an alias |
| `IndicesEditInputs`, `ISelectRequest`, `ISelectActionRequest` and `ISelectIndexParameter` are gone from `gs_quant.target.indices`, and the first three from `gs_quant.api.gs.indices` | no compatible replacement. Pass `CustomBasketsEditInputs` (or a dict) to the indices `edit` call |
| Fields the service no longer serves are gone: `DataSetParameters.sla`, `AnalyticsScreen.entitlements`, `CommodPhysicalForwardSeries.native_quantity_units`, `PnlResult.factor_cross_sectional_standard_deviation` | stop passing them (`TypeError`) |
| `HedgeFundParameters.strategy`, `MarketDataMapping.asset_types` and `CommodPhysicalForwardSeries.fixed_price_currencies` hold plain strings, not enum members. `IRXccySwap`/`IRXccySwapFixFix` notionals accept a float or a string | compare with strings |

Classes that moved into `gs_quant.target.common` stay importable from their old modules.

## 5. What changes in 3.0

### D-8: Pydantic dataclasses

The classes become pydantic dataclasses on a hand-written `Base` mixin, not `BaseModel`s. **These keep working
unchanged:**

* `dataclasses.fields/replace/is_dataclass/asdict`;
* orjson;
* positional and camelCase construction, camelCase attributes for fields (but see [D-29](#d-29-other-changes)),
  `inspect.signature`;
* hashing and equality (including `name`), `copy`/`deepcopy`;
* pickles, in both directions between 2.x and 3.0, except the backtest strategy model: a 2.x pickle of a strategy,
  trigger or action loads in 3.0 with `transaction_cost` reset to the default (`transaction_cost_exit` is kept), and
  the reverse. Let caches
  written by 2.x expire, or clear them, when you upgrade;
* your stdlib `@dataclass` subclasses of `Base` (but see [D-29](#d-29-other-changes));
* your dataclasses-json classes that nest gs-quant classes (until 3.1, [D-17](#d-17-the-dataclasses-json-metadata-shim-30-only)).

Four things change:

* The backtest family bases decode by tag: `Action.from_dict(d)`, `TriggerRequirements.from_dict(d)` and the bases
  of triggers, data sources, transaction and cash-accrual models return the subclass `d['class_type']` names, and
  raise `ValueError('No … subclass')` without one. A subclass you define after import decodes too.
* The zero-field bases of `oneOf` unions (`HedgeTypes`, `SingleMarket`, …) gain `to_dict`/`from_dict` and hashing.
* Classes with forward references, such as `PortfolioTree` with its `tuple['PortfolioTree', ...]`, decode and coerce
  values where 2.x raises `TypeError`.
* When pydantic serialises a gs-quant object it finds in a model or a plain value, such as a `dict[str, Any]` field
  dumped with `model_dump_json(by_alias=True)`, or with `pydantic_core.to_jsonable_python` (`by_alias=True` by
  default), 2.x writes attribute names and every `None`, whatever the options. 3.0 writes what `to_dict()` writes
  when the call passes `by_alias=True` and `exclude_none=True`. Other options apply to everything except `name`,
  nested polymorphic members (instruments, scenarios and the like) and markets, which stay as `to_dict()` writes them.
  **Fix (2.x and 3.0):** call `dataclasses.asdict` first.

```python
from gs_quant.target.portfolios import PortfolioTree
from gs_quant.workflow import HedgeTypes

HedgeTypes.from_dict({'type': 'DeltaHedge'})
# 2.x: AttributeError: type object 'HedgeTypes' has no attribute 'from_dict'
# 3.0: a DeltaHedge

hash(HedgeTypes())
# 2.x: TypeError: unhashable type: 'HedgeTypes'
# 3.0: works

PortfolioTree.from_dict({'tagName': 'a', 'subPortfolios': [{'tagName': 'b'}]}).sub_portfolios
# 2.x: TypeError on Python 3.11 and later (3.10 decodes it)
# 3.0: a tuple holding one PortfolioTree
```

### D-11: No global codecs

Importing gs_quant today registers codecs in `dataclasses_json.global_config`, keyed on types. dataclasses-json
applies them to **every** dataclasses-json class in the process, including yours:

* `to_dict()` and `to_json()` turn any `date`, `datetime` or `time` value into an ISO string, whatever the field's
  annotation. Datetimes get milliseconds and `Z`.
* `from_dict()` parses fields typed `date`, `datetime`, `time` or `Union[date, str]` (a date or a tenor), and turns
  numeric strings into floats in `Union[float, str]` fields. This applies inside `Optional`, `tuple` and `dict` too:
  `tuple[float | str, ...]` decodes `['1.5', 'ATMF']` to `(1.5, 'ATMF')`. The one exception is a top-level field typed
  `date` (not `Optional`), `Union[date, str]` or `Union[float, str]` in a module with
  `from __future__ import annotations`, which isn't decoded.
* Fields typed `Instrument`, `InstrumentBase`, `HedgeTypes`, `QuoteReport` or `CustomComments`, or `Optional` tuples
  of the last three, decode polymorphically.

3.0 registers nothing, and gs-quant stops importing dataclasses-json. In your classes:

```python
@dataclass_json
@dataclass
class Response:
    as_of: dt.date | None = None
    leg: Instrument | None = None

Response(dt.date(2024, 1, 2)).to_json()
# 2.x: '{"as_of": "2024-01-02", "leg": null}'
# 3.0: TypeError: Object of type date is not JSON serializable   (to_dict() returns the date object)

Response.from_dict({'as_of': '2024-01-02', 'leg': {'assetClass': 'Rates', 'type': 'Swap'}})
# 2.x: as_of=date(2024, 1, 2), leg=IRSwap(...)
# 3.0: as_of='2024-01-02' (a str), leg left as a dict or an empty object; ISO datetime strings raise
```

**Fix (2.x and 3.0):** give each such field its own codec. Per-field metadata wins over `global_config`, and the
functions are gs-quant's own, which stay public in 3.0 (`gs_quant.json_convertors` keeps today's
decoders and encoders):

```python
import datetime as dt
from dataclasses import dataclass, field

from dataclasses_json import config, dataclass_json
from gs_quant.instrument import Instrument
from gs_quant.json_convertors import (decode_date_or_str, decode_date_tuple, decode_datetime, decode_float_or_str,
                                      decode_hedge_type, decode_optional_date, encode_date_or_str, encode_date_tuple,
                                      encode_datetime, encode_dictable)
from gs_quant.workflow import HedgeTypes

DATE = config(encoder=encode_date_or_str, decoder=decode_optional_date)
DATE_OR_TENOR = config(encoder=encode_date_or_str, decoder=decode_date_or_str)
DATES = config(encoder=encode_date_tuple, decoder=decode_date_tuple)
DATETIME = config(encoder=encode_datetime, decoder=decode_datetime)
FLOAT_OR_STR = config(decoder=decode_float_or_str)
FLOATS_OR_STRS = config(decoder=lambda xs: xs and tuple(decode_float_or_str(x) for x in xs))
INSTRUMENT = config(encoder=encode_dictable, decoder=Instrument.from_dict)
HEDGE = config(encoder=encode_dictable, decoder=decode_hedge_type)


@dataclass_json
@dataclass
class Response:
    as_of: dt.date | None = field(default=None, metadata=DATE)
    expiry: dt.date | str | None = field(default=None, metadata=DATE_OR_TENOR)
    dates: tuple[dt.date, ...] | None = field(default=None, metadata=DATES)
    stamp: dt.datetime | None = field(default=None, metadata=DATETIME)
    level: float | str | None = field(default=None, metadata=FLOAT_OR_STR)
    strikes: tuple[float | str, ...] | None = field(default=None, metadata=FLOATS_OR_STRS)
    leg: Instrument | None = field(default=None, metadata=INSTRUMENT)
    hedge: HedgeTypes | None = field(default=None, metadata=HEDGE)
```

This was checked on 2.x: the output is identical with gs-quant's registrations in place and with them removed. Some
details:

* dataclasses-json calls an encoder with `None` but never a decoder, so encoders must accept `None`. The ones above do.
* A field with only a decoder still needs an encoder if it can hold dates. For dicts keyed by date, use
  `decoder=decode_dict_date_key` and an encoder such as
  `lambda d: d and {k.isoformat(): v for k, v in d.items()}`.
* Moving the class to pydantic or to a plain dataclass with its own `to_dict` also works, on both versions.

**Stopgap (2.x and 3.0) for repos with many such fields:** register gs-quant's own functions in your package's
`__init__`. For example, `global_config.encoders[dt.date] = dt.date.isoformat`,
`global_config.encoders[dt.datetime] = encode_datetime`, `global_config.decoders[dt.date] = decode_optional_date`, and
so on for each key you rely on (gs-quant 2.x's `base.py` lists them). They are the same functions, so import order
doesn't matter on 2.x. But it keeps the process-wide side effect that D-11 removes from gs-quant.

gs-quant 3.0 doesn't depend on dataclasses-json; declare it yourself if you use it
([§3.2](#32-declare-dataclasses-json-and-marshmallow-yourself)). The backtest modules no longer carry names they imported
for their own use: dataclasses-json's (`gs_quant.backtests.actions.config`, `dataclass_json`, …) and others, for
example (`dc_decode`, `decode_duration`, `encode_duration`, `RiskMeasure`, `Instrument` and `Transformer` from `actions`;
`decode_iso_date_or_datetime`, `decode_date_tuple`, `trigger_field` and `triggers_field` from `triggers`;
`encode_timedelta` from `backtest_utils`; `Priceable` from `strategy` and `instrument.core`; the codec functions
`gs_quant.base` re-exported from `json_convertors`, such as `decode_optional_date`). `CustomDuration` stays
importable from `actions`. **Fix (2.x and 3.0):** import each name from the module that defines it.
`json_convertors.dc_decode` is removed (D-19).

`gs_quant.workflow.workflow`, which only registered the `HedgeTypes` codecs, is removed, and so are the names
`gs_quant.workflow` re-exported from it by accident (`global_config`, `decode_hedge_type`, `decode_hedge_types`,
`Optional`). **Fix (2.x and 3.0):** import `decode_hedge_type(s)` from `gs_quant.json_convertors` and `Optional`
from `typing`.

`gs_quant.quote_reports.core` no longer re-exports `global_config`, `VisualStructuringReport`, `BinaryImageComments`,
`HyperLinkImageComments`, `CustomDeltaHedge`, `DeltaHedge` or `Union`. **Fix (2.x and 3.0):** import the five classes
from `gs_quant.workflow`, `global_config` from `dataclasses_json` and `Union` from `typing`.

### D-12: One coercion pipeline

Construction, assignment, nested dicts and `from_dict` run the same validators.

```python
swap = IRSwap(termination_date='2030-01-02', notional_amount='1000000')
# 2.x: swap.termination_date == '2030-01-02', swap.notional_amount == '1000000'
#      (but IRSwap.from_dict({'terminationDate': '2030-01-02'}) gives date(2030, 1, 2))
# 3.0: swap.termination_date == date(2030, 1, 2), swap.notional_amount == 1000000.0
```

Tenors (`'10y'`) and non-numeric strings (`'ATMF'`) stay strings. Dates still go out as ISO strings, so an ISO date
you passed in goes out unchanged, but a date in another accepted format (`'28Jul30'`, or an Excel serial number) goes
out as `'2030-07-28'`. Numeric strings in float-or-string fields go out as numbers: `to_dict()` and request bodies
carry `1000000.0` where 2.x sent `'1000000'`, because the float-or-string codec has no serializer.

What can break:

* code that inspects the value it passed in, such as `swap.termination_date == '2030-01-02'` or `str(swap.strike)` in
  a cache key;
* payload fixtures and expected request bodies built from objects constructed with numeric strings or non-ISO dates;
* orjson output of such a value.

**Fix (2.x and 3.0):** construct with the type you expect (`dt.date(2030, 1, 2)`, `1e6`). The object and its
`to_dict()` are then the same on 2.x and 3.0.

Defaults run the same validators, so a generated default whose literal doesn't match its field's type is converted
when you construct without that argument. In gs-quant this changes nine int defaults in float fields:
`FXVarianceSwap().premium` is `0` in 2.x and `0.0` in 3.0, and the same goes for the `premium` of `FXVolatilitySwap`,
`FXCorrelationSwap` and `FXForwardVolatilityAgreement`, `BloombergPublishParameters.close_precision` and
`tick_precision`, `EqBasketRebalanceCustomFrequencyRule.every`, and `market_participation_rate` on
`FactorHedgeParameters` and `PerformanceHedgeParameters`. String defaults of enum fields, such as
`CustomBasketsEditInputs().asset_class`, already became enum members in 2.x and still do. **Fix (2.x and 3.0):** pass
the value as a float (`premium=0.0`).

The backtest classes validate on construction too. A data source, cost model, trigger requirement or action must
be an instance of its family base, so a duck-typed object or a bare `MagicMock` raises `ValidationError`
(`MagicMock(spec=DataSource)` passes); numeric strings in float fields become floats; and a single action,
trigger or priceable still constructs where several are expected. **Fix (2.x and 3.0):** subclass the family base
for your own data sources and models.

### D-13: Bug fixes

3.0 fixes these rather than preserving them:

* **Polymorphic fields.** Fields typed with an abstract or `oneOf` base decode to the concrete subclass, where today
  the payload is dropped and an empty base object comes back. This covers `RiskPosition.instrument`,
  `MultiScenario.scenarios` and the generated union families. A payload whose discriminator is missing or matches no
  subclass raises `ValueError('No X subclass for …')`.
* **`Priceable` fields** such as `RiskPosition.instrument` decode a payload that carries `assetId` and neither
  `assetClass` nor `type` as `AssetIdPriceable`, where today the id is lost in an empty `Priceable`. Other payloads
  without `assetClass` or `type` raise, except `{}`, which decodes as `None` (today an empty `Priceable`).
  `InstrumentBase` fields (`Position.instrument`, `AssetToInstrumentResponse.instrument`) raise for them and decode
  `{}` as `None`, as today.
* **Unions of dataclasses** decode to the matching member instead of always the first. Where the members carry a
  static tag (in gs-quant, the backtest transaction-cost models), the tag decides (`gs_quant.base.StaticUnion`), and a
  payload whose tag is missing or unknown raises `ValidationError` instead of decoding as the first member. Other
  unions (`Hedge.parameters`, `Portfolio.parameters`, …) take the member whose fields the payload matches best.
* **Composite unions** such as `Union[date, float]` are decoded instead of left raw.
* **Wire names.** All-caps fields are written and read as the services send them, for example
  `CommodityPowerNode(ISO='PJM').to_dict()` gives `{'ISO': 'PJM'}` where today it gives `{'iSO': 'PJM'}`, and
  `from_dict` no longer reads `iSO`. The same goes for `RIC` (today `rIC`) and `ID` (today `iD`). Keys with `-`, `.`,
  space, `;` or `:` keep their punctuation both ways.
* **Backtests.** These round trips now work: `Strategy.to_json()` with dated instruments, `cash_accrual` keeping its
  type and rate, scaled and aggregate cost models inside actions, timedelta durations, `dict[date, X]` fields,
  `GsDataSource(min_date=None).to_dict()`, and duplicate-action detection. Cash-accrual models get new
  `class_type` tags, `constant_cash_accrual_model` and `data_cash_accrual_model`. The legacy `cash_accrual_model`
  still decodes: to `DataCashAccrualModel` when the payload has a `data_source`, otherwise to
  `ConstantCashAccrualModel`. `AggregateTransactionModel` gets a tag, `aggregate_transaction_model`. Timedelta trade
  durations are written as a number of seconds (`timedelta(days=5, minutes=3)` as `432180`) where 2.x wrote
  `'5d3m'` and read it back as a string; strings keep their meaning. Risk measures in `scaling_risk`,
  `ScaledTransactionModel.scaling_type` and `PnlAttribute` keep their name and parameters, `risk_transformation`
  decodes as a `ResultWithInfoAggregator`, the dates in `holiday_calendar`, `early_exits` and
  `CustomDuration.durations` decode as dates, and `dated_priceables` instruments keep their names. A strategy
  whose `initial_portfolio` is keyed by date still can't be serialised.
* **xasset backtest responses.** `AdditionalResults.hedge_pnl` decodes its keys to `date`s (2.x left them as
  strings), date-keyed `RiskResultsByDate` results decode (2.x raised), and an aggregate cost model nested in another
  decodes.

```python
from gs_quant.instrument import IRSwap
from gs_quant.risk import MultiScenario
from gs_quant.target.risk import RiskPosition

swap = IRSwap('Pay', '10y', 'USD', fixed_rate=0.01)
RiskPosition.from_dict({'instrument': swap.to_dict()}).instrument
# 2.x: Priceable(), an empty base object
# 3.0: an IRSwap

RiskPosition.from_dict({'instrument': {'assetId': 'MA123'}}).instrument
# 2.x: Priceable(), the asset id lost
# 3.0: an AssetIdPriceable with asset_id 'MA123'

MultiScenario.from_dict({'scenarios': [{'scenarioType': 'NoSuchScenario'}]}).scenarios
# 2.x: a tuple holding a bare Scenario, whose repr raises
# 3.0: ValueError: No Scenario subclass for {'scenarioType': 'nosuchscenario'}
#      (raised inside a field, so pydantic reports it as a ValidationError, a ValueError subclass)
```

**What to check:** fixtures or code that read or write the old wire names, expect an empty base object, build union
payloads without their tag, or pin the `cash_accrual_model` tag in output. **Fix (2.x and 3.0):** accept both forms,
for example `d.get('RIC', d.get('rIC'))`, and keep the tag in payloads you build (`to_dict()` writes it).

### D-14: pydantic's defaults

* Ints in float fields become floats: `IRSwap(fee=1).fee` is `1` in 2.x and `1.0` in 3.0. In backtests this covers
  `risk_percentage`, `trigger_level`, `scaling_level`, `rate` and the like, in objects and request bodies.
* numpy scalars become Python values.
* The string `'false'` decodes to `False` in bool fields.
* Bad values (an unknown enum, an unparsable date) raise `pydantic.ValidationError`, a `ValueError` subclass, where
  today dataclasses-json raises `ValueError` or `TypeError`. A strategy payload whose trigger, action or data source
  fails its own checks raises `ValidationError` where 2.x raised `ValueError('Failed to de-serialise …')`.
* Ints in float results too: `FloatWithData(result=2).result` is `2.0`, so `3 + FloatWithData(result=2)` raises
  `TypeError`, as `3 + FloatWithData(result=2.5)` already does in 2.x. Add floats (`3.0 + …`).
* A missing required argument raises `ValidationError` where 2.x raised `TypeError` (`Transaction()`,
  `MQVSValidatorDefn()`, the xasset classes with required fields).
* Unknown kwargs, static fields passed as kwargs, and positional-argument errors still raise `TypeError`.

**Fix (2.x and 3.0):** catch `(TypeError, ValueError)` wherever you catch `TypeError` around construction or decoding.

### D-15: Response decoding

Typed responses are decoded strictly, with leniency added only where real data fails. What changes:

* An unknown report type in a `reports` field raises `ValidationError` (`No QuoteReport subclass for …`) where 2.x
  decoded it as `None`. Unknown comment types in `comments` and hedge types in `hedge_instruction` raise the same way,
  and so do the factories `quote_report_from_dict`, `custom_comment_from_dict`, `hedge_type_from_dict` and
  `json_convertors.decode_hedge_type(s)` (`ValueError('No … subclass …')`).
* Arrays in every class a response can contain, request classes such as instruments and scenarios among them, accept
  `null` elements and keep them as `None`. 2.x turned a `null` in a string array into `'None'`, and raised in some
  other arrays.
* Arrays in classes no response contains, such as `SaveQuoteRequest`, don't: a `None` element raises
  `ValidationError` where 2.x let it through.

**Fix (2.x and 3.0):** leave `None` out of arrays you send. If you relied on unknown report, comment or hedge types
decoding as `None`, drop those entries before decoding. Report a decode failure on real service data as a gs-quant bug.

### D-16: Output formatting and cache keys

`to_json()` formatting and `str(value)`-based cache keys may change. So may keys built from `__dict__`, because
values change type under D-12, D-14 and D-29. Expect one cache miss per key after the upgrade, and re-pin tests that
assert key strings or hashes. Nothing else to change.

### D-17: The dataclasses-json metadata shim (3.0 only)

Today a dataclasses-json class of yours that nests a concrete gs-quant class (`entitlements: WorkflowEntitlements`)
encodes and decodes it through gs-quant's dataclasses-json field metadata: camelCase keys, `None`s dropped,
gs-quant's codecs. 3.0 keeps that metadata on every field as a plain dict, without importing dataclasses-json, so
these classes behave as today, `null`s included where 2.x wrote them (the xasset backtest classes). **3.1 removes it:** output silently switches to snake_case with `null`s, and camelCase
input stops decoding.

**Fix (2.x and 3.x):** give the field a codec that uses the class's own methods:

```python
from dataclasses import dataclass, field

from dataclasses_json import config, dataclass_json
from gs_quant.json_convertors import encode_dictable
from gs_quant.workflow import VisualStructuringReport, WorkflowEntitlements


def gs_codec(cls):
    return config(encoder=encode_dictable, decoder=cls.from_dict)


@dataclass_json
@dataclass
class SaveRequest:
    entitlements: WorkflowEntitlements | None = field(default=None, metadata=gs_codec(WorkflowEntitlements))
    reports: tuple[VisualStructuringReport, ...] = field(default=(), metadata=config(
        encoder=lambda xs: [x.to_dict() for x in xs],
        decoder=lambda xs: tuple(VisualStructuringReport.from_dict(x) for x in xs)))
```

A field of your own that is typed `Instrument` or `HedgeTypes` and has only a decoder is encoded through this shim
too. Add `encoder=encode_dictable`, or for a dict of instruments
`encoder=lambda d: d and {k: v.to_dict() for k, v in d.items()}`.

### D-18: Method signatures

`to_dict(encode_json=False)`, `from_dict(d, infer_missing=False)`, `to_json(**json_kwargs)` and
`from_json(s, **kwargs)` keep their signatures. `infer_missing` is accepted and ignored, because every gs-quant field
has a default. Nothing to change.

### D-19: Removed names

| Name | 3.0 | Fix (2.x and 3.0) |
|---|---|---|
| `cls.schema()` | removed | build your own marshmallow schema if you need one |
| `gs_quant.base.handle_camel_case_args` | removed | drop the decorator from your class; pass snake_case kwargs |
| `gs_quant.json_convertors.dc_decode` | removed | write your own, or call the family base's `from_dict` (3.0 only: it dispatches in 3.0) |
| `gs_quant.base.field_metadata`, `name_metadata`, `exclude_none`, `exclude_always` | removed in 3.0 | `config(exclude=lambda v: v is None)` for `field_metadata`, `config(exclude=lambda v: True)` for `name_metadata` |
| `gs_quant.json_convertors.optional_datetime_config`, `optional_date_config` | kept as plain dicts, deprecated; removed in 3.1 | `config(encoder=optional_to_isodatetime, decoder=optional_from_isodatetime)` and `config(encoder=encode_date_or_str, decoder=decode_optional_date)` |
| `gs_quant.base.static_field` | kept, as an alias of `static` | — |
| `to_dict`, `from_dict`, `to_json`, `from_json`, `schema` on `BackTest`, `PredefinedAssetBacktest`, `DataManager`, `TriggerInfo` | removed: plain dataclasses, never serialised | `dataclasses.asdict(...)` if you need a dict |

### D-22: String annotations

Generated modules use `from __future__ import annotations` and write unions as `X | None`. So
`dataclasses.fields(IRSwap)[0].type` is a string such as `'PayReceive | None'`, and `typing.get_origin(float | None)`
is `types.UnionType`, not `typing.Union`.

**Fix (2.x and 3.0):** read types with `typing.get_type_hints` and accept both union kinds:

```python
import types
import typing

hints = typing.get_type_hints(IRSwap)          # resolved types, not strings
is_union = typing.get_origin(hints['fixed_rate']) in (typing.Union, types.UnionType)
```

**marshmallow-dataclass.** `marshmallow_dataclass.class_schema` (checked with 8.7.1) rejects gs-quant 3.0's codec
types, which are `Annotated` types without a marshmallow field: `TypeError: Annotated is not a dataclass and cannot
be turned into one`. That covers `Date`, `DateOrTenor`, `DateTime`, `DateOrDateTime`, `FloatOrStr`, `Time`,
`Frequency`, `Polymorphic[…]` and the xasset backtest classes' fields, so a schema over any class that reaches one
fails. **Fix (3.0):** map each codec type your classes reach in a base schema:

```python
import marshmallow_dataclass
from marshmallow import Schema, fields
from gs_quant.json_convertors import Date


class GsQuantSchema(Schema):
    TYPE_MAPPING = {**Schema.TYPE_MAPPING, Date: fields.Date}


schema = marshmallow_dataclass.class_schema(MyRequest, base_schema=GsQuantSchema)
```

For classes with per-field codecs, such as the xasset backtest classes, build the schema with pydantic instead, in
its default validation mode, rendering the types JSON Schema can't describe (instruments, pandas results) as open
objects:

```python
from pydantic import TypeAdapter
from pydantic.json_schema import GenerateJsonSchema


class OpenApiSchema(GenerateJsonSchema):
    def handle_invalid_for_json_schema(self, schema, error_info):
        return {}


schema = TypeAdapter(BacktestResponse).json_schema(
    by_alias=True, schema_generator=OpenApiSchema, ref_template='#/components/schemas/{model}')
```

### D-24: Overlays

`MarketDataShockBasedScenario` and `MarketDataVolShockScenario` from `gs_quant.risk` round-trip as themselves inside
a `MarketDataScenario`. Today the field decodes to an empty base object. Your own subclasses never displace a
gs-quant class or overlay with the same tag when a family decodes. Nothing to change.

```python
from gs_quant.risk import (MarketDataPattern, MarketDataScenario, MarketDataShock, MarketDataShockBasedScenario,
                           MarketDataShockType)

shock = MarketDataShockBasedScenario({MarketDataPattern('IR', 'USD'): MarketDataShock(MarketDataShockType.Absolute, 1e-4)})
type(MarketDataScenario.from_dict(MarketDataScenario(scenario=shock).to_dict()).scenario)
# 2.x: Scenario, an empty base object; the shocks are lost
# 3.0: gs_quant.risk.MarketDataShockBasedScenario, with the same shocks
```

### D-29: Other changes

| Change | 2.x | 3.0 |
|---|---|---|
| `Market`-typed fields in json mode | `to_json()` raises for a `CloseMarket` | works |
| `clone(fixedRate=0.02)` | raises "both specified" | works |
| `repr()` of a class without `name`, or of a parameterised risk measure without a name or measure type | raises | works |
| `Instrument.from_dict(d)`, and decoders that nest instruments (`Strategy.from_dict`, the xasset backtest classes) | pops `assetClass` and `type` from `d`, so passing the same dict twice fails | leaves `d` untouched |
| `from_dict(x)` where `x` is already an instance | returns it, except `Instrument.from_dict` and `Security.from_dict`, which raise `AttributeError` | returns it |
| `from_dict(x)` where `x` is neither a mapping nor an instance | `AttributeError` | `TypeError`, but `Instrument.from_dict` still returns `None` for empty input such as `''` or `[]`, and it, `InstrumentBase.from_dict` and `Priceable.from_dict` return `None` for `None` |
| camelCase names of attributes that aren't fields, such as `swap.instrumentQuantity`, `swap.resolutionKey` and `swap.dollarPrice` | the snake_case attribute | `AttributeError`: use the snake_case name, which works on 2.x too |
| `from_dict` on a class with its own `__init__` (your subclass of a generated class, `ParameterisedRiskMeasure`, …) | calls `__init__` with the decoded fields | validates the fields without calling `__init__`, so attributes it sets outside fields are missing |
| `as_dict()`/`properties()` on a subclass after its parent was used | can be empty | correct (caches are per class) |
| `to_dict()` of a `date` in an `object` (now `Any`) field, and of the xasset backtest classes' date-keyed maps and date tuples (`BacktestResponse.measures`/`portfolio`/`transactions`, `GenericBacktestRequest.dates`, `Trade.quantity`, …), keys included | ISO string | `date` or `datetime`; `to_dict(encode_json=True)` and `to_json()` still give strings |
| `to_dict()` of an xasset backtest field whose 2.x encoder returned a tuple | tuple | list; lists 2.x decoders built are tuples |
| backtest fields holding several values (`Strategy.initial_portfolio`, `Strategy.triggers`, `Trigger.actions`, `Action.priceables`, `DateTriggerRequirements.dates`, `AggregateTriggerRequirements.triggers`, `EventTriggerRequirements.source`, `AggregateTransactionModel.transaction_models`, `PnlDefinition.attributes`, `ExitTradeAction.priceable_names`, `CustomDuration.durations`, `calendar`, `holiday_calendar`, `early_exits`) | the list you passed | a tuple: compare with tuples or wrap in `list()` |
| `to_dict()` of the backtest date-keyed fields `scaling_level`, `trade_quantity` and `dated_priceables` | ISO-string keys | `date` keys; other backtest date fields and lists still give ISO strings, and `to_json()` gives strings throughout |
| `to_dict()` of a `GsDataSource` without `min_date` or `max_date`, and of an `EventTriggerRequirements`/`EventTrigger` on its default data source | raises `TypeError` | writes `null` for the missing dates |
| `hash()` of a backtest strategy, trigger or action | raises | works when its values are hashable |
| `to_dict(encode_json=True)`/`to_json()` with enums or tuples inside an xasset encoder's output, or a `None` pandas result | raises | works |
| both `type_=` and `type=` (a renamed field's name and wire name) | last one wins | `ValueError` |
| assignment in your stdlib `@dataclass` subclass of `Base`, and to the fields your subclass of a generated class adds | coerced | stored as given (below) |

Today `Base.__setattr__` coerces every assignment in a stdlib `@dataclass` subclass, including the ones its generated
`__init__` makes. 3.0 leaves them alone (checked on 2.x):

```python
@dataclass(unsafe_hash=True)
class CacheKey(Base):
    strike: str | None = None
    as_of_date: dt.date | None = None

k = CacheKey(1.5, '2024-01-02')
# 2.x: k.strike == '1.5', k.as_of_date == date(2024, 1, 2); str(k) shows strike='1.5'
# 3.0: k.strike == 1.5,   k.as_of_date == '2024-01-02';     str(k) shows strike=1.5
```

The same applies to `@dataclass_json @dataclass` subclasses of `Base`: a dict assigned to a field typed with one of
your dataclasses stays a dict.

A stdlib `@dataclass` subclass of a generated class validates the fields it inherits as the parent does; only the
fields it adds are stored as given:

```python
@dataclass
class TaggedSwap(IRSwap):
    trade_tag: str | None = None

s = TaggedSwap('pay', '10y', 'usd', trade_tag=5)
# 2.x: s.pay_or_receive == PayReceive.Pay, s.trade_tag == '5'
# 3.0: s.pay_or_receive == PayReceive.Pay, s.trade_tag == 5
```

The fields it adds are named by the parent's convention (camelCase for generated classes) and written when set, on
their own or in a polymorphic field. Unlike 2.x, an unset one is left out of `to_dict()` rather than written as
`null`, and `as_dict()` doesn't list them; inside a field typed with the concrete parent (`RiskRequest.positions`)
they aren't written at all.
An added field holding a value of another type (`trade_tag=5`) is written as given, with a pydantic serializer
warning, as for any stdlib subclass of `Base`.

**Fix (2.x and 3.0):** convert values before constructing, or in `__post_init__` (in a subclass of a generated class,
only the fields it adds need it). If you use nothing from `Base`, stop subclassing it.

For the `from_dict` rows, **fix (2.x and 3.0):** catch `TypeError` wherever you catch `AttributeError` from
`from_dict`, and give a class whose `__init__` sets state outside its fields its own `from_dict`.

`VisualStructuringReport.report_type` is now a static field, like every other tag. It's no longer the first positional
argument, and passing or assigning it raises `TypeError` or `ValueError`, as for every other static:

```python
VisualStructuringReport('ps1')
# 2.x: report_type == 'ps1', position_set_id is None
# 3.0: position_set_id == 'ps1', report_type == 'VisualStructuringReport'
```

**Fix (2.x and 3.0):** construct it with keyword arguments and leave `report_type` out.

The xasset backtest `type` tags are static too, on `FloatWithData`, `StringWithData`, `VectorWithData`,
`MatrixWithData`, `DefnValuesWithData`, `DictsWithData`, `FixedCostModel`, `ScaledCostModel` and
`AggregateCostModel`: passing one as a keyword argument, or a third positional argument to `FloatWithData`, raises
`TypeError`, assigning one raises `ValueError`, and a wrong tag in a payload is ignored on decode. **Fix (2.x
and 3.0):** leave `type` out. `ExitPositionAction.class_type` is now a static like its siblings', so it's no longer an
argument.
