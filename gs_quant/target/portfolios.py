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
from gs_quant.base import Base, EnumBase, gs_dataclass, name_field, renamed
from gs_quant.json_convertors import Date, DateTime


class ActiveWeightType(EnumBase, Enum):    
    
    """Weight type used to calculate active holdings."""

    Net = 'Net'
    Gross = 'Gross'    


class ClientPositionFilter(EnumBase, Enum):    
    
    """Filter used to select client positions from GRDB. 'oeId' selects all positions
       associated with the provided oeId. 'oeIdOrClientAccounts' selects
       positions associated with their the provided oeId or ClientAccounts.
       'clientAccounts' selects positions only associated with those provided
       accounts."""

    oeId = 'oeId'
    clientAccounts = 'clientAccounts'
    oeIdOrClientAccounts = 'oeIdOrClientAccounts'    


class PortfolioType(EnumBase, Enum):    
    
    """Portfolio type differentiates the portfolio categorization"""

    Securities_Lending = 'Securities Lending'
    Draft_Portfolio = 'Draft Portfolio'
    Draft_Bond = 'Draft Bond'
    PCO_Portfolio = 'PCO Portfolio'
    PCO_Share_Class = 'PCO Share Class'
    RIA_Portfolio = 'RIA Portfolio'    


class PositionIngestionMethod(EnumBase, Enum):    
    
    """Specifies the method used by the position provider to ingest positions"""

    FTP = 'FTP'
    API_Upload = 'API Upload'
    Manual_Entry = 'Manual Entry'    


class PositionProviderType(EnumBase, Enum):    
    
    """Specifies the type of position provider"""

    OMS = 'OMS'
    External_Vendor = 'External Vendor'
    End_User = 'End User'    


class RefreshInterval(EnumBase, Enum):    
    
    """These intervals determine how often a portfolio is refreshed"""

    Daily = 'Daily'
    Start_Of_Week = 'Start Of Week'
    End_Of_Week = 'End Of Week'
    Start_Of_Month = 'Start Of Month'
    End_Of_Month = 'End Of Month'    


@gs_dataclass
class CreditPreTradePortfolioActiveReplacement(Base):
    original_bond: str | None = None
    replacement_bond: str | None = None
    name: str | None = name_field()


@gs_dataclass
class PCOSecurityLevelHedgingData(Base):
    hedge_ccy: str | None = renamed('hedgeCCY')
    security_name: str | None = None
    security_ccy: str | None = renamed('securityCCY')
    security_exposure: str | None = None
    open_hedge_notional_in_hedging_ccy: str | None = renamed('openHedgeNotionalInHedgingCCY')
    exposure_in_hedging_ccy: str | None = renamed('exposureInHedgingCCY')
    weight: str | None = None
    name: str | None = name_field()


@gs_dataclass
class SecDbBookDetail(Base):
    book_id: str | None = None
    book_type: str | None = None
    name: str | None = name_field()


@gs_dataclass
class CreditPreTradePortfolioParameters(Base):
    active_replacements: tuple[CreditPreTradePortfolioActiveReplacement | None, ...] | None = None
    date: Date | None = None
    currency: Currency | None = None
    reference_id: str | None = None
    name: str | None = name_field()


@gs_dataclass
class GRDBPortfolioParameters(Base):
    oe_id: str | None = None
    client_name: str | None = None
    increment: str | None = None
    risk_packages: tuple[str | None, ...] | None = None
    enabled: str | None = None
    is_live: str | None = None
    client_account_names: tuple[str | None, ...] | None = None
    oasis_account_names: tuple[str | None, ...] | None = renamed('OasisAccountNames')
    client_position_filter: ClientPositionFilter | None = None
    name: str | None = name_field()


@gs_dataclass
class PCOTrade(Base):
    fill_rate: str | None = None
    include_in_hedge: bool | None = None
    settlement_date: Date | None = None
    spot_ref: str | None = None
    notes: str | None = None
    creation_date: Date | None = None
    base_currency: Currency | None = None
    quote_currency: Currency | None = None
    base_currency_notional: str | None = None
    quote_currency_notional: str | None = None
    trade_date: Date | None = None
    fixing_ref: str | None = None
    side: str | None = None
    name: str | None = name_field()


@gs_dataclass
class TemporalPortfolioParameters(Base):
    return_type: ReturnType | None = None
    refresh_interval: RefreshInterval | None = None
    active_weight_type: ActiveWeightType | None = None
    name: str | None = name_field()


@gs_dataclass
class PCOPortfolioParameters(Base):
    base_currency: Currency | None = None
    local_currency: Currency | None = None
    fund_calendar: str | None = None
    calculation_currency: PCOCurrencyType | None = None
    hedge_settlement_interval: tuple[PCOParameterValues | None, ...] | None = None
    hedge_settlement_day: tuple[PCOParameterValues | None, ...] | None = None
    roll_horizon: tuple[PCOParameterValues | None, ...] | None = None
    roll_split_days: tuple[str | None, ...] | None = None
    pnl_currency: tuple[PCOParameterValues | None, ...] | None = None
    nav_publication_period: tuple[PCOParameterValues | None, ...] | None = None
    roll_date_zero_threshold: bool | None = None
    unrealised_mark_to_market: PCOUnrealisedMarkToMarket | None = None
    target_deviation: tuple[PCOTargetDeviation | None, ...] | None = None
    cash_balances: tuple[PCOCashBalance | None, ...] | None = None
    exposure: PCOExposure | None = None
    pco_share_class: PCOShareClass | None = None
    settlements: tuple[PCOSettlements | None, ...] | None = None
    show_cash: bool | None = None
    show_exposure: bool | None = None
    enable_rfq: bool | None = renamed('enableRFQ')
    hrr_enabled: bool | None = None
    display_group_name: str | None = None
    ccys_enabled_for_deliverable: tuple[Currency | None, ...] | None = None
    fixing_descriptions: tuple[str | None, ...] | None = None
    pco_origin: PCOOrigin | None = None
    version: str | None = None
    trades: tuple[PCOTrade | None, ...] | None = None
    investment_ratio: str | None = None
    roll_currency: tuple[PCOParameterValues | None, ...] | None = None
    param_version: str | None = None
    security_breakdown: PCOSecurityBreakdown | None = None
    security_level_hedging_data: tuple[PCOSecurityLevelHedgingData | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class Portfolio(Base):
    currency: Currency | None = None
    name: str | None = None
    id_: str | None = renamed('id')
    created_by_id: str | None = None
    created_time: DateTime | None = None
    description: str | None = None
    entitlements: Entitlements | None = None
    entitlement_exclusions: EntitlementExclusions | None = None
    identifiers: tuple[Identifier | None, ...] | None = None
    last_updated_by_id: str | None = None
    last_updated_time: DateTime | None = None
    owner_id: str | None = None
    report_ids: tuple[str | None, ...] | None = None
    scenario_ids: tuple[str | None, ...] | None = None
    short_name: str | None = None
    underlying_portfolio_ids: tuple[str | None, ...] | None = None
    tags: tuple[str | None, ...] | None = None
    type_: PortfolioType | None = renamed('type')
    parameters: CreditPreTradePortfolioParameters | GRDBPortfolioParameters | LiquidityRequest | PCOPortfolioParameters | TemporalPortfolioParameters | tuple[SecDbBookDetail | None, ...] | None = None
    aum_source: RiskAumSource | None = None
    tag_name_hierarchy: tuple[str | None, ...] | None = None


@gs_dataclass
class PortfolioTree(Base):
    tag_name: str | None = None
    tag_value: str | None = None
    leaf_tag_name: str | None = None
    reports: tuple[Report | None, ...] | None = None
    sub_portfolios: tuple[PortfolioTree | None, ...] | None = None
    name: str | None = name_field()
