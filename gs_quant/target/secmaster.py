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
from gs_quant.base import Base, DictLike, EnumBase, HashableMap, gs_dataclass, name_field, renamed
from gs_quant.json_convertors import Date, DateTime


class SecMasterAssetType(EnumBase, Enum):    
    
    """Asset type differentiates the product categorization or contract type."""

    ETF = 'ETF'
    ETN = 'ETN'
    Future = 'Future'
    Index = 'Index'
    Option = 'Option'
    Preferred_Stock = 'Preferred Stock'
    Single_Stock = 'Single Stock'
    Common_Stock = 'Common Stock'
    ADR = 'ADR'
    GDR = 'GDR'
    Dutch_Cert = 'Dutch Cert'
    NY_Reg_Shrs = 'NY Reg Shrs'
    Receipt = 'Receipt'
    Unit = 'Unit'
    Mutual_Fund = 'Mutual Fund'
    Right = 'Right'
    Preferred = 'Preferred'
    Private_Preferred = 'Private Preferred'
    Misc_ = 'Misc.'
    REIT = 'REIT'
    Private_Comp = 'Private Comp'
    Preference = 'Preference'
    Ltd_Part = 'Ltd Part'
    Tracking_Stk = 'Tracking Stk'
    Royalty_Trst = 'Royalty Trst'
    Closed_End_Fund = 'Closed-End Fund'
    Open_End_Fund = 'Open-End Fund'
    Fund_of_Funds = 'Fund of Funds'
    MLP = 'MLP'
    Stapled_Security = 'Stapled Security'
    Savings_Share = 'Savings Share'
    Equity_WRT = 'Equity WRT'
    Savings_Plan = 'Savings Plan'
    Equity_Index = 'Equity Index'
    Municipal_Bond = 'Municipal Bond'
    Corporate_Bond = 'Corporate Bond'
    Government_Bond = 'Government Bond'
    Agency_Bond = 'Agency Bond'
    Currency = 'Currency'
    Equity_Option = 'Equity Option'
    Financial_index_future_ = 'Financial index future.'
    Single_Stock_Future = 'Single Stock Future'
    Pool = 'Pool'
    Certificate_Of_Deposit = 'Certificate Of Deposit'
    Debt_Structured_Note = 'Debt Structured Note'
    Agency_CMO = 'Agency CMO'
    Future_Option = 'Future Option'
    Convertible_Bond = 'Convertible Bond'
    Austrian_Crt = 'Austrian Crt'
    BDR = 'BDR'
    Belgium_Cert = 'Belgium Cert'
    CDR = 'CDR'
    EDR = 'EDR'
    German_Cert = 'German Cert'
    IDR = 'IDR'
    RDC = 'RDC'
    Swiss_Cert = 'Swiss Cert'
    Canadian_DR = 'Canadian DR'
    Singapore_DR = 'Singapore DR'
    To_Be_Announced = 'To Be Announced'
    Basket = 'Basket'
    Physical_index_future_ = 'Physical index future.'
    Generic_Future = 'Generic Future'
    Generic_Future_Series = 'Generic Future Series'    


class SecMasterCorporateActionStatus(EnumBase, Enum):    
    
    """Status of corporate actions."""

    Normal = 'Normal'
    Completed = 'Completed'
    Pending = 'Pending'
    Deleted = 'Deleted'
    Incomplete = 'Incomplete'
    Missing_Adj_Factor = 'Missing Adj Factor'
    Not_Quoted_By_Exchange = 'Not Quoted By Exchange'
    Missing_Terms = 'Missing Terms'
    Cancelled = 'Cancelled'
    Lapsed = 'Lapsed'
    Proposed = 'Proposed'
    Withdrawn = 'Withdrawn'
    All = 'All'    


class SecMasterCorporateActionType(EnumBase, Enum):    
    
    """Types of corporate actions."""

    Cash_Dividend = 'Cash Dividend'
    Merger = 'Merger'
    Spinoff = 'Spinoff'
    Split = 'Split'
    Rights = 'Rights'
    Reorganization = 'Reorganization'
    Special_Adjustment = 'Special Adjustment'
    Quote_Lot_Adjustment = 'Quote Lot Adjustment'
    Currency_Adjustment = 'Currency Adjustment'
    All = 'All'    


@gs_dataclass
class FederatedGetRequestPathSchema(Base):
    identifier: tuple[str, ...] | None = None
    id_: tuple[str, ...] | None = renamed('id')
    asset_id: tuple[str, ...] | None = None
    gsid: tuple[str, ...] | None = None
    ticker: tuple[str, ...] | None = None
    bbid: tuple[str, ...] | None = None
    bcid: tuple[str, ...] | None = None
    ric: tuple[str, ...] | None = None
    rcic: tuple[str, ...] | None = None
    cusip: tuple[str, ...] | None = None
    cins: tuple[str, ...] | None = None
    sedol: tuple[str, ...] | None = None
    isin: tuple[str, ...] | None = None
    gss: tuple[str, ...] | None = None
    prime_id: tuple[str, ...] | None = None
    type_: tuple[str, ...] | None = renamed('type')
    country_code: tuple[str, ...] | None = None
    exchange: tuple[str, ...] | None = None
    is_primary: tuple[str, ...] | None = None
    effective_date: tuple[Date, ...] | None = None
    limit: tuple[str, ...] | None = None
    offset_key: tuple[str, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class FederatedResponse(Base):
    request_id: str | None = None
    offset_key: str | None = None
    securities_master: DictLike | None = renamed('SecuritiesMaster')
    asset_service: DictLike | None = renamed('AssetService')
    error: str | None = None
    name: str | None = name_field()


@gs_dataclass
class SecMasterCapEndpointResponse(Base):
    asset_types_total: HashableMap[str, float] | None = None
    total_results: int | None = None
    results: tuple[DictLike | None, ...] | None = None
    as_of_time: DateTime | None = None
    request_id: str | None = None
    name: str | None = name_field()


SecMasterIdentifiers = dict


@gs_dataclass
class SecMasterRecord(Base):
    recordid: float | None = None
    action_type: str | None = None
    instrument_value: float | None = None
    data_value: float | None = None
    term_type: str | None = None
    name: str | None = name_field()


@gs_dataclass
class SecMasterResourceCompany(Base):
    company_id: float | None = None
    company_name: str | None = None
    identifiers: DictLike | None = None
    name: str | None = None
    issuer_id: str | None = None


@gs_dataclass
class SecMasterTemporalCompany(Base):
    gs_company_id: str | None = None
    id_: str | None = renamed('id')
    start_date: Date | None = None
    end_date: Date | None = None
    name: str | None = None


@gs_dataclass
class ExchangeGetRequestPathSchema(Base):
    gs_exchange_id: tuple[str, ...] | None = None
    mic: tuple[str, ...] | None = None
    operating_mic: tuple[str, ...] | None = None
    ric_suffix_code: tuple[str, ...] | None = None
    ric_exchange_code: tuple[str, ...] | None = None
    bbg_exchange_code: tuple[str, ...] | None = None
    name: tuple[str, ...] | None = None
    country: tuple[str, ...] | None = None
    fields: tuple[str, ...] | None = None
    as_of_date: tuple[Date, ...] | None = None
    limit: tuple[str, ...] | None = None
    offset: tuple[str, ...] | None = None
    offset_key: tuple[str, ...] | None = None


@gs_dataclass
class SecMasterCorporateAction(Base):
    actionid: str | None = None
    eventid: str | None = None
    gsid: str | None = None
    event_type: SecMasterCorporateActionType | None = None
    announce_date: Date | None = None
    effective_date: Date | None = None
    multiplicative_adjust: float | None = None
    additive_adjust: float | None = None
    event_status: SecMasterCorporateActionStatus | None = None
    records: tuple[SecMasterRecord | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class SecMasterExchange(Base):
    gs_exchange_id: str | None = None
    id_: str | None = renamed('id')
    name: str | None = None
    country: str | None = None
    timezone: str | None = None
    type_: str | None = renamed('type')
    identifiers: SecMasterIdentifiers | None = None


@gs_dataclass
class SecMasterGetActionsRequestPathSchema(Base):
    event_type: tuple[SecMasterCorporateActionType, ...] | None = None
    event_status: tuple[SecMasterCorporateActionStatus, ...] | None = None
    gsid: tuple[str, ...] | None = None
    event_id: tuple[str, ...] | None = None
    corp_action_id: tuple[str, ...] | None = None
    effective_date: tuple[Date, ...] | None = None
    as_of_time: tuple[DateTime, ...] | None = None
    effective_date_from: tuple[Date, ...] | None = None
    effective_date_to: tuple[Date, ...] | None = None
    offset_key: tuple[str, ...] | None = None
    limit: tuple[str, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class SecMasterGetCapitalStructureRequestPathSchema(Base):
    issuer_id: tuple[str, ...] | None = None
    type_: tuple[str, ...] | None = renamed('type')
    as_of_time: tuple[DateTime, ...] | None = None
    is_primary: tuple[str, ...] | None = None
    effective_date: tuple[Date, ...] | None = None
    limit: tuple[str, ...] | None = None
    offset_key: tuple[str, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class SecMasterGetRequestPathSchema(Base):
    identifier: tuple[str, ...] | None = None
    gsid: tuple[str, ...] | None = None
    ticker: tuple[str, ...] | None = None
    bbg: tuple[str, ...] | None = None
    bbid: tuple[str, ...] | None = None
    ric: tuple[str, ...] | None = None
    rcic: tuple[str, ...] | None = None
    cusip: tuple[str, ...] | None = None
    cins: tuple[str, ...] | None = None
    sedol: tuple[str, ...] | None = None
    isin: tuple[str, ...] | None = None
    gss: tuple[str, ...] | None = None
    prime_id: tuple[str, ...] | None = None
    barra_id: tuple[str, ...] | None = None
    axioma_id: tuple[str, ...] | None = None
    type_: tuple[SecMasterAssetType, ...] | None = renamed('type')
    country_code: tuple[CountryCode, ...] | None = None
    is_primary: tuple[str, ...] | None = None
    all_listings: tuple[str, ...] | None = None
    effective_date: tuple[Date, ...] | None = None
    as_of_time: tuple[DateTime, ...] | None = None
    limit: tuple[str, ...] | None = None
    offset_key: tuple[str, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class SecMasterResourceExchange(Base):
    name: str | None = None
    identifiers: SecMasterIdentifiers | None = None


@gs_dataclass
class SecMasterResourceProduct(Base):
    name: str | None = None
    identifiers: SecMasterIdentifiers | None = None


@gs_dataclass
class SecMasterTemporalProduct(Base):
    gsid: str | None = None
    id_: str | None = renamed('id')
    start_date: Date | None = None
    end_date: Date | None = None
    name: str | None = None
    country: str | None = None
    primary_exchange_id: str | None = None
    type_: SecMasterAssetType | None = renamed('type')
    subtype: str | None = None
    source: str | None = None
    flag: bool | None = None
    update_time: DateTime | None = None


@gs_dataclass
class SecMasterAsset(Base):
    id_: str | None = renamed('id')
    effective_date: Date | None = None
    start_date: Date | None = None
    name: str | None = None
    asset_class: AssetClass | None = None
    type_: SecMasterAssetType | None = renamed('type')
    product: SecMasterResourceProduct | None = None
    exchange: SecMasterResourceExchange | None = None
    currency: str | None = None
    company: SecMasterResourceCompany | None = None
    issuer: SecMasterResourceCompany | None = None
    classifications: AssetClassifications | None = None
    identifiers: SecMasterIdentifiers | None = None
    active_listing: bool | None = None
    last_active_date: Date | None = None


@gs_dataclass
class SecMasterResponseActions(Base):
    results: tuple[SecMasterCorporateAction | None, ...] | None = None
    total_results: float | None = None
    offset_key: str | None = None
    name: str | None = name_field()


@gs_dataclass
class SecMasterResponseMulti(Base):
    request_id: str | None = None
    results: tuple[SecMasterExchange | SecMasterTemporalCompany | SecMasterTemporalProduct | None, ...] | None = None
    total_results: float | None = None
    offset_key: str | None = None
    limit: int | None = None
    offset: int | None = None
    name: str | None = name_field()


@gs_dataclass
class SecMasterResponseAssets(Base):
    results: tuple[SecMasterAsset | None, ...] | None = None
    total_results: float | None = None
    offset_key: str | None = None
    limit: int | None = None
    offset: int | None = None
    update_time: DateTime | None = None
    name: str | None = name_field()
