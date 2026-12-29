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
from abc import abstractmethod
from collections.abc import Mapping
from enum import Enum
from typing import Annotated, Any, ClassVar, Optional

from pydantic import PlainSerializer

from gs_quant.api.gs.backtests_xasset.json_encoders.request_encoders import _decode_mapping_legs
from gs_quant.api.gs.backtests_xasset.json_encoders.response_datatypes.generic_datatype_encoders import (
    decode_daily_portfolio,
)
from gs_quant.base import (
    Base,
    EnumBase,
    Polymorphic,
    _dump_runtime_type,
    _KeepsNones,
    _unvalidated,
    gs_dataclass,
    static,
)
from gs_quant.common import Currency, CurrencyName, PricingLocation
from gs_quant.instrument import Instrument
from gs_quant.interfaces.algebra import AlgebraicType
from gs_quant.json_convertors import (
    DateOrDateTime,
    Frequency,
    _validator,
    decode_date_tuple,
    decode_dict_date_key_or_float,
    encode_date_tuple,
)
from gs_quant.target.backtests import BacktestTradingQuantityType, EquityMarketModel


class RiskProviderEnum(EnumBase, Enum):
    Default = "Default"
    DataSetProvider = "DataSetProvider"
    EqVolRiskProvider = "EqVolRiskProvider"


class TransactionCostModel(Enum):
    Fixed = 'Fixed'


class TransactionDirection(Enum):
    Entry = 'Entry'
    Exit = 'Exit'


class RollDateMode(Enum):
    OTC = 'OTC'
    Listed = 'Listed'

    @classmethod
    def _missing_(cls, value):
        if value is None:
            return None
        for member in cls:
            if member.value.lower() == value.lower():
                return member
        return None


class ExpiryDateMode(EnumBase, Enum):
    OTC = 'OTC'
    Listed = 'Listed'


class TransactionCostScalingType(Enum):
    Quantity = 'Quantity'
    Notional = 'Notional'
    Delta = 'Delta'
    Vega = 'Vega'


class CostAggregationType(Enum):
    Sum = 'Sum'
    Max = 'Max'
    Min = 'Min'


class HedgeRiskMeasure(Enum):
    Delta = 'Delta'


def _all_str_keys(value: Any) -> bool:
    return isinstance(value, Mapping) and all(isinstance(k, str) for k in value)


def _string_keyed(decode):
    def validate(value):
        return decode(value) if _all_str_keys(value) else value

    return _validator(validate)


def _currency(value: Any) -> Any:
    if not isinstance(value, str):
        return value
    for enum in (Currency, CurrencyName):
        if value in enum._value2member_map_:
            return enum(value)
    return value


def _quantity(value: Any) -> Any:
    if isinstance(value, Mapping) and not _all_str_keys(value):
        return value
    return decode_dict_date_key_or_float(value)


_Instruments = Annotated[
    tuple[Polymorphic[Instrument], ...], PlainSerializer(_dump_runtime_type, when_used='unless-none')
]
_ResponseInstruments = Annotated[
    tuple[Polymorphic[Instrument] | None, ...], PlainSerializer(_dump_runtime_type, when_used='unless-none')
]
_DailyInstruments = Annotated[
    dict[dt.date, tuple[Polymorphic[Instrument] | None, ...]],
    _string_keyed(decode_daily_portfolio),
    PlainSerializer(_dump_runtime_type, when_used='unless-none'),
]


@gs_dataclass(repr=True)
class Transaction(_KeepsNones):
    portfolio: _ResponseInstruments | None
    portfolio_price: float | None = None
    cost: float | None = None
    currency: Annotated[Currency | CurrencyName | str, _validator(_currency)] | None = None
    direction: TransactionDirection | None = None
    quantity: float | None = None


@gs_dataclass(repr=True)
class TradeEvent(_KeepsNones):
    direction: TransactionDirection | None
    price: float | None
    trade_id: str | None = None


def decode_trade_event_tuple_dict(results: dict) -> dict[dt.date, tuple[TradeEvent, ...]]:
    return {dt.date.fromisoformat(k): tuple(TradeEvent.from_dict(e) for e in v) for k, v in results.items()}


_DailyTradeEvents = Annotated[
    dict[dt.date, tuple[TradeEvent, ...]],
    _string_keyed(decode_trade_event_tuple_dict),
    PlainSerializer(_dump_runtime_type, when_used='unless-none'),
]


@gs_dataclass(repr=True)
class AdditionalResults(_KeepsNones):
    hedges: _DailyInstruments | None = None
    hedge_pnl: Annotated[dict[dt.date, float], PlainSerializer(_dump_runtime_type, when_used='unless-none')] | None = (
        None
    )
    no_of_calculations: int | None = None
    trade_events: _DailyTradeEvents | None = None
    hedge_events: _DailyTradeEvents | None = None

    @classmethod
    def from_dict_custom(cls, data: Any, decode_instruments: bool = True):
        if decode_instruments:
            return cls.from_dict(data)
        data = cls._normalise_kwargs(data, strict=False)
        return _unvalidated(
            cls,
            hedges=decode_daily_portfolio(data['hedges'], decode_instruments),
            hedge_pnl=data['hedge_pnl'],
            no_of_calculations=data['no_of_calculations'],
            trade_events=decode_trade_event_tuple_dict(data['trade_events']),
            hedge_events=decode_trade_event_tuple_dict(data['hedge_events']),
        )


@gs_dataclass
class DateConfig(_KeepsNones):
    start_date: DateOrDateTime | None = None
    end_date: DateOrDateTime | None = None
    frequency: Frequency | None = '1b'
    holiday_calendar: str | None = None


_DateTuple = Annotated[tuple[dt.date, ...], _validator(decode_date_tuple), PlainSerializer(encode_date_tuple)]


@gs_dataclass
class Trade(_KeepsNones):
    legs: Annotated[_Instruments, _validator(_decode_mapping_legs)] | None = None
    buy_frequency: str | None = None
    buy_dates: _DateTuple | None = None
    holding_period: str | None = None
    exit_dates: _DateTuple | None = None
    quantity: Annotated[float | dict[dt.date, float], _validator(_quantity)] | None = None
    quantity_type: BacktestTradingQuantityType | None = BacktestTradingQuantityType.quantity


@gs_dataclass
class Model(_KeepsNones, AlgebraicType):
    _discriminator = {'type': 'type'}
    _tag_aliases = {
        'fixed_cost_model': 'FixedCostModel',
        'scaled_cost_model': 'ScaledCostModel',
        'aggregate_cost_model': 'AggregateCostModel',
    }

    @property
    @abstractmethod
    def scaling_property(self): ...

    def set_scaling_property(self, value: float):
        setattr(self, self.scaling_property, value)

    def __add__(self, other):
        if not isinstance(other, Model):
            raise TypeError('Can only add to another cost model')
        if isinstance(other, AggregateCostModel):
            return other + self
        scaling_prop_name = self.scaling_property
        can_add_scaling = type(self) is type(other) and other == dataclasses.replace(
            self, **{scaling_prop_name: getattr(other, scaling_prop_name)}
        )
        if can_add_scaling:
            result = dataclasses.replace(self)
            result.set_scaling_property(getattr(self, scaling_prop_name) + getattr(other, scaling_prop_name))
            return result
        return AggregateCostModel((self, other), CostAggregationType.Sum)

    def __sub__(self, other):
        raise NotImplementedError('Multiplication not implemented for cost models')

    def __mul__(self, other):
        raise NotImplementedError('Multiplication not implemented for cost models')

    def __div__(self, other):
        raise NotImplementedError('Division not implemented for cost models')


@gs_dataclass
class FixedCostModel(Model):
    cost: float | None = 0.0
    type: str | None = static('FixedCostModel')

    @property
    def scaling_property(self):
        return 'cost'

    def __eq__(self, other):
        if not isinstance(other, FixedCostModel):
            return False
        return (self.cost,) == (other.cost,)


@gs_dataclass
class ScaledCostModel(Model):
    scaling_level: float | None = 0.0
    scaling_quantity_type: TransactionCostScalingType | None = TransactionCostScalingType.Quantity
    type: str | None = static('ScaledCostModel')

    @property
    def scaling_property(self):
        return 'scaling_level'

    def __eq__(self, other):
        if not isinstance(other, ScaledCostModel):
            return False
        return (self.scaling_level, self.scaling_quantity_type) == (other.scaling_level, other.scaling_quantity_type)


_type_to_basic_model_map = {
    'fixed_cost_model': FixedCostModel,
    'scaled_cost_model': ScaledCostModel,
    'FixedCostModel': FixedCostModel,
    'ScaledCostModel': ScaledCostModel,
}


def basic_tc_tuple_decoder(data: Optional[tuple[dict, ...]]) -> Optional[tuple[Model, ...]]:
    if data is None:
        return None
    return tuple(Model.from_dict(m) for m in data)


@gs_dataclass
class AggregateCostModel(Model):
    models: tuple[Polymorphic[Model], ...] | None
    aggregation_type: CostAggregationType | None
    type: str | None = static('AggregateCostModel')

    @property
    def scaling_property(self):
        return None

    def set_scaling_property(self, value: float):
        pass

    def __add__(self, other):
        if isinstance(other, AggregateCostModel) and self.aggregation_type is other.aggregation_type:
            return AggregateCostModel(self.models + other.models, self.aggregation_type)
        raise TypeError('Can only add with AggregateCostModels with the same aggregation type')

    def __eq__(self, other):
        if not isinstance(other, AggregateCostModel):
            return False
        return (self.models, self.aggregation_type) == (other.models, other.aggregation_type)


def tcm_decoder(data: Optional[dict]) -> Optional[Model]:
    return Model.from_dict(data) if data is not None else None


@gs_dataclass
class TradingCosts(_KeepsNones):
    entry: Polymorphic[Model] | None = FixedCostModel(0)
    exit: Polymorphic[Model] | None = None


@gs_dataclass
class TransactionCostConfig(_KeepsNones):
    trade_cost_model: TradingCosts | None
    hedge_cost_model: TradingCosts | None = None


@gs_dataclass
class RiskRequestParameters(Base):
    expiry_date_mode: ExpiryDateMode | None = None
    market_model: EquityMarketModel | None = None
    risk_provider: RiskProviderEnum | None = None


@gs_dataclass
class Configuration(_KeepsNones):
    _drops_none: ClassVar[frozenset[str]] = frozenset(
        {'market_data_location', 'market_model', 'roll_date_mode', 'expiry_date_mode', 'result_currency'}
    )

    market_data_location: PricingLocation | None = None
    market_model: EquityMarketModel | None = None
    cash_accrual: bool | None = False
    roll_date_mode: RollDateMode | None = None
    expiry_date_mode: ExpiryDateMode | None = None
    combine_roll_signal_entries: bool | None = False
    # Generic-engine only: override the currency the price measure is returned in.
    # When omitted, the backtesting service auto-detects from the strategy's instruments
    # (matching the basic-engine behaviour of using the priceable's premium_currency).
    result_currency: Currency | None = None


@gs_dataclass
class StrategyHedge(_KeepsNones):
    risk: HedgeRiskMeasure | None = HedgeRiskMeasure.Delta
    frequency: str | None = '1b'
    risk_percentage: float | None = 100.0
