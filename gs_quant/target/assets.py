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
from gs_quant.base import Base, DictLike, EnumBase, InstrumentBase, Polymorphic, gs_dataclass, name_field, renamed
from gs_quant.json_convertors import Date, DateTime


class AllocatorType(EnumBase, Enum):    
    
    """Allocator type defines the type of investor company managing an asset"""

    Advisor = 'Advisor'
    Consultant_Institutional = 'Consultant (Institutional)'
    Endowment = 'Endowment'
    Family_Office_Multi = 'Family Office (Multi)'
    Family_Office_Single = 'Family Office (Single)'
    Foundation = 'Foundation'
    Fund_of_Funds = 'Fund of Funds'
    Healthcare_System = 'Healthcare System'
    Insurance_Company = 'Insurance Company'
    Outsourced_CIO = 'Outsourced CIO'
    Pension_Private = 'Pension (Private)'
    Pension_Public = 'Pension (Public)'
    Platform = 'Platform'
    Private_Bank = 'Private Bank'
    Prop_Capital_OVER_Commercial_Bank = 'Prop Capital/Commercial Bank'
    Registered_Investment_Advisor = 'Registered Investment Advisor'
    Sovereign_Wealth_Fund = 'Sovereign Wealth Fund'    


class Commodities(EnumBase, Enum):    
    
    """Commodity asset"""

    Aluminium = 'Aluminium'
    Aluminium_Alloy = 'Aluminium Alloy'
    Chicago_Ethanol = 'Chicago Ethanol'
    Coal = 'Coal'
    Coffee = 'Coffee'
    Copper = 'Copper'
    Corn = 'Corn'
    Cotton = 'Cotton'
    Crude_Palm_Oil = 'Crude Palm Oil'
    Diesel_Fuel = 'Diesel Fuel'
    Electricity = 'Electricity'
    Emissions = 'Emissions'
    Ethylene = 'Ethylene'
    Freight = 'Freight'
    Fuel_Oil = 'Fuel Oil'
    Gas_Oil = 'Gas Oil'
    Gasoline = 'Gasoline'
    Gold = 'Gold'
    Heating_Oil = 'Heating Oil'
    Iron_Ore = 'Iron Ore'
    Jet_Fuel = 'Jet Fuel'
    Lead = 'Lead'
    Lean_Hogs = 'Lean Hogs'
    NGL = 'NGL'
    Naphtha = 'Naphtha'
    Natural_Gas = 'Natural Gas'
    Nickel = 'Nickel'
    Oil = 'Oil'
    Palladium = 'Palladium'
    Platinum = 'Platinum'
    Polypropylene = 'Polypropylene'
    Primary_Aluminium = 'Primary Aluminium'
    Silver = 'Silver'
    Soybean_Meal = 'Soybean Meal'
    Soybean_Oil = 'Soybean Oil'
    Soybeans = 'Soybeans'
    Sugar = 'Sugar'
    Tin = 'Tin'
    Ultra_Low_Sulphur_Diesel = 'Ultra Low Sulphur Diesel'
    Wheat = 'Wheat'
    White_Sugar = 'White Sugar'
    Zinc = 'Zinc'    


class CommodityFamily(EnumBase, Enum):    
    
    """Commodity Family"""

    Base_Metal = 'Base Metal'
    Gas = 'Gas'
    Oil = 'Oil'
    Oil_Products = 'Oil Products'    


class CommoditySubFamily(EnumBase, Enum):    
    
    """Commodity SubFamily"""

    Crude = 'Crude'
    Fuel = 'Fuel'
    Heat = 'Heat'
    NG = 'NG'    


@gs_dataclass
class AssetMetadata(Base):
    version_timestamp: DateTime | None = None
    name: str | None = name_field()


@gs_dataclass
class Benchmark(Base):
    asset_id: str | None = None
    value: float | None = None
    name: str | None = None


@gs_dataclass
class CommodityEUNaturalGasHub(Base):
    region: str | None = None
    hub_type: str | None = None
    name: str | None = name_field()


@gs_dataclass
class CommodityNaturalGasHub(Base):
    region: str | None = None
    pipelines: tuple[str | None, ...] | None = None
    platts_codes: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class CommodityPowerAggregatedNodes(Base):
    ISO: str | None = renamed('ISO')
    aggregate_type: str | None = None
    location_name: str | None = None
    name: str | None = name_field()


@gs_dataclass
class CommodityPowerNode(Base):
    ISO: str | None = renamed('ISO')
    location_name: str | None = None
    name: str | None = name_field()


@gs_dataclass
class CommodityReferencePriceParameters(Base):
    commodity_base: str | None = None
    commodity_details: str | None = None
    currency: str | None = None
    unit: str | None = None
    exchange_id: str | None = None
    publication: str | None = None
    name: str | None = name_field()


@gs_dataclass
class FutureContract(Base):
    future_market_marquee_id: str | None = None
    contract: str | None = None
    name: str | None = name_field()


@gs_dataclass
class FutureMarket(Base):
    exchange: str | None = None
    period_frequency: str | None = None
    product_group: str | None = None
    name: str | None = name_field()


@gs_dataclass
class NumberRange(Base):
    lower_bound: float | None = None
    upper_bound: float | None = None
    name: str | None = name_field()


@gs_dataclass
class People(Base):
    portfolio_managers: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class WeatherIndexParameters(Base):
    data_provider: str | None = None
    weather_station: str | None = None
    reference_level_amount: float | None = None
    reference_level_unit: str | None = None
    weather_station_fallback: str | None = None
    weather_station_second_fallback: str | None = None
    alternative_data_provider: str | None = None
    synoptic_data_fallback: str | None = None
    adjustment_to_fallback_weather_station: str | None = None
    primary_disruption_fallbacks: str | None = None
    secondary_disruption_fallbacks: str | None = None
    final_edited_data: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class AssetStats(Base):
    last_updated_time: DateTime | None = None
    period: AssetStatsPeriod | None = None
    type_: AssetStatsType | None = renamed('type')
    stats: PerformanceStats | None = None
    start_date: Date | None = None
    end_date: Date | None = None
    name: str | None = name_field()


@gs_dataclass
class CommodConfigParameters(Base):
    infra: str | None = None
    field_history: tuple[DictLike | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class CreditBasketParameters(Base):
    index_calculation_type: IndexCalculationType | None = None
    currency: Currency | None = None
    initial_pricing_date: Date | None = None
    index_notes: str | None = None
    on_behalf_of: str | None = None
    valuation_source: BasketValuationSource | None = None
    quote_time: str | None = None
    official_side: Side | None = None
    quoting_type: QuoteType | None = None
    weighting_type: WeightingType | None = None
    close_time: DateTime | None = None
    clone_parent_id: str | None = None
    hedge_id: str | None = None
    portfolio_id: str | None = None
    index_approval_ids: tuple[str | None, ...] | None = None
    credit_basket_type: CreditBasketType | None = None
    name: str | None = name_field()


@gs_dataclass
class HedgeFundParameters(Base):
    aum: float | None = None
    strategy_aum: float | None = None
    aum_range: NumberRange | None = None
    strategy_aum_range: NumberRange | None = None
    disclaimers: str | None = None
    first_close_date: Date | None = None
    final_close_date: Date | None = None
    market_cap_category: tuple[str | None, ...] | None = None
    marketing_status: str | None = None
    preferences: DictLike | None = None
    regional_focus: tuple[str | None, ...] | None = None
    risk_taking_model: str | None = None
    strategy: str | None = None
    strategy_description: str | None = None
    targeted_gross_exposure: NumberRange | None = None
    targeted_net_exposure: NumberRange | None = None
    targeted_num_of_investments: NumberRange | None = None
    targeted_num_of_positions_short: NumberRange | None = None
    targeted_num_of_positions_long: NumberRange | None = None
    turnover: str | None = None
    vehicle_type: str | None = None
    vintage_name: str | None = None
    vintage: int | None = None
    last_returns_date: Date | None = None
    open_to_sma: bool | None = renamed('openToSMA')
    open_to_portable_alpha: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class SecuritiesLendingLoan(Base):
    asset_id: str | None = None
    fund_id: str | None = None
    lender_id: str | None = None
    borrower_id: str | None = None
    loan_status: str | None = None
    settlement_status: str | None = None
    collateral_type: str | None = None
    loan_currency: Currency | None = None
    adjustment_ind: bool | None = None
    country_of_issue: str | None = None
    input_date: Date | None = None
    effective_date: Date | None = None
    security_settle_date: Date | None = None
    cash_settle_date: Date | None = None
    term_date: Date | None = None
    return_date: Date | None = None
    name: str | None = name_field()


@gs_dataclass
class ShareClassParameters(Base):
    active_liquidity_fee: float | None = None
    additional_provisions: str | None = None
    benchmark: Benchmark | None = None
    class_fees: float | None = None
    class_type: str | None = None
    early_redemption_fee: float | None = None
    expense_ratio_gross: float | None = None
    expense_ratio_net: float | None = None
    share_class_type: str | None = None
    gate: float | None = None
    gate_type: str | None = None
    hurdle: float | None = None
    hurdle_type: str | None = None
    investment_manager: str | None = None
    investment_type: str | None = None
    institutional_share_class: bool | None = None
    lockup: float | None = None
    lockup_type: str | None = None
    management_fee: float | None = None
    minimum_subscription: float | None = None
    name: str | None = None
    number_of_shares: float | None = None
    performance_fee: float | None = None
    redemption_notice_period: float | None = None
    redemption_period: str | None = None
    share_class_currency: str | None = None
    side_pocket: str | None = None
    status: str | None = None
    sub_category: str | None = None
    term_type: str | None = None
    carried_interest_waterfall: str | None = None
    preferred_return: float | None = None
    catch_up: str | None = None
    commitment_period: float | None = None
    investment_deployment_period: float | None = None
    harvest_period: float | None = None
    extension_rights: str | None = None


@gs_dataclass
class TemporalPeople(Base):
    start_date: Date | None = None
    end_date: Date | None = None
    people: People | None = None
    name: str | None = name_field()


@gs_dataclass
class TemporalXRef(Base):
    start_date: Date | None = None
    end_date: Date | None = None
    identifiers: XRef | None = None
    name: str | None = name_field()


@gs_dataclass
class AssetGetRequestPathSchema(Base):
    limit: tuple[str, ...] | None = None
    offset: tuple[str, ...] | None = None
    scroll: tuple[str, ...] | None = None
    scroll_id: tuple[str, ...] | None = None
    as_of_time: tuple[DateTime, ...] | None = None
    field_: tuple[str, ...] | None = renamed('field')
    fields: tuple[str, ...] | None = None
    order_by: tuple[DictLike | str, ...] | None = None
    next_rebalance_date: tuple[Date, ...] | None = None
    asset_classifications_digital_asset_class: tuple[str, ...] | None = None
    sectors: tuple[str, ...] | None = None
    ticker: tuple[str, ...] | None = None
    valoren: tuple[str, ...] | None = None
    asset_parameters_payer_currency: tuple[str, ...] | None = None
    styles: tuple[tuple[str, ...], ...] | None = None
    short_name: tuple[str, ...] | None = None
    currency: tuple[str, ...] | None = None
    rating_moodys: tuple[str, ...] | None = None
    identifier: tuple[str, ...] | None = None
    rcic: tuple[str, ...] | None = None
    name_raw: tuple[str, ...] | None = None
    asset_parameters_receiver_currency: tuple[str, ...] | None = None
    primary_country_ric: tuple[str, ...] | None = None
    strike_price: tuple[str, ...] | None = None
    listed: tuple[str, ...] | None = None
    tags: tuple[str, ...] | None = None
    delisted: tuple[str, ...] | None = None
    asset_parameters_floating_rate_option: tuple[str, ...] | None = None
    first_close_date: tuple[Op | Date, ...] | None = None
    pair_calculation: tuple[str, ...] | None = None
    mic: tuple[str, ...] | None = None
    rating_fitch: tuple[str, ...] | None = None
    cusip: tuple[str, ...] | None = None
    is_legacy_pair_basket: tuple[str, ...] | None = None
    last_updated_by_id: tuple[str, ...] | None = None
    expiration_date: tuple[Date, ...] | None = None
    asset_parameters_index: tuple[str, ...] | None = None
    asset_classifications_digital_asset_sector: tuple[str, ...] | None = None
    display_id: tuple[str, ...] | None = None
    isin: tuple[str, ...] | None = None
    asset_parameters_strike_type: tuple[str, ...] | None = None
    created_by_id: tuple[str, ...] | None = None
    asset_parameters_cap_floor: tuple[str, ...] | None = None
    asset_classifications_underliers_asset_class: tuple[str, ...] | None = None
    last_updated_since: tuple[DateTime, ...] | None = None
    option_type: tuple[str, ...] | None = None
    exchange: tuple[str, ...] | None = None
    coin_metrics_id: tuple[str, ...] | None = None
    asset_class: tuple[str, ...] | None = None
    ric: tuple[str, ...] | None = None
    trading_restriction: tuple[str, ...] | None = None
    bbid: tuple[str, ...] | None = None
    underlying_asset_ids: tuple[str, ...] | None = None
    bbid_equivalent: tuple[str, ...] | None = None
    asset_parameters_index1_tenor: tuple[str, ...] | None = None
    vintage_name: tuple[str, ...] | None = None
    owner_id: tuple[str, ...] | None = None
    asset_classifications_is_primary: tuple[str, ...] | None = None
    tsdb_shortname: tuple[str, ...] | None = None
    name: tuple[str, ...] | None = None
    live_date: tuple[Op | Date, ...] | None = None
    prime_id: tuple[str, ...] | None = None
    description: tuple[str, ...] | None = None
    asset_classifications_is_country_primary: tuple[str, ...] | None = None
    sedol: tuple[str, ...] | None = None
    default_backcast: tuple[str, ...] | None = None
    final_close_date: tuple[Op | Date, ...] | None = None
    wpk: tuple[str, ...] | None = None
    id_: tuple[str, ...] | None = renamed('id')
    bcid: tuple[str, ...] | None = None
    settlement_date: tuple[Date, ...] | None = None
    last_rebalance_date: tuple[Date, ...] | None = None
    rating_second_highest: tuple[str, ...] | None = None
    region: tuple[str, ...] | None = None
    asset_parameters_payer_spread: tuple[str, ...] | None = None
    rating_linear: tuple[str, ...] | None = None
    type_: tuple[AssetType | RiskModelType, ...] | None = renamed('type')
    asset_parameters_index2_tenor: tuple[str, ...] | None = None
    rating_standard_and_poors: tuple[str, ...] | None = None
    asset_classifications_digital_asset_subsector: tuple[str, ...] | None = None
    asset_parameters_fee_currency: tuple[str, ...] | None = None
    asset_parameters_receiver_spread: tuple[str, ...] | None = None


@gs_dataclass
class Asset(Base):
    asset_class: AssetClass | None = None
    type_: AssetType | None = renamed('type')
    name: str | None = None
    active: bool | None = None
    classifications: AssetClassifications | None = None
    created_by_id: str | None = None
    created_time: DateTime | None = None
    currency: Currency | None = None
    default_quantity: float | None = None
    description: str | None = None
    economic_terms_hash: str | None = None
    entitlements: Entitlements | None = None
    entitlement_exclusions: EntitlementExclusions | None = None
    exchange: str | None = None
    id_: str | None = renamed('id')
    identifiers: tuple[Identifier | None, ...] | None = None
    last_updated_by_id: str | None = None
    last_updated_time: DateTime | None = None
    listed: bool | None = None
    live_date: Date | None = None
    key: str | None = None
    key_map: DictLike | None = None
    owner_id: str | None = None
    parameters: DictLike | None = None
    asset_stats: tuple[AssetStats | None, ...] | None = None
    people: People | None = None
    people_history: tuple[TemporalPeople | None, ...] | None = None
    rank: float | None = None
    region: Region | None = None
    report_ids: tuple[str | None, ...] | None = None
    sectors: tuple[str | None, ...] | None = None
    short_name: str | None = None
    styles: tuple[str | None, ...] | None = None
    tags: tuple[str | None, ...] | None = None
    underliers: tuple[str | None, ...] | None = None
    underlying_asset_ids: tuple[str | None, ...] | None = None
    xrefs: tuple[TemporalXRef | None, ...] | None = None
    xref: XRef | None = None
    metadata: AssetMetadata | None = None


@gs_dataclass
class AssetToInstrumentResponse(Base):
    asset_id: str | None = None
    name: str | None = None
    instrument: Polymorphic[InstrumentBase] | None = None
    size_field: str | None = None
