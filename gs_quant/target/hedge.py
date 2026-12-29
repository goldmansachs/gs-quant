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
from gs_quant.base import Base, DictLike, EnumBase, gs_dataclass, name_field, renamed, static
from gs_quant.json_convertors import Date, DateTime


class CorporateActionsTypes(EnumBase, Enum):    
    
    """Types of corporate actions in the hedge"""

    Mergers = 'Mergers'
    Quote_lot_adjustments = 'Quote lot adjustments'
    Rights = 'Rights'
    Spinoffs = 'Spinoffs'
    Cash_dividends = 'Cash dividends'
    Stock_splits = 'Stock splits'
    Reorganization = 'Reorganization'    


class HedgeObjective(EnumBase, Enum):    
    
    """The objective of the hedge."""

    Minimize_Factor_Risk = 'Minimize Factor Risk'
    Replicate_Performance = 'Replicate Performance'    


class HedgeUniverseAssetType(EnumBase, Enum):    
    
    """Type of assets that will be added to the hedge universe."""

    Custom_Basket = 'Custom Basket'
    ETF = 'ETF'
    Research_Basket = 'Research Basket'
    Single_Stock = 'Single Stock'    


class HedgerComparisonType(EnumBase, Enum):    
    
    Asset = 'Asset'
    Portfolio = 'Portfolio'
    Hedge = 'Hedge'    


class HedgerConstraintPrioritySetting(EnumBase, Enum):    
    
    """Priority of the constraint from 0-5 (prioritized in that order). The
       optimization will fail if it cannot meet a constraint with 0 priority. A
       constraint with priority of 1-5 can be called a relaxed constraint, which
       means that the optimization will make its best effort to meet the
       constraint but will not fail if it cannot."""

    _0 = '0'
    _1 = '1'
    _2 = '2'
    _3 = '3'
    _4 = '4'
    _5 = '5'    


class SamplingPeriod(EnumBase, Enum):    
    
    """The length of time in between return samples."""

    Daily = 'Daily'
    Weekly = 'Weekly'    


@gs_dataclass
class AssetConstraint(Base):
    asset_id: str | None = None
    max_: float | None = renamed('max')
    min_: float | None = renamed('min')
    name: str | None = name_field()


@gs_dataclass
class BasketConditions(Base):
    pass


@gs_dataclass
class ClassificationConstraint(Base):
    type_: str | None = renamed('type')
    name: str | None = None
    max_: float | None = renamed('max')
    min_: float | None = renamed('min')


@gs_dataclass
class ESGConstraint(Base):
    name: str | None = None
    max_: float | None = renamed('max')
    min_: float | None = renamed('min')


@gs_dataclass
class FactorConstraint(Base):
    factor: str | None = None
    exposure: float | None = None
    name: str | None = name_field()


@gs_dataclass
class FactorExposure(Base):
    factor: str | None = None
    exposure: float | None = None
    name: str | None = name_field()


@gs_dataclass
class FactorMCTRByGroupConstraint(Base):
    factors: tuple[str | None, ...] | None = None
    max_: float | None = renamed('max')
    name: str | None = name_field()


@gs_dataclass
class HedgeObjectiveRiskParameters(Base):
    weight: float | None = None
    factor_weight: float | None = None
    specific_weight: float | None = None
    risk_type: str | None = static('Variance')
    name: str | None = name_field()


@gs_dataclass
class HedgerComparisonProperties(Base):
    hedge_value_type: str | None = None
    hedge_value: float | None = None
    name: str | None = name_field()


@gs_dataclass
class FactorExposures(Base):
    country: tuple[FactorExposure | None, ...] | None = None
    industry: tuple[FactorExposure | None, ...] | None = None
    sector: tuple[FactorExposure | None, ...] | None = None
    style: tuple[FactorExposure | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class FactorHedgeUniverse(Base):
    asset_ids: tuple[str | None, ...] | None = None
    asset_types: tuple[HedgeUniverseAssetType | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class FactorHedgerConstraintPrioritySettings(Base):
    min_sector_weights: HedgerConstraintPrioritySetting | None = None
    max_sector_weights: HedgerConstraintPrioritySetting | None = None
    min_industry_weights: HedgerConstraintPrioritySetting | None = None
    max_industry_weights: HedgerConstraintPrioritySetting | None = None
    min_region_weights: HedgerConstraintPrioritySetting | None = None
    max_region_weights: HedgerConstraintPrioritySetting | None = None
    min_country_weights: HedgerConstraintPrioritySetting | None = None
    max_country_weights: HedgerConstraintPrioritySetting | None = None
    style_exposures: HedgerConstraintPrioritySetting | None = None
    country_exposures: HedgerConstraintPrioritySetting | None = None
    region_exposures: HedgerConstraintPrioritySetting | None = None
    industry_exposures: HedgerConstraintPrioritySetting | None = None
    sector_exposures: HedgerConstraintPrioritySetting | None = None
    name: str | None = name_field()


@gs_dataclass
class HedgeConstituent(Base):
    asset_id: str | None = None
    name: str | None = None
    weight: float | None = None
    currency: Currency | None = None
    country: str | None = None
    correlation: float | None = None
    transaction_cost: float | None = None
    marginal_cost: float | None = None
    borrow_cost: float | None = None
    shares: float | None = None
    price: float | None = None
    multiplier: float | None = None
    notional: float | None = None
    bbid: str | None = None
    adv_percentage: float | None = None
    sector: str | None = None
    industry: str | None = None


@gs_dataclass
class HedgeObjectiveParameters(Base):
    parameters: HedgeObjectiveRiskParameters | None = None
    name: str | None = name_field()


@gs_dataclass
class FactorHedgerResultPositions(Base):
    beta_exposure: float | None = None
    daily_va_r: float | None = None
    factor_exposures: FactorExposures | None = None
    specific_exposure: float | None = None
    systematic_exposure: float | None = None
    total_risk: float | None = None
    volatility: float | None = None
    net_exposure: float | None = None
    constituents: tuple[HedgeConstituent | None, ...] | None = None
    number_of_positions: float | None = None
    cumulative_pnl: tuple[tuple[Date | float | None, ...] | None, ...] | None = None
    transaction_cost: float | None = None
    borrow_cost_bps: float | None = None
    max_drawdown: float | None = None
    gross_exposure: float | None = None
    long_exposure: float | None = None
    short_exposure: float | None = None
    tracking_error: float | None = None
    correlation: float | None = None
    exposure_overlap_with_target: float | None = None
    total_pnl: float | None = None
    turnover_percentage: float | None = None
    name: str | None = name_field()


@gs_dataclass
class HedgeBenchmark(Base):
    asset_id: str | None = None
    cumulative_pnl: tuple[tuple[Date | float | None, ...] | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class HedgeGetManyRequestPathSchema(Base):
    limit: tuple[str, ...] | None = None
    offset: tuple[str, ...] | None = None
    scroll: tuple[str, ...] | None = None
    scroll_id: tuple[str, ...] | None = None
    ids: tuple[str, ...] | None = None
    order_by: tuple[DictLike | str, ...] | None = None
    hedge_tracking_error: tuple[float, ...] | None = None
    hedge_volatility: tuple[float, ...] | None = None
    tags: tuple[str, ...] | None = None
    last_updated_by_id: tuple[str, ...] | None = None
    created_by_id: tuple[str, ...] | None = None
    target_notional: tuple[float, ...] | None = None
    owner_id: tuple[str, ...] | None = None
    hedge_annualized_volatility: tuple[float, ...] | None = None
    name: tuple[str, ...] | None = None
    description: tuple[str, ...] | None = None
    id_: tuple[str, ...] | None = renamed('id')
    objective: tuple[str, ...] | None = None
    hedge_notional: tuple[float, ...] | None = None


@gs_dataclass
class PerformanceHedgeResult(Base):
    target: DictLike | None = None
    hedge: DictLike | None = None
    hedged_target: DictLike | None = None
    benchmarks: tuple[DictLike | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class FactorHedgeResult(Base):
    hedge: FactorHedgerResultPositions | None = None
    hedged_target: FactorHedgerResultPositions | None = None
    target: FactorHedgerResultPositions | None = None
    name: str | None = name_field()


@gs_dataclass
class HedgerComparison(Base):
    entity_id: str | None = None
    entity_type: HedgerComparisonType | None = None
    hedge_properties: HedgerComparisonProperties | None = None
    result: FactorHedgeResult | PerformanceHedgeResult | None = None
    name: str | None = name_field()


@gs_dataclass
class Target(Base):
    id_: str | None = renamed('id')
    tags: tuple[PositionTag | None, ...] | None = None
    parent_sts_id: str | None = None
    positions: tuple[Position | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class FactorHedgeParameters(Base):
    risk_model: str | None = None
    target_notional: float | None = None
    hedge_target: Target | None = None
    hedge_universe: FactorHedgeUniverse | None = None
    hedge_date: Date | None = None
    backtest_start_date: Date | None = None
    backtest_end_date: Date | None = None
    target_net_notional: float | None = None
    hedge_notional: float | None = None
    aum_source: RiskAumSource | None = None
    custom_aum_value: float | None = None
    fx_hedged: bool | None = None
    exclude_target_assets: bool | None = None
    exclude_corporate_actions: bool | None = None
    exclude_corporate_actions_types: tuple[CorporateActionsTypes | None, ...] | None = None
    exclude_hard_to_borrow_assets: bool | None = None
    exclude_restricted_assets: bool | None = None
    max_adv_percentage: float | None = None
    explode_universe: bool | None = None
    min_names: float | None = None
    max_names: float | None = None
    max_trades: float | None = None
    min_weight: float | None = None
    max_weight: float | None = None
    min_market_cap: float | None = None
    max_market_cap: float | None = None
    max_factor_mctr: float | None = renamed('maxFactorMCTR')
    max_factor_mctr_by_group: tuple[FactorMCTRByGroupConstraint | None, ...] | None = renamed('maxFactorMCTRByGroup')
    market_participation_rate: float | None = 10
    asset_constraints: tuple[AssetConstraint | None, ...] | None = None
    constrain_assets_by_notional: bool | None = None
    allow_long_short: bool | None = None
    only_reweight_target_composition: bool | None = None
    factor_constraints: tuple[FactorConstraint | None, ...] | None = None
    classification_constraints: tuple[ClassificationConstraint | None, ...] | None = None
    esg_constraints: tuple[ESGConstraint | None, ...] | None = None
    constraint_priority_settings: FactorHedgerConstraintPrioritySettings | None = None
    comparisons: tuple[HedgerComparison | None, ...] | None = None
    turnover_portfolio_id: str | None = None
    turnover_tags: tuple[PositionTag | None, ...] | None = None
    max_turnover_percentage: float | None = None
    turnover_notional_type: str | None = None
    return_type: ReturnType | None = None
    is_best_basket: bool | None = None
    is_sector_etf: bool | None = renamed('isSectorETF')
    is_sts: bool | None = renamed('isSTS')
    hedge_objective_parameters: HedgeObjectiveParameters | None = None
    gross_notional: float | None = None
    net_notional: float | None = None
    name: str | None = name_field()


@gs_dataclass
class PerformanceHedgeParameters(Base):
    hedge_target: Target | None = None
    universe: tuple[str | None, ...] | None = None
    notional: float | None = None
    observation_start_date: Date | None = None
    observation_end_date: Date | None = None
    backtest_start_date: Date | None = None
    backtest_end_date: Date | None = None
    sampling_period: SamplingPeriod | None = SamplingPeriod.Weekly
    aum_source: RiskAumSource | None = None
    custom_aum_value: float | None = None
    max_leverage: float | None = None
    percentage_in_cash: float | None = None
    explode_universe: bool | None = None
    exclude_target_assets: bool | None = None
    exclude_corporate_actions: bool | None = None
    exclude_corporate_actions_types: tuple[CorporateActionsTypes | None, ...] | None = None
    exclude_hard_to_borrow_assets: bool | None = None
    exclude_restricted_assets: bool | None = None
    max_adv_percentage: float | None = None
    max_return_deviation: float | None = None
    max_weight: float | None = None
    min_weight: float | None = None
    min_names: float | None = None
    max_names: float | None = None
    min_market_cap: float | None = None
    max_market_cap: float | None = None
    market_participation_rate: float | None = 10
    currency: str | None = None
    asset_constraints: tuple[AssetConstraint | None, ...] | None = None
    classification_constraints: tuple[ClassificationConstraint | None, ...] | None = None
    esg_constraints: tuple[ESGConstraint | None, ...] | None = None
    benchmarks: tuple[str | None, ...] | None = None
    use_machine_learning: bool | None = False
    lasso_weight: float | None = None
    ridge_weight: float | None = None
    return_type: ReturnType | None = None
    is_sts: bool | None = renamed('isSTS')
    name: str | None = name_field()


@gs_dataclass
class Hedge(Base):
    name: str | None = None
    parameters: FactorHedgeParameters | PerformanceHedgeParameters | None = None
    id_: str | None = renamed('id')
    owner_id: str | None = None
    created_by_id: str | None = None
    created_time: DateTime | None = None
    last_updated_by_id: str | None = None
    last_updated_time: DateTime | None = None
    entitlements: Entitlements | None = None
    tags: tuple[str | None, ...] | None = None
    description: str | None = None
    objective: HedgeObjective | None = None
    result: FactorHedgeResult | PerformanceHedgeResult | None = None
    comparison_results: tuple[HedgerComparison | None, ...] | None = None
