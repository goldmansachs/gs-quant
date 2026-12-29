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

from __future__ import annotations

from enum import Enum

from gs_quant.common import *
from gs_quant.base import Base, DictLike, EnumBase, HashableMap, StaticUnion, gs_dataclass, name_field, renamed, static
from gs_quant.json_convertors import Date, DateTime, FloatOrStr


class BacktestRiskMeasureType(EnumBase, Enum):    
    
    """The type of measure to perform risk on. e.g. Greeks"""

    Price = 'Price'
    Price_Percent = 'Price Percent'
    Delta = 'Delta'
    Gamma = 'Gamma'
    Vega = 'Vega'
    Forward = 'Forward'
    Implied_Volatility = 'Implied Volatility'
    Fair_Variance = 'Fair Variance'
    Strike_Level = 'Strike Level'
    Spot = 'Spot'
    Price_ATMS = 'Price ATMS'
    Price_ATMF_Volatility = 'Price ATMF Volatility'
    Barrier_Level = 'Barrier Level'
    Strike_Level_Adj_Implied = 'Strike Level Adj Implied'
    Strike_Level_Adj_Realised = 'Strike Level Adj Realised'    


class BacktestTradingQuantityType(EnumBase, Enum):    
    
    """The trading quantity unit of a backtest strategy"""

    notional = 'notional'
    quantity = 'quantity'
    vega = 'vega'
    gamma = 'gamma'
    NAV = 'NAV'
    premium = 'premium'
    vegaNotional = 'vegaNotional'    


class BacktestType(EnumBase, Enum):    
    
    """Backtest type differentiates the backtest type."""

    Basket = 'Basket'
    Volatility = 'Volatility'
    Volatility_Flow = 'Volatility Flow'
    Enhanced_Beta = 'Enhanced Beta'
    ISelect = 'ISelect'    


class EquityMarketModel(EnumBase, Enum):    
    
    """Market model for pricing"""

    SFK = 'SFK'
    SD = 'SD'
    SVR = 'SVR'    


class FlowVolBacktestMeasure(EnumBase, Enum):    
    
    """Metric which can be calculated using Flow Vol. Backtester"""

    ALL_MEASURES = 'ALL MEASURES'
    PNL_spot = 'PNL_spot'
    PNL_vol = 'PNL_vol'
    PNL_carry = 'PNL_carry'
    PNL_delta = 'PNL_delta'
    PNL_gamma = 'PNL_gamma'
    PNL_higher_order_spot = 'PNL_higher_order_spot'
    PNL_higher_order_vol = 'PNL_higher_order_vol'
    PNL_theta = 'PNL_theta'
    PNL_transactions = 'PNL_transactions'
    PNL_unexplained = 'PNL_unexplained'
    PNL_vega = 'PNL_vega'
    PNL = 'PNL'
    delta = 'delta'
    gamma = 'gamma'
    vega = 'vega'
    NAV = 'NAV'    


@gs_dataclass
class BacktestComparison(Base):
    id_: str | None = renamed('id')
    correlation: float | None = None
    name: str | None = name_field()


@gs_dataclass
class BacktestRebalanceParameters(Base):
    frequency_period: str | None = None
    frequency: int | None = None
    day_of_week: str | None = None
    day_of_month: float | None = None
    name: str | None = name_field()


@gs_dataclass
class BacktestSignalSeriesItem(Base):
    date: Date | None = None
    value: bool | None = None
    name: str | None = name_field()


BacktestStrategySignal = HashableMap[str, float]


@gs_dataclass
class BacktestStrategyTransactionCostModelFixed(Base):
    cost: float | None = None
    type_: str | None = static('FixedCostModel', alias='type')
    name: str | None = name_field()


@gs_dataclass
class BacktestStrategyTransactionCostModelScaled(Base):
    scaling_level: float | None = None
    scaling_quantity_type: str | None = None
    type_: str | None = static('ScaledCostModel', alias='type')
    name: str | None = name_field()


@gs_dataclass
class BaseIndexRefData(Base):
    default: str | None = None
    enum: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class BuySellRefData(Base):
    default: str | None = None
    enum: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class DeltaHedgeParameters(Base):
    frequency: str | None = None
    fixing_time: str | None = None
    notional: float | None = None
    delta_type: str | None = static('BlackScholes')
    name: str | None = name_field()


@gs_dataclass
class DeltaHedgingParameters(Base):
    enabled: bool | None = None
    frequency: str | None = None
    fixing_time: str | None = None
    notional_percentage: float | None = None
    name: str | None = name_field()


@gs_dataclass
class EnhancedBetaUnderlier(Base):
    asset_id: str | None = None
    month_add: float | None = None
    valid_months: tuple[str | None, ...] | None = None
    is_included: bool | None = None
    weight_scale: float | None = None
    name: str | None = name_field()


@gs_dataclass
class EnhancedBetaUnderlierRefData(Base):
    asset_id: str | None = None
    valid_months: tuple[str | None, ...] | None = None
    current: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class EntityCorrelation(Base):
    primary_id: str | None = None
    secondary_id: str | None = None
    correlation: float | None = None
    name: str | None = name_field()


@gs_dataclass
class ExpirationRefData(Base):
    default: str | None = None
    enum: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class FixingTimeRefData(Base):
    default: str | None = None
    enum: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class FrequencyRefData(Base):
    default: str | None = None
    enum: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class HistoricalUnderlier(Base):
    asset_id: str | None = None
    weight: float | None = None
    date: str | None = None
    name: str | None = name_field()


@gs_dataclass
class LookBackPeriodRefData(Base):
    default: str | None = None
    enum: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class NotionalPercentageRefData(Base):
    default: float | None = None
    min_: float | None = renamed('min')
    max_: float | None = renamed('max')
    name: str | None = name_field()


@gs_dataclass
class OptionStrikeTypeRefData(Base):
    default: str | None = None
    enum: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class OptionTypeRefData(Base):
    default: str | None = None
    enum: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class ScalingMethodRefData(Base):
    default: str | None = None
    enum: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class StrikeRefData(Base):
    default: float | None = None
    min_: float | None = renamed('min')
    max_: float | None = renamed('max')
    name: str | None = name_field()


@gs_dataclass
class TradeInMethodRefData(Base):
    default: str | None = None
    enum: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class TradeInTimeRefData(Base):
    default: str | None = None
    enum: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class VolatilityWeightedWeightingModifier(Base):
    em_aalpha: float | None = renamed('EMAalpha')
    look_back_period: str | None = None
    use_log_return: bool | None = False
    name: str | None = static('Volatility Weighted')


@gs_dataclass
class VolatilityWeightedWeightingModifierRefData(Base):
    em_aalpha: DictLike | None = renamed('EMAalpha')
    look_back_period: DictLike | None = None
    name: str | None = name_field()


@gs_dataclass
class BacktestStrategyUnderlierHedge(Base):
    risk_details: DeltaHedgeParameters | None = None
    quantity_percentage: float | None = None
    name: str | None = name_field()


@gs_dataclass
class BasketBacktestParameters(Base):
    underliers: tuple[FloatOrStr | None, ...] | None = None
    rebalance_parameters: BacktestRebalanceParameters | None = None
    weighting_modifiers: tuple[VolatilityWeightedWeightingModifier | None, ...] | None = None
    weighting_strategy: str | None = None
    name: str | None = name_field()


@gs_dataclass
class CurrencyRefData(Base):
    default: Currency | None = None
    enum: tuple[Currency | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class DeltaHedgingRefData(Base):
    fixing_time: FixingTimeRefData | None = None
    frequency: FrequencyRefData | None = None
    notional_percentage: NotionalPercentageRefData | None = None
    name: str | None = name_field()


@gs_dataclass
class EnhancedBetaBacktestParameters(Base):
    underliers: tuple[EnhancedBetaUnderlier | None, ...] | None = None
    roll_start: float | None = None
    roll_end: float | None = None
    base_index: str | None = None
    name: str | None = name_field()


@gs_dataclass
class ISelectBacktestParameters(Base):
    max_leverage: float | None = None
    underliers: tuple[HistoricalUnderlier | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class OptionBacktestUnderlier(Base):
    buy_sell: str | None = None
    expiration: str | None = None
    option_type: str | None = None
    option_strike_type: str | None = None
    strike: float | None = None
    underlying_asset_id: str | None = None
    notional_percentage: float | None = None
    delta_hedging: DeltaHedgingParameters | None = None
    trade_in_time: str | None = None
    name: str | None = name_field()


@gs_dataclass
class PerformanceRange(Base):
    horizon: str | None = None
    stats: PerformanceStats | None = None
    name: str | None = name_field()


@gs_dataclass
class UnderlyingAssetIdDataRefData(Base):
    asset_id: str | None = None
    fixing_time: FixingTimeRefData | None = None
    frequency: FrequencyRefData | None = None
    name: str | None = name_field()


@gs_dataclass
class BacktestPerformanceDecomposition(Base):
    name: str | None = None
    performance: tuple[FieldValueMap | None, ...] | None = None
    stats: PerformanceStats | None = None


@gs_dataclass
class BacktestRisk(Base):
    name: str | None = None
    timeseries: tuple[FieldValueMap | None, ...] | None = None


@gs_dataclass
class BacktestRiskPosition(Base):
    instrument: DictLike | None = None
    quantity: float | None = None
    market_model: EquityMarketModel | None = None
    expiry_date_mode: str | None = None
    name: str | None = name_field()


@gs_dataclass
class BacktestStrategyTransactionCostModelAggregate(Base):
    models: tuple[StaticUnion[BacktestStrategyTransactionCostModelFixed | BacktestStrategyTransactionCostModelScaled] | None, ...] | None = None
    aggregation_type: str | None = None
    type_: str | None = static('AggregateCostModel', alias='type')
    name: str | None = name_field()


@gs_dataclass
class BacktestStrategyTransactionCost(Base):
    entry: StaticUnion[BacktestStrategyTransactionCostModelAggregate | BacktestStrategyTransactionCostModelFixed | BacktestStrategyTransactionCostModelScaled] | None = None
    exit_: StaticUnion[BacktestStrategyTransactionCostModelAggregate | BacktestStrategyTransactionCostModelFixed | BacktestStrategyTransactionCostModelScaled] | None = renamed('exit')
    name: str | None = name_field()


@gs_dataclass
class BacktestTradingParameters(Base):
    quantity_type: BacktestTradingQuantityType | None = None
    quantity: BacktestStrategySignal | float | None = None
    trade_in_method: str | None = None
    roll_frequency: str | None = None
    roll_date_mode: str | None = None
    scaling_method: str | None = None
    trade_in_signals: tuple[BacktestSignalSeriesItem | None, ...] | None = None
    trade_out_signals: tuple[BacktestSignalSeriesItem | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class BasketBacktestRefData(Base):
    currency: CurrencyRefData | None = None
    look_back_period: LookBackPeriodRefData | None = None
    weighting_strategy: DictLike | None = None
    weighting_modifiers: DictLike | None = None
    name: str | None = name_field()


@gs_dataclass
class ComparisonBacktestResult(Base):
    stats: PerformanceStats | None = None
    performance: tuple[FieldValueMap | None, ...] | None = None
    id_: str | None = renamed('id')
    name: str | None = name_field()


@gs_dataclass
class EnhancedBetaRefData(Base):
    look_back_period: LookBackPeriodRefData | None = None
    currency: CurrencyRefData | None = None
    base_index: BaseIndexRefData | None = None
    MASJ8W49Y02X9CGS: DictLike | None = renamed('MASJ8W49Y02X9CGS')
    MAAHST8JED9B607H: DictLike | None = renamed('MAAHST8JED9B607H')
    name: str | None = name_field()


@gs_dataclass
class UnderlyingAssetIdRefData(Base):
    default: str | None = None
    enum: tuple[str | None, ...] | None = None
    data: tuple[UnderlyingAssetIdDataRefData | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class VolatilityBacktestParameters(Base):
    underliers: tuple[OptionBacktestUnderlier | None, ...] | None = None
    trade_in_method: str | None = None
    scaling_method: str | None = None
    name: str | None = name_field()


@gs_dataclass
class BacktestResult(Base):
    backtest_id: str | None = None
    performance: tuple[FieldValueMap | None, ...] | None = None
    portfolio: tuple[FieldValueMap | None, ...] | None = None
    stats: PerformanceStats | None = None
    performance_decompositions: tuple[BacktestPerformanceDecomposition | None, ...] | None = None
    risks: tuple[BacktestRisk | None, ...] | None = None
    events: tuple[BacktestRisk | None, ...] | None = None
    history: tuple[PerformanceRange | None, ...] | None = None
    underlier_correlation: tuple[EntityCorrelation | None, ...] | None = None
    comparisons: tuple[BacktestComparison | None, ...] | None = None
    backtest_version: float | None = None
    name: str | None = name_field()


@gs_dataclass
class BacktestRiskRequest(Base):
    positions: tuple[BacktestRiskPosition, ...] | None = None
    measures: tuple[BacktestRiskMeasureType, ...] | None = None
    start_date: Date | None = None
    end_date: Date | None = None
    dates: tuple[Date, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class BacktestStrategyUnderlierTransactionCost(Base):
    trade: BacktestStrategyTransactionCost | None = None
    hedge: BacktestStrategyTransactionCost | None = None
    name: str | None = name_field()


@gs_dataclass
class VolBacktestRefData(Base):
    buy_sell: BuySellRefData | None = None
    currency: CurrencyRefData | None = None
    delta_hedging: DeltaHedgingRefData | None = None
    delta_strike: StrikeRefData | None = None
    notional_percentage: NotionalPercentageRefData | None = None
    expiration: ExpirationRefData | None = None
    look_back_period: LookBackPeriodRefData | None = None
    option_type: OptionTypeRefData | None = None
    option_strike_type: OptionStrikeTypeRefData | None = None
    relative_strike: StrikeRefData | None = None
    strike: StrikeRefData | None = None
    scaling_method: ScalingMethodRefData | None = None
    underlying_asset_id: UnderlyingAssetIdRefData | None = None
    trade_in_method: TradeInMethodRefData | None = None
    trade_in_time: TradeInTimeRefData | None = None
    name: str | None = name_field()


@gs_dataclass
class BacktestRefData(Base):
    id_: str | None = renamed('id')
    volatility: DictLike | None = None
    enhanced_beta: EnhancedBetaRefData | None = renamed('enhanced beta')
    basket: BasketBacktestRefData | None = None
    owner_id: str | None = None
    entitlements: Entitlements | None = None
    entitlement_exclusions: EntitlementExclusions | None = None
    last_updated_by_id: str | None = None
    last_updated_time: DateTime | None = None
    name: str | None = name_field()


@gs_dataclass
class BacktestStrategyUnderlier(Base):
    instrument: DictLike | None = None
    market_model: EquityMarketModel | None = None
    notional_percentage: float | None = None
    expiry_date_mode: str | None = None
    name: str | None = None
    hedge: BacktestStrategyUnderlierHedge | None = None
    transaction_cost: BacktestStrategyUnderlierTransactionCost | None = None


@gs_dataclass
class VolatilityFlowBacktestParameters(Base):
    trading_parameters: BacktestTradingParameters | None = None
    index_initial_value: float | None = None
    underliers: tuple[BacktestStrategyUnderlier | None, ...] | None = None
    measures: tuple[FlowVolBacktestMeasure | None, ...] | None = ('ALL MEASURES',)
    name: str | None = name_field()


@gs_dataclass
class Backtest(Base):
    name: str | None = None
    type_: BacktestType | None = renamed('type')
    asset_class: AssetClass | None = None
    cost_netting: bool | None = False
    created_by_id: str | None = None
    created_time: DateTime | None = None
    currency: Currency | None = None
    entitlements: Entitlements | None = None
    entitlement_exclusions: EntitlementExclusions | None = None
    id_: str | None = renamed('id')
    last_updated_by_id: str | None = None
    last_updated_time: DateTime | None = None
    mq_symbol: str | None = None
    owner_id: str | None = None
    report_ids: tuple[str | None, ...] | None = None
    parameters: BasketBacktestParameters | EnhancedBetaBacktestParameters | ISelectBacktestParameters | VolatilityBacktestParameters | VolatilityFlowBacktestParameters | None = None
    start_date: Date | None = None
    end_date: Date | None = None
    version: float | None = None
    cash_accrual: bool | None = True
