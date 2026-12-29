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
from typing import Any

from gs_quant.common import *
from gs_quant.base import Base, DictLike, EnumBase, gs_dataclass, name_field, renamed
from gs_quant.json_convertors import Date, DateTime


class FactorRiskTableMode(EnumBase, Enum):    
    
    """View the data in the tables endpoint in the specified mode."""

    Exposure = 'Exposure'
    ZScore = 'ZScore'
    Pnl = 'Pnl'
    Mctr = 'Mctr'    


class FactorScenarioType(EnumBase, Enum):    
    
    """Marquee factor scenario type"""

    Factor_Shock = 'Factor Shock'
    Factor_Historical_Simulation = 'Factor Historical Simulation'    


class OptimizationStatus(EnumBase, Enum):    
    
    """Optimization status."""

    Running = 'Running'
    Completed = 'Completed'    


class OptimizationType(EnumBase, Enum):    
    
    """Pretrade optimization algorithm type."""

    APEX = 'APEX'    


class OptimizationUrgency(EnumBase, Enum):    
    
    """Parameter which controls the urgency of executing the basket from very low to
       very high. Very High urgency tilts the schedule towards the benchmark,
       whereas Very Low would minimise cost, carrying a relatively higher risk
       to the benchmark."""

    VERY_LOW = 'VERY_LOW'
    LOW = 'LOW'
    MEDIUM = 'MEDIUM'
    HIGH = 'HIGH'
    VERY_HIGH = 'VERY_HIGH'    


class RiskViewsUnit(EnumBase, Enum):    
    
    """View data return type."""

    Notional = 'Notional'
    Percent = 'Percent'    


class ShockUnit(EnumBase, Enum):    
    
    """The unit of the shocks passed in."""

    percent = 'percent'
    standardDeviation = 'standardDeviation'    


class TargetBenchmark(EnumBase, Enum):    
    
    """An Arrival benchmark tries to minimise slippage from arrival by balancing risk
       vs impact subject to the specified urgency. A Close benchmark results in
       a back-loaded schedule, minimizing slippage to the close."""

    IS = 'IS'
    CLOSE = 'CLOSE'    


@gs_dataclass
class AdvCurveTick(Base):
    date: Date | None = None
    value: float | None = None
    name: str | None = name_field()


@gs_dataclass
class ExecutionCostForHorizon(Base):
    minutes_expired: int | None = None
    execution_cost: float | None = None
    execution_cost_long: float | None = None
    execution_cost_short: float | None = None
    name: str | None = name_field()


@gs_dataclass
class FactorHistoricalSimulationScenarioParameters(Base):
    start_date: Date | None = None
    end_date: Date | None = None
    name: str | None = name_field()


@gs_dataclass
class FactorShock(Base):
    factor: str | None = None
    shock: float | None = None
    factor_category: str | None = None
    name: str | None = name_field()


@gs_dataclass
class LiquidityBucket(Base):
    name: str | None = None
    description: str | None = None
    net_exposure: float | None = None
    gross_exposure: float | None = None
    net_weight: float | None = None
    gross_weight: float | None = None
    transaction_cost: float | None = None
    marginal_cost: float | None = None
    adv22_day_pct: float | None = None
    number_of_positions: float | None = None
    beta_adjusted_exposure: float | None = None
    long_weight: float | None = None
    long_exposure: float | None = None
    long_transaction_cost: float | None = None
    long_marginal_cost: float | None = None
    long_adv22_day_pct: float | None = None
    long_number_of_positions: float | None = None
    long_beta_adjusted_exposure: float | None = None
    short_weight: float | None = None
    short_exposure: float | None = None
    short_transaction_cost: float | None = None
    short_marginal_cost: float | None = None
    short_adv22_day_pct: float | None = None
    short_number_of_positions: float | None = None
    short_beta_adjusted_exposure: float | None = None


@gs_dataclass
class LiquidityFactor(Base):
    name: str | None = None
    value: float | None = None


@gs_dataclass
class LiquiditySummarySection(Base):
    adv10_day_pct: float | None = None
    adv22_day_pct: float | None = None
    adv5_day_pct: float | None = None
    annualized_risk: float | None = None
    annualized_tracking_error: float | None = None
    beta: float | None = None
    beta_adjusted_exposure: float | None = None
    beta_adjusted_net_exposure: float | None = None
    bid_ask_spread: float | None = None
    correlation: float | None = None
    daily_risk: float | None = None
    daily_tracking_error: float | None = None
    est1_day_complete_pct: float | None = None
    five_day_price_change_bps: float | None = None
    gross_exposure: float | None = None
    marginal_cost: float | None = None
    market_cap: float | None = None
    minutes_to_trade100_pct: float | None = None
    net_exposure: float | None = None
    number_of_positions: float | None = None
    percent_in_benchmark: Any | None = None
    transaction_cost: float | None = None
    weight_of_top_five_positions: float | None = None
    name: str | None = name_field()


@gs_dataclass
class OptimizationAssetAnalyticsDaily(Base):
    asset_id: str | None = None
    trade_day_number: int | None = None
    total_cost: float | None = None
    total_variance_contribution: float | None = None
    total_portfolio_risk_on_day: float | None = None
    total_risk: float | None = None
    cratos: float | None = None
    adv: float | None = None
    cluster_id: int | None = None
    cluster_label: str | None = None
    name: str | None = name_field()


@gs_dataclass
class OptimizationAssetAnalyticsDayOne(Base):
    asset_id: str | None = None
    auction_trade_percentage: float | None = None
    auction_pov_percentage: float | None = None
    name: str | None = name_field()


@gs_dataclass
class OptimizationAssetAnalyticsIntraday(Base):
    period_number: int | None = None
    trade_day_number: int | None = None
    period_start_time: DateTime | None = None
    period_end_time: DateTime | None = None
    is_trading: bool | None = None
    buy: float | None = None
    sell: float | None = None
    gross: float | None = None
    net: float | None = None
    trade_absolute: float | None = None
    asset_id: str | None = None
    volume: float | None = None
    volatility: float | None = None
    fx: float | None = None
    price_local: float | None = None
    currency: str | None = None
    total_cost_spread: float | None = None
    total_cost_volatility: float | None = None
    total_cost_permanent: float | None = None
    beta_historical: float | None = None
    mcr: float | None = None
    total_cost: float | None = None
    adv_percentage: float | None = None
    country: str | None = None
    industry: str | None = None
    sector: str | None = None
    spread: float | None = None
    region: str | None = None
    region_minor: str | None = None
    quantity: int | None = None
    name: str | None = name_field()


@gs_dataclass
class OptimizationCloseAuctionAnalytics(Base):
    exchange_city: str | None = None
    trade_absolute: float | None = None
    trade_net: float | None = None
    gross: float | None = None
    net: float | None = None
    auction_pov_percentage: float | None = None
    close_auction_start_time: DateTime | None = None
    number_of_assets: int | None = None
    close_auction_trade_percentage: float | None = None
    name: str | None = name_field()


@gs_dataclass
class OptimizationClusterAnalytics(Base):
    cluster_id: int | None = None
    cluster_label: str | None = None
    gross: float | None = None
    total_cost_bps: float | None = None
    total_risk_bps: float | None = None
    name: str | None = name_field()


@gs_dataclass
class OptimizationClusterAnalyticsIntradayItem(Base):
    cluster_id: int | None = None
    cluster_label: str | None = None
    adv_percentage: float | None = None
    gross_percentage: float | None = None
    name: str | None = name_field()


@gs_dataclass
class OptimizationEodCashPositionsItem(Base):
    trade_day_num: str | None = None
    net: float | None = None
    name: str | None = name_field()


@gs_dataclass
class OptimizationExcludedAsset(Base):
    asset_id: str | None = None
    security_type: str | None = None
    quantity: int | None = None
    reason: str | None = None
    name: str | None = name_field()


@gs_dataclass
class OptimizationFactorAnalyticsItem(Base):
    period_number: int | None = None
    trade_day_number: int | None = None
    period_start_time: DateTime | None = None
    period_end_time: DateTime | None = None
    factors: tuple[DictLike | None, ...] | None = None
    time: DateTime | None = None
    name: str | None = name_field()


@gs_dataclass
class OptimizationPortfolioAnalyticsDaily(Base):
    trade_day_number: int | None = None
    estimated_cost_bps: float | None = None
    completion_rate_percent: float | None = None
    mean_expected_cost_versus_benchmark: float | None = None
    name: str | None = name_field()


@gs_dataclass
class OptimizationPortfolioAnalyticsIntraday(Base):
    period_number: int | None = None
    trade_day_number: int | None = None
    period_start_time: DateTime | None = None
    period_end_time: DateTime | None = None
    time: DateTime | None = None
    sell: float | None = None
    buy: float | None = None
    gross: float | None = None
    net: float | None = None
    trade_absolute: float | None = None
    total_cost_spread: float | None = None
    total_cost_volatility: float | None = None
    total_cost_permanent: float | None = None
    total_cost: float | None = None
    adv_average_percentage: float | None = None
    total_risk: float | None = None
    factor_risk: float | None = None
    specific_risk: float | None = None
    diagonal_risk: float | None = None
    total_risk_objective: float | None = None
    factor_risk_objective: float | None = None
    specific_risk_objective: float | None = None
    diagonal_risk_objective: float | None = None
    total_risk_bps: float | None = None
    trade_percentage_cumulative_sum: float | None = None
    net_period_percentage: float | None = None
    total_cost_budget_percentage: float | None = None
    total_risk_percentage: float | None = None
    name: str | None = name_field()


@gs_dataclass
class OptimizationPortfolioSummarySection(Base):
    position: float | None = None
    number_of_assets: int | None = None
    diagonal_risk: float | None = None
    total_risk: float | None = None
    factor_risk: float | None = None
    specific_risk: float | None = None
    historical_beta: float | None = None
    spread: float | None = None
    total_risk_bps: float | None = None
    adv_average_percentage: float | None = None
    adv_max_percentage: float | None = None
    name: str | None = name_field()


@gs_dataclass
class OptimizationTradedPosition(Base):
    asset_id: str | None = None
    quantity: int | None = None
    position: int | None = None
    name: str | None = name_field()


@gs_dataclass
class PRateForHorizon(Base):
    minutes_expired: int | None = None
    participation_rate: float | None = None
    participation_rate_long: float | None = None
    participation_rate_short: float | None = None
    name: str | None = name_field()


@gs_dataclass
class RiskAtHorizon(Base):
    minutes_expired: int | None = None
    risk: int | None = None
    risk_long: float | None = None
    risk_short: float | None = None
    name: str | None = name_field()


@gs_dataclass
class ScenarioGetManyRequestPathSchema(Base):
    id_: tuple[str, ...] | None = renamed('id')
    limit: tuple[str, ...] | None = None
    offset: tuple[str, ...] | None = None
    propagate_shocks: tuple[bool, ...] | None = None
    short_name: tuple[str, ...] | None = None
    tags: tuple[str, ...] | None = None
    factor_scenario_type: tuple[str, ...] | None = None
    historical_simulation_end_date: tuple[Date, ...] | None = None
    last_updated_by_id: tuple[str, ...] | None = None
    created_by_id: tuple[str, ...] | None = None
    shocked_factor: tuple[str, ...] | None = None
    owner_id: tuple[str, ...] | None = None
    name: tuple[str, ...] | None = None
    description: tuple[str, ...] | None = None
    historical_simulation_start_date: tuple[Date, ...] | None = None
    shocked_factor_category: tuple[str, ...] | None = None
    scenario_group_id: tuple[str, ...] | None = None


@gs_dataclass
class TradeCompleteAtHorizon(Base):
    minutes_expired: int | None = None
    positions_complete: int | None = None
    positions_complete_pct: float | None = None
    notional_complete_pct: float | None = None
    name: str | None = name_field()


@gs_dataclass
class FactorShockScenarioParameters(Base):
    risk_model: str | None = None
    factor_shocks: tuple[FactorShock | None, ...] | None = None
    propagate_shocks: bool | None = None
    shock_unit: ShockUnit | None = ShockUnit.percent
    name: str | None = name_field()


@gs_dataclass
class LiquidityConstituent(Base):
    asset_id: str | None = None
    name: str | None = None
    exchange: str | None = None
    quantity: float | None = None
    gross_weight: float | None = None
    net_weight: float | None = None
    currency: Currency | None = None
    gross_exposure: float | None = None
    net_exposure: float | None = None
    transaction_cost: float | None = None
    marginal_cost: float | None = None
    country: str | None = None
    region: Region | None = None
    type_: AssetType | None = renamed('type')
    market_cap_bucket: Any | None = None
    est1_day_complete_pct: float | None = None
    in_benchmark: bool | None = None
    in_risk_model: bool | None = None
    in_cost_predict_model: bool | None = None
    beta: float | None = None
    daily_risk: float | None = None
    annualized_risk: float | None = None
    one_day_price_change_pct: float | None = None
    beta_adjusted_exposure: float | None = None
    adv_bucket: Any | None = None
    settlement_date: Date | None = None
    transition_plan_transparency_percentile: float | None = None
    transition_performance_percentile: float | None = None


@gs_dataclass
class LiquidityFactorCategory(Base):
    name: str | None = None
    sub_factors: tuple[LiquidityFactor | None, ...] | None = None


@gs_dataclass
class LiquiditySummary(Base):
    total: LiquiditySummarySection | None = None
    long: LiquiditySummarySection | None = None
    short: LiquiditySummarySection | None = None
    long_vs_short: LiquiditySummarySection | None = None
    name: str | None = name_field()


@gs_dataclass
class OptimizationClusterAnalyticsIntraday(Base):
    time: DateTime | None = None
    period_number: int | None = None
    trade_day_number: int | None = None
    clusters: tuple[OptimizationClusterAnalyticsIntradayItem | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class OptimizationEodCashPositions(Base):
    currency: str | None = None
    positions: tuple[OptimizationEodCashPositionsItem | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class OptimizationPortfolioCharacteristics(Base):
    sell: OptimizationPortfolioSummarySection | None = None
    buy: OptimizationPortfolioSummarySection | None = None
    net: OptimizationPortfolioSummarySection | None = None
    gross: OptimizationPortfolioSummarySection | None = None
    name: str | None = name_field()


@gs_dataclass
class ShockScopeFilter(Base):
    region: Region | None = None
    asset_id: str | None = None
    gics_sector: str | None = None
    country_code: CountryCode | None = None
    gics_industry_group: str | None = None
    gics_industry: str | None = None
    gics_sub_industry: str | None = None
    is_investment_grade: bool | None = None
    tenor: str | None = None
    name: str | None = name_field()


@gs_dataclass
class LiquidityTableRow(Base):
    asset_id: str | None = None
    name: str | None = None
    adv22_day_pct: float | None = None
    shares: float | None = None
    net_weight: float | None = None
    gross_weight: float | None = None
    gross_exposure: float | None = None
    net_exposure: float | None = None
    transaction_cost: float | None = None
    marginal_cost: float | None = None
    one_day_price_change_pct: float | None = None
    normalized_performance: tuple[tuple[Date | float | None, ...] | None, ...] | None = None


@gs_dataclass
class LiquidityTimeSeriesItem(Base):
    name: str | None = None
    normalized_performance: tuple[tuple[Date | float | None, ...] | None, ...] | None = None
    annualized_return: tuple[tuple[Date | float | None, ...] | None, ...] | None = None
    annualized_correlation: tuple[tuple[Date | float | None, ...] | None, ...] | None = None
    annualized_volatility: tuple[tuple[Date | float | None, ...] | None, ...] | None = None
    annualized_sharp_ratio: tuple[tuple[Date | float | None, ...] | None, ...] | None = None
    annualized_tracking_error: tuple[tuple[Date | float | None, ...] | None, ...] | None = None
    max_drawdown: tuple[tuple[Date | float | None, ...] | None, ...] | None = None
    net_exposure: tuple[tuple[Date | float | None, ...] | None, ...] | None = None
    cumulative_pnl: tuple[tuple[Date | float | None, ...] | None, ...] | None = None


@gs_dataclass
class OptimizationFactorAnalyticsIntraday(Base):
    country: tuple[OptimizationFactorAnalyticsItem | None, ...] | None = None
    sector: tuple[OptimizationFactorAnalyticsItem | None, ...] | None = None
    domestic_china: tuple[OptimizationFactorAnalyticsItem | None, ...] | None = None
    market: tuple[OptimizationFactorAnalyticsItem | None, ...] | None = None
    currency: tuple[OptimizationFactorAnalyticsItem | None, ...] | None = None
    industry: tuple[OptimizationFactorAnalyticsItem | None, ...] | None = None
    risk: tuple[OptimizationFactorAnalyticsItem | None, ...] | None = None
    cluster_classification: tuple[OptimizationFactorAnalyticsItem | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class OptimizationTradeSchedule(Base):
    period_start_time: DateTime | None = None
    period_end_time: DateTime | None = None
    traded_positions: tuple[OptimizationTradedPosition | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class ShockScope(Base):
    asset_class: AssetClass | None = None
    type_: str | None = renamed('type')
    filter_: ShockScopeFilter | None = renamed('filter')
    name: str | None = name_field()


@gs_dataclass
class LiquidityResponse(Base):
    as_of_date: Date | None = None
    risk_model: str | None = None
    notional: float | None = None
    currency: Currency | None = None
    report: str | None = None
    summary: LiquiditySummary | None = None
    constituent_transaction_costs: tuple[LiquidityConstituent | None, ...] | None = None
    constituents: tuple[LiquidityConstituent | None, ...] | None = None
    largest_holdings_by_weight: tuple[LiquidityTableRow | None, ...] | None = None
    least_liquid_holdings: tuple[LiquidityTableRow | None, ...] | None = None
    adv_buckets: tuple[LiquidityBucket | None, ...] | None = None
    region_buckets: tuple[LiquidityBucket | None, ...] | None = None
    country_buckets: tuple[LiquidityBucket | None, ...] | None = None
    sector_buckets: tuple[LiquidityBucket | None, ...] | None = None
    industry_buckets: tuple[LiquidityBucket | None, ...] | None = None
    market_cap_buckets: tuple[LiquidityBucket | None, ...] | None = None
    currency_buckets: tuple[LiquidityBucket | None, ...] | None = None
    execution_costs_with_different_time_horizons: tuple[ExecutionCostForHorizon | None, ...] | None = None
    time_to_trade_with_different_participation_rates: tuple[PRateForHorizon | None, ...] | None = None
    risk_over_time: tuple[RiskAtHorizon | None, ...] | None = None
    trade_complete_percent_over_time: tuple[TradeCompleteAtHorizon | None, ...] | None = None
    adv_percent_over_time: tuple[AdvCurveTick | None, ...] | None = None
    risk_buckets: tuple[LiquidityFactor | None, ...] | None = None
    factor_risk_buckets: tuple[LiquidityFactorCategory | None, ...] | None = None
    exposure_buckets: tuple[LiquidityFactor | None, ...] | None = None
    factor_exposure_buckets: tuple[LiquidityFactorCategory | None, ...] | None = None
    timeseries_data: tuple[LiquidityTimeSeriesItem | None, ...] | None = None
    assets_not_in_risk_model: tuple[str | None, ...] | None = None
    assets_not_in_cost_predict_model: tuple[str | None, ...] | None = None
    assets_without_compositions: tuple[str | None, ...] | None = None
    error_message: str | None = None
    name: str | None = None


@gs_dataclass
class OptimizationAnalytics(Base):
    portfolio_characteristics: OptimizationPortfolioCharacteristics | None = None
    asset_analytics_daily: tuple[OptimizationAssetAnalyticsDaily | None, ...] | None = None
    portfolio_analytics_daily: tuple[OptimizationPortfolioAnalyticsDaily | None, ...] | None = None
    assets_excluded: tuple[OptimizationExcludedAsset | None, ...] | None = None
    constraints_consultations: tuple[DictLike | None, ...] | None = None
    factor_analytics_intraday: OptimizationFactorAnalyticsIntraday | None = None
    asset_analytics_intraday: tuple[OptimizationAssetAnalyticsIntraday | None, ...] | None = None
    portfolio_analytics_intraday: tuple[OptimizationPortfolioAnalyticsIntraday | None, ...] | None = None
    cluster_analytics_intraday: tuple[OptimizationClusterAnalyticsIntraday | None, ...] | None = None
    cluster_analytics: tuple[OptimizationClusterAnalytics | None, ...] | None = None
    eod_cash_positions: tuple[OptimizationEodCashPositions | None, ...] | None = None
    asset_analytics_day_one: tuple[OptimizationAssetAnalyticsDayOne | None, ...] | None = None
    close_auction_analytics: tuple[OptimizationCloseAuctionAnalytics | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class Shock(Base):
    scope: ShockScope | None = None
    value: float | None = None
    type_: str | None = renamed('type')
    name: str | None = name_field()


@gs_dataclass
class OptimizationResult(Base):
    created_by_id: str | None = None
    created_time: DateTime | None = None
    entitlements: Entitlements | None = None
    entitlement_exclusions: EntitlementExclusions | None = None
    id_: str | None = renamed('id')
    last_updated_by_id: str | None = None
    last_updated_time: DateTime | None = None
    owner_id: str | None = None
    analytics: OptimizationAnalytics | None = None
    status: OptimizationStatus | None = None
    trade_schedule: tuple[OptimizationTradeSchedule | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class Scenario(Base):
    name: str | None = None
    shocks: tuple[Shock | None, ...] | None = None
    created_by_id: str | None = None
    created_time: DateTime | None = None
    description: str | None = None
    entitlements: Entitlements | None = None
    entitlement_exclusions: EntitlementExclusions | None = None
    id_: str | None = renamed('id')
    identifiers: tuple[Identifier | None, ...] | None = None
    last_updated_by_id: str | None = None
    last_updated_time: DateTime | None = None
    scenario_group_id: str | None = None
    short_name: str | None = None
    owner_id: str | None = None
    tags: tuple[str | None, ...] | None = None
    type_: FactorScenarioType | None = renamed('type')
    parameters: DictLike | None = None


@gs_dataclass
class OptimizationRequest(Base):
    positions: tuple[Position | None, ...] | None = None
    execution_start_time: DateTime | None = None
    execution_end_time: DateTime | None = None
    parameters: DictLike | None = None
    type_: OptimizationType | None = renamed('type')
    created_by_id: str | None = None
    created_time: DateTime | None = None
    entitlements: Entitlements | None = None
    entitlement_exclusions: EntitlementExclusions | None = None
    id_: str | None = renamed('id')
    last_updated_by_id: str | None = None
    last_updated_time: DateTime | None = None
    owner_id: str | None = None
    wait_for_results: bool | None = False
    name: str | None = name_field()
