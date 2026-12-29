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
from gs_quant.json_convertors import Date, DateTime, FloatOrStr


class ApprovalStatus(EnumBase, Enum):    
    
    """Current status of an approval"""

    Draft = 'Draft'
    Cancelled = 'Cancelled'
    Submitted = 'Submitted'
    Approved = 'Approved'
    Approving = 'Approving'
    Rejected = 'Rejected'
    Locked = 'Locked'
    Error = 'Error'    


class ISelectActionType(EnumBase, Enum):    
    
    """Workflow actions that exist in ISelect"""

    GetStatus = 'GetStatus'
    ValidateRebalance = 'ValidateRebalance'
    ToggleConstraints = 'ToggleConstraints'
    GenerateSubmissionConfirm = 'GenerateSubmissionConfirm'
    GenerateSubmissionConfirmWithWaiver = 'GenerateSubmissionConfirmWithWaiver'
    SubmitRebalance = 'SubmitRebalance'
    CancelRebalance = 'CancelRebalance'
    SubmitDraft = 'SubmitDraft'
    CancelDraft = 'CancelDraft'
    AgeDraft = 'AgeDraft'
    RerunChecks = 'RerunChecks'
    TraderApproves = 'TraderApproves'
    TraderRejects = 'TraderRejects'
    ClientVerifierApproves = 'ClientVerifierApproves'
    ClientVerifierRejects = 'ClientVerifierRejects'
    ClearException = 'ClearException'
    ClientAcknowledges = 'ClientAcknowledges'
    AllowWaiver = 'AllowWaiver'
    DisableWaiver = 'DisableWaiver'    


class IndicesCurrency(EnumBase, Enum):    
    
    """Currencies supported for Indices"""

    USD = 'USD'
    EUR = 'EUR'
    GBP = 'GBP'
    CAD = 'CAD'
    AUD = 'AUD'
    BRL = 'BRL'
    CHF = 'CHF'
    CNH = 'CNH'
    CNY = 'CNY'
    CNO = 'CNO'
    DKK = 'DKK'
    HKD = 'HKD'
    IDR = 'IDR'
    ILS = 'ILS'
    INR = 'INR'
    JPY = 'JPY'
    KRW = 'KRW'
    KWD = 'KWD'
    MXN = 'MXN'
    MYR = 'MYR'
    NOK = 'NOK'
    NZD = 'NZD'
    PHP = 'PHP'
    PLN = 'PLN'
    RUB = 'RUB'
    SAR = 'SAR'
    SEK = 'SEK'
    SGD = 'SGD'
    THB = 'THB'
    TRY = 'TRY'
    TWD = 'TWD'
    VND = 'VND'
    ZAR = 'ZAR'    


@gs_dataclass
class IndicesConstructRequestTypes(Base):
    pass


@gs_dataclass
class IndicesConstructResponseTypes(Base):
    pass


@gs_dataclass
class IndicesRebalanceActionTypes(Base):
    pass


@gs_dataclass
class IndicesRebalanceInputTypes(Base):
    pass


@gs_dataclass
class ApprovalComment(Base):
    timestamp: DateTime | None = None
    message: str | None = None
    name: str | None = name_field()


@gs_dataclass
class CryptoBasketParameters(Base):
    initial_price: float | None = None
    target_notional: float | None = None
    divisor: float | None = None
    name: str | None = name_field()


@gs_dataclass
class CustomBasketRiskParams(Base):
    risk_model: str | None = None
    fx_hedged: bool | None = None
    delete: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class CustomBasketsRebalanceAction(IndicesRebalanceActionTypes):
    comment: str | None = None
    action_type: str | None = None
    name: str | None = name_field()


@gs_dataclass
class CustomBasketsResponse(IndicesConstructResponseTypes):
    status: str | None = None
    report_id: str | None = None
    asset_id: str | None = None
    name: str | None = name_field()


@gs_dataclass
class ISelectError(Base):
    status_code: str | None = renamed('Status Code')
    validation_messages: tuple[str | None, ...] | None = renamed('Validation Messages')
    date_validation_errors: tuple[str | None, ...] | None = renamed('Date Validation Errors')
    index_parameters_errors: tuple[str | None, ...] | None = renamed('Index Parameters Errors')
    underlyer_validation_errors: tuple[str | None, ...] | None = renamed('Underlyer Validation Errors')
    name: str | None = name_field()


@gs_dataclass
class ISelectIndexParameters(Base):
    name: str | None = None
    value: FloatOrStr | None = None


@gs_dataclass
class ISelectSeries(Base):
    data: tuple | None = None
    identifier: str | None = None
    identifier_type: str | None = None
    name: str | None = None


@gs_dataclass
class IndicesPositionInput(Base):
    asset_id: str | None = None
    weight: float | None = None
    name: str | None = name_field()


@gs_dataclass
class Link(Base):
    title: str | None = None
    source: str | None = None
    name: str | None = name_field()


@gs_dataclass
class CreditCustomBasketPricingParameters(Base):
    quote_source: BasketValuationSource | None = None
    quote_time: str | None = '16:00:00'
    quote_side: Side | None = 'Mid'
    quoting_type: QuoteType | None = None
    weighting_type: WeightingType | None = None
    currency: Currency | None = None
    name: str | None = name_field()


@gs_dataclass
class CustomBasketsPricingParameters(Base):
    currency: IndicesCurrency | None = None
    asset_data_set_id: str | None = None
    divisor: float | None = None
    fx_data_set_id: str | None = None
    fallback_date: str | None = None
    initial_price: float | None = None
    target_notional: float | None = None
    pricing_date: Date | None = None
    vendor: MarketDataVendor | None = None
    weighting_strategy: PositionSetWeightingStrategy | None = None
    reweight: bool | None = False
    asset_overwrite_data_set_id: str | None = None
    name: str | None = name_field()


@gs_dataclass
class CustomBasketsRiskScheduleInputs(Base):
    risk_models: tuple[CustomBasketRiskParams, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class GIRDomain(Base):
    document_links: tuple[Link, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class ISelectConstituentColumn(Base):
    id_: str | None = renamed('id')
    field_: str | None = renamed('field')
    name: str | None = None
    aggregator_string: str | None = None
    class_: str | None = renamed('class')
    filter_: str | None = renamed('filter')
    formatter_string: str | None = None
    ID: int | None = renamed('ID')
    max_width: int | None = None
    min_width: int | None = None
    precision: int | None = None
    sortable: int | None = None
    tooltip: str | None = None


@gs_dataclass
class IndicesPositionSet(Base):
    positions: tuple[IndicesPositionInput, ...] | None = None
    position_date: Date | None = None
    name: str | None = name_field()


@gs_dataclass
class CryptoBasketCreateInputs(IndicesConstructRequestTypes):
    ticker: str | None = None
    name: str | None = None
    position_set: tuple[PositionPriceInput, ...] | None = None
    asset_class: AssetClass | None = 'Digital Asset'
    parameters: CryptoBasketParameters | None = None
    description: str | None = None


@gs_dataclass
class CryptoBasketRebalanceInputs(IndicesRebalanceInputTypes):
    asset_class: AssetClass | None = 'Digital Asset'
    position_set: tuple[PositionPriceInput, ...] | None = None
    parameters: CryptoBasketParameters | None = None
    name: str | None = name_field()


@gs_dataclass
class CustomBasketsBackcastInputs(Base):
    position_set: tuple[IndicesPositionSet, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class DynamicConstructionResponse(IndicesConstructResponseTypes):
    action: Any | None = None
    columns: tuple[ISelectConstituentColumn | None, ...] | None = None
    constituent_validations: tuple | None = None
    date_validation_status: str | None = None
    types: tuple | None = None
    date_validations: tuple | None = None
    new_parameters: tuple[ISelectNewParameter | None, ...] | None = None
    index_type: str | None = None
    index_parameter_definitions: tuple | None = None
    index_metadata: tuple | None = None
    index_parameters: tuple | None = None
    index_parameter_validation: tuple | None = None
    status: Any | None = None
    valid: int | None = None
    validation_messages: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class ISelectRebalance(Base):
    new_weights: tuple[ISelectNewWeight, ...] | None = None
    rebalance_date: str | None = None
    observation_date: str | None = None
    new_parameters: tuple[ISelectNewParameter, ...] | None = None
    index_parameters: tuple[ISelectIndexParameters, ...] | None = None
    waiver_requested: bool | None = None
    unwind_missing_constituents: bool | None = True
    name: str | None = name_field()


@gs_dataclass
class ISelectResponse(Base):
    action: ISelectActionType | None = renamed('Action')
    action_comment: str | None = renamed('ActionComment')
    asset_name: str | None = None
    asset_short_name: str | None = None
    available_action_confirms: tuple[tuple[str | None, ...] | None, ...] | None = None
    available_actions: tuple[DictLike | ISelectActionType | None, ...] | None = None
    available_rebalance_dates: tuple[str | None, ...] | None = None
    constituent_validations: tuple | None = None
    date_validation_status: str | None = None
    date_validations: tuple | None = None
    entry_mode: str | None = None
    entry_type: str | None = None
    internal_rebalance: int | None = None
    index_parameter_definitions: tuple | None = None
    index_parameters: tuple | None = None
    index_parameter_validation: tuple | None = None
    new_units: tuple[ISelectNewUnit | None, ...] | None = None
    new_weights: tuple[ISelectNewWeight | None, ...] | None = None
    notification_date: str | None = None
    rebalance_date: str | None = None
    rebalance_determination_date: str | None = None
    rebalance_info: tuple[str | None, ...] | None = None
    reb_determination_index_level: float | None = None
    request_counter: int | None = None
    series: ISelectSeries | None = None
    status: Any | None = None
    submission_data: tuple | None = None
    submission_data_columns: tuple[ISelectConstituentColumn | None, ...] | None = None
    submission_id: str | None = None
    submission_text: str | None = None
    valid: int | None = None
    validation_messages: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class IndicesDynamicConstructInputs(IndicesConstructRequestTypes):
    index_type: str | None = None
    new_parameters: tuple[ISelectNewParameter, ...] | None = None
    index_parameters: tuple[ISelectIndexParameters, ...] | None = None
    index_metadata: tuple[ISelectIndexParameters, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class PublishParameters(Base):
    publish_to_bloomberg: bool | None = False
    include_price_history: bool | None = False
    publish_to_reuters: bool | None = False
    publish_to_factset: bool | None = False
    is_silent_update: bool | None = False
    historical_methodology: EqBasketHistoryMethodology | None = None
    backtest_parameters: EqBasketBacktestParameters | None = None
    bloomberg_publish_parameters: BloombergPublishParameters | None = None
    name: str | None = name_field()


@gs_dataclass
class CreditCustomBasketCreateInputs(IndicesConstructRequestTypes):
    ticker: str | None = None
    name: str | None = None
    pricing_parameters: CreditCustomBasketPricingParameters | None = None
    position_set: tuple[PositionPriceInput, ...] | None = None
    return_type: IndexCalculationType | None = 'Price Return'
    styles: tuple[str, ...] | None = None
    asset_class: AssetClass | None = 'Credit'
    description: str | None = None
    related_content: GIRDomain | None = None
    portfolio_id: str | None = None
    publish_parameters: PublishParameters | None = None
    index_notes: str | None = None
    flagship: bool | None = False
    on_behalf_of: str | None = None
    clone_parent_id: str | None = None
    hedge_id: str | None = None
    credit_basket_type: CreditBasketType | None = None
    publicly_visible: bool | None = None


@gs_dataclass
class CreditCustomBasketEditInputs(Base):
    name: str | None = None
    description: str | None = None
    publish_parameters: PublishParameters | None = None
    pricing_parameters: CreditCustomBasketPricingParameters | None = None
    flagship: bool | None = False
    on_behalf_of: str | None = None
    styles: tuple[str, ...] | None = None
    asset_class: AssetClass | None = 'Credit'
    related_content: GIRDomain | None = None
    portfolio_id: str | None = None
    return_type: IndexCalculationType | None = 'Price Return'
    position_set: tuple[PositionPriceInput, ...] | None = None
    index_notes: str | None = None
    clone_parent_id: str | None = None
    publicly_visible: bool | None = None


@gs_dataclass
class CreditCustomBasketRebalanceInputs(IndicesRebalanceInputTypes):
    asset_class: AssetClass | None = 'Credit'
    position_set: tuple[PositionPriceInput, ...] | None = None
    publish_parameters: PublishParameters | None = None
    pricing_parameters: CreditCustomBasketPricingParameters | None = None
    portfolio_id: str | None = None
    hedge_id: str | None = None
    save_as_draft: bool | None = False
    credit_basket_type: CreditBasketType | None = None
    name: str | None = name_field()


@gs_dataclass
class IndicesBackcastInputs(Base):
    parameters: CustomBasketsBackcastInputs | None = None
    name: str | None = name_field()


@gs_dataclass
class CustomBasketsCreateInputs(IndicesConstructRequestTypes):
    ticker: str | None = None
    name: str | None = None
    pricing_parameters: CustomBasketsPricingParameters | None = None
    position_set: tuple[PositionPriceInput, ...] | None = None
    return_type: str | None = None
    asset_class: AssetClass | None = 'Equity'
    description: str | None = None
    styles: tuple[str, ...] | None = None
    related_content: GIRDomain | None = None
    portfolio_id: str | None = None
    hedge_id: str | None = None
    clone_parent_id: str | None = None
    cash_reinvestment_treatment: CashReinvestmentTreatment | None = None
    publish_parameters: PublishParameters | None = None
    index_notes: str | None = None
    flagship: bool | None = None
    on_behalf_of: str | None = None
    allow_limited_access_assets: bool | None = False
    allow_ca_restricted_assets: bool | None = renamed('allowCARestrictedAssets', default=False)
    vendor: str | None = None
    default_backcast: bool | None = True
    action_date: Date | None = None
    preferred_risk_model: str | None = None
    rebalance_calendar: EqBasketRebalanceCalendar | None = None
    benchmark: str | None = None


@gs_dataclass
class CustomBasketsEditInputs(Base):
    asset_class: AssetClass | None = 'Equity'
    name: str | None = None
    description: str | None = None
    styles: tuple[str, ...] | None = None
    related_content: GIRDomain | None = None
    publish_parameters: PublishParameters | None = None
    index_notes: str | None = None
    index_not_trading_reasons: IndexNotTradingReasons | None = None
    flagship: bool | None = None
    clone_parent_id: str | None = None
    hedge_id: str | None = None
    portfolio_id: str | None = None
    vendor: str | None = None
    action_date: Date | None = None
    preferred_risk_model: str | None = None
    rebalance_calendar: EqBasketRebalanceCalendar | None = None
    benchmark: str | None = None
    on_behalf_of: str | None = None
    cash_reinvestment_treatment: CashReinvestmentTreatment | None = None


@gs_dataclass
class CustomBasketsRebalanceInputs(Base):
    asset_class: AssetClass | None = 'Equity'
    position_set: tuple[PositionPriceInput, ...] | None = None
    publish_parameters: PublishParameters | None = None
    pricing_parameters: CustomBasketsPricingParameters | None = None
    allow_limited_access_assets: bool | None = False
    allow_ca_restricted_assets: bool | None = renamed('allowCARestrictedAssets', default=False)
    allow_system_approval: bool | None = False
    clone_parent_id: str | None = None
    hedge_id: str | None = None
    portfolio_id: str | None = None
    save_as_draft: bool | None = False
    allow_in_position_rebalance: bool | None = False
    action_date: Date | None = None
    preferred_risk_model: str | None = None
    rebalance_calendar: EqBasketRebalanceCalendar | None = None
    benchmark: str | None = None
    on_behalf_of: str | None = None
    cash_reinvestment_treatment: CashReinvestmentTreatment | None = None
    name: str | None = name_field()


@gs_dataclass
class IndicesEditInputTypes(Base):
    parameters: CreditCustomBasketEditInputs | CustomBasketsEditInputs | None = None
    name: str | None = name_field()


@gs_dataclass
class IndicesRebalanceInputs(IndicesRebalanceInputTypes):
    parameters: CustomBasketsRebalanceInputs | ISelectRebalance | None = None
    name: str | None = name_field()


@gs_dataclass
class ApprovalCustomBasketResponse(Base):
    id_: str | None = renamed('id')
    positions_to_rebalance: PositionSet | None = None
    entitlements: Entitlements | None = None
    status: ApprovalStatus | None = None
    parent_id: str | None = None
    created_by_id: str | None = None
    created_time: DateTime | None = None
    approved_by_id: str | None = None
    approved_time: DateTime | None = None
    submitted_by_id: str | None = None
    submitted_time: DateTime | None = None
    last_updated_time: DateTime | None = None
    comments: tuple[ApprovalComment | None, ...] | None = None
    notifyees: tuple[str | None, ...] | None = None
    action_type: Any | None = None
    name: str | None = name_field()
