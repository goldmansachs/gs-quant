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
from gs_quant.base import Base, EnumBase, HashableMap, gs_dataclass, name_field, renamed
from gs_quant.json_convertors import Date, DateTime


class FactorIdentifierType(EnumBase, Enum):    
    
    """How to identify factors in the results. Applies to factor exposure and factor
       portfolios data"""

    Factor_Name = 'Factor Name'
    Factor_Id = 'Factor Id'
    Matrix_Order = 'Matrix Order'    


class RiskModelCoverage(EnumBase, Enum):    
    
    """Allowed risk model coverages"""

    Country = 'Country'
    Global = 'Global'
    Market_Type = 'Market Type'
    Region = 'Region'    


class RiskModelDataMeasure(EnumBase, Enum):    
    
    """A list of the different risk model data measures to choose from."""

    Asset_Universe = 'Asset Universe'
    Historical_Beta = 'Historical Beta'
    Total_Risk = 'Total Risk'
    Specific_Risk = 'Specific Risk'
    Specific_Return = 'Specific Return'
    Daily_Return = 'Daily Return'
    Estimation_Universe_Weight = 'Estimation Universe Weight'
    Residual_Variance = 'Residual Variance'
    Predicted_Beta = 'Predicted Beta'
    Global_Predicted_Beta = 'Global Predicted Beta'
    Universe_Factor_Exposure = 'Universe Factor Exposure'
    R_Squared = 'R Squared'
    Fair_Value_Gap_Percent = 'Fair Value Gap Percent'
    Fair_Value_Gap_Standard_Deviation = 'Fair Value Gap Standard Deviation'
    Factor_Id = 'Factor Id'
    Factor_Name = 'Factor Name'
    Factor_Category_Id = 'Factor Category Id'
    Factor_Category = 'Factor Category'
    Factor_Return = 'Factor Return'
    Factor_Standard_Deviation = 'Factor Standard Deviation'
    Factor_Z_Score = 'Factor Z Score'
    Factor_Volatility = 'Factor Volatility'
    Covariance_Matrix = 'Covariance Matrix'
    Issuer_Specific_Covariance = 'Issuer Specific Covariance'
    Factor_Portfolios = 'Factor Portfolios'
    Bid_Ask_Spread = 'Bid Ask Spread'
    Bid_Ask_Spread_30d = 'Bid Ask Spread 30d'
    Bid_Ask_Spread_60d = 'Bid Ask Spread 60d'
    Bid_Ask_Spread_90d = 'Bid Ask Spread 90d'
    Trading_Volume = 'Trading Volume'
    Trading_Volume_30d = 'Trading Volume 30d'
    Trading_Volume_60d = 'Trading Volume 60d'
    Trading_Volume_90d = 'Trading Volume 90d'
    Traded_Value_30d = 'Traded Value 30d'
    Composite_Volume = 'Composite Volume'
    Composite_Volume_30d = 'Composite Volume 30d'
    Composite_Volume_60d = 'Composite Volume 60d'
    Composite_Volume_90d = 'Composite Volume 90d'
    Composite_Value_30d = 'Composite Value 30d'
    Issuer_Market_Cap = 'Issuer Market Cap'
    Price = 'Price'
    Model_Price = 'Model Price'
    Capitalization = 'Capitalization'
    Currency = 'Currency'
    Unadjusted_Specific_Risk = 'Unadjusted Specific Risk'
    Dividend_Yield = 'Dividend Yield'
    Pre_VRA_Covariance_Matrix = 'Pre VRA Covariance Matrix'
    Unadjusted_Covariance_Matrix = 'Unadjusted Covariance Matrix'
    Risk_Free_Rate = 'Risk Free Rate'
    Currency_Exchange_Rate = 'Currency Exchange Rate'
    Factor_Mean = 'Factor Mean'
    Factor_Cross_Sectional_Standard_Deviation = 'Factor Cross Sectional Standard Deviation'
    Factor_Cross_Sectional_Mean = 'Factor Cross Sectional Mean'    


class RiskModelEventType(EnumBase, Enum):    
    
    """Event type for risk model class."""

    Risk_Model = 'Risk Model'
    Risk_Model_PFP_Data = 'Risk Model PFP Data'
    Risk_Model_ISC_Data = 'Risk Model ISC Data'
    Risk_Model_AWS = 'Risk Model AWS'
    Risk_Model_PFP_Data_AWS = 'Risk Model PFP Data AWS'
    Risk_Model_ISC_Data_AWS = 'Risk Model ISC Data AWS'
    Risk_Model_Rates_AWS = 'Risk Model Rates AWS'
    Risk_Model_Asset_Patch = 'Risk Model Asset Patch'
    Risk_Model_Asset_Patch_AWS = 'Risk Model Asset Patch AWS'    


class RiskModelLogicalDb(EnumBase, Enum):    
    
    QSAR_AX_NYC = 'QSAR_AX_NYC'
    STUDIO_DAILY = 'STUDIO_DAILY'    


class RiskModelTerm(EnumBase, Enum):    
    
    """Allowed risk model terms"""

    Trading = 'Trading'
    Daily = 'Daily'
    Short = 'Short'
    Medium = 'Medium'
    Long = 'Long'    


class RiskModelUniverseIdentifier(EnumBase, Enum):    
    
    """The identifier which the risk model is uploaded by."""

    sedol = 'sedol'
    bcid = 'bcid'
    cusip = 'cusip'
    gsid = 'gsid'
    isin = 'isin'
    ric = 'ric'
    bbid = 'bbid'    


class RiskModelUniverseIdentifierRequest(EnumBase, Enum):    
    
    """The identifier which the risk model is queried by."""

    gsid = 'gsid'
    bbid = 'bbid'
    bcid = 'bcid'
    cusip = 'cusip'
    sedol = 'sedol'
    ric = 'ric'
    ticker = 'ticker'
    primeId = 'primeId'
    isin = 'isin'
    barraId = 'barraId'
    axiomaId = 'axiomaId'
    assetId = 'assetId'
    secMasterId = 'secMasterId'    


@gs_dataclass
class Factor(Base):
    identifier: str | None = None
    type_: str | None = renamed('type')
    description: str | None = None
    glossary_description: str | None = None
    tooltip: str | None = None
    created_by_id: str | None = None
    created_time: DateTime | None = None
    last_updated_by_id: str | None = None
    last_updated_time: DateTime | None = None
    name: str | None = name_field()


@gs_dataclass
class RiskModelCalendar(Base):
    business_dates: tuple[Date | None, ...] | None = None
    created_by_id: str | None = None
    created_time: DateTime | None = None
    last_updated_by_id: str | None = None
    last_updated_time: DateTime | None = None
    name: str | None = name_field()


@gs_dataclass
class RiskModelCurrencyRatesData(Base):
    currency: tuple[str | None, ...] | None = None
    exchange_rate: tuple[float | None, ...] | None = None
    risk_free_rate: tuple[float | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class RiskModelFactorData(Base):
    factor_id: str | None = None
    factor_name: str | None = None
    factor_category_id: str | None = None
    factor_category: str | None = None
    factor_return: float | None = None
    factor_standard_deviation: float | None = None
    factor_cross_sectional_standard_deviation: float | None = None
    factor_mean: float | None = None
    factor_cross_sectional_mean: float | None = None
    factor_z_score: float | None = None
    name: str | None = name_field()


RiskModelFactorExposure = HashableMap[str, float]


@gs_dataclass
class RiskModelFactorPortfolio(Base):
    factor_id: str | None = None
    weights: tuple[float | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class RiskModelIssuerSpecificCovarianceData(Base):
    universe_id1: tuple[str | None, ...] | None = None
    universe_id2: tuple[str | None, ...] | None = None
    covariance: tuple[float | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class RiskModelAssetData(Base):
    universe: tuple[str | None, ...] | None = None
    specific_risk: tuple[float | None, ...] | None = None
    factor_exposure: tuple[RiskModelFactorExposure | None, ...] | None = None
    unadjusted_specific_risk: tuple[float | None, ...] | None = None
    specific_return: tuple[float | None, ...] | None = None
    daily_return: tuple[float | None, ...] | None = None
    estimation_universe_weight: tuple[float | None, ...] | None = None
    residual_variance: tuple[float | None, ...] | None = None
    historical_beta: tuple[float | None, ...] | None = None
    predicted_beta: tuple[float | None, ...] | None = None
    global_predicted_beta: tuple[float | None, ...] | None = None
    total_risk: tuple[float | None, ...] | None = None
    bid_ask_spread: tuple[float | None, ...] | None = None
    bid_ask_spread30d: tuple[float | None, ...] | None = None
    bid_ask_spread60d: tuple[float | None, ...] | None = None
    bid_ask_spread90d: tuple[float | None, ...] | None = None
    trading_volume: tuple[float | None, ...] | None = None
    trading_volume30d: tuple[float | None, ...] | None = None
    trading_volume60d: tuple[float | None, ...] | None = None
    trading_volume90d: tuple[float | None, ...] | None = None
    traded_value30d: tuple[float | None, ...] | None = None
    composite_volume: tuple[float | None, ...] | None = None
    composite_volume30d: tuple[float | None, ...] | None = None
    composite_volume60d: tuple[float | None, ...] | None = None
    composite_volume90d: tuple[float | None, ...] | None = None
    composite_value30d: tuple[float | None, ...] | None = None
    issuer_market_cap: tuple[float | None, ...] | None = None
    price: tuple[float | None, ...] | None = None
    capitalization: tuple[float | None, ...] | None = None
    currency: tuple[Currency | None, ...] | None = None
    dividend_yield: tuple[float | None, ...] | None = None
    r_squared: tuple[float | None, ...] | None = None
    fair_value_gap_percent: tuple[float | None, ...] | None = None
    fair_value_gap_standard_deviation: tuple[float | None, ...] | None = None
    model_price: tuple[float | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class RiskModelCoverageRequest(Base):
    asset_ids: tuple[str, ...] | None = None
    portfolio_id: str | None = None
    as_of_date: Date | None = None
    sort_by_term: RiskModelTerm | None = None
    vendor: str | None = None
    name: str | None = name_field()


@gs_dataclass
class RiskModelDataAssetsRequest(Base):
    identifier: RiskModelUniverseIdentifierRequest | None = None
    universe: tuple[str, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class RiskModelFactorPortfoliosData(Base):
    universe: tuple[str | None, ...] | None = None
    portfolio: tuple[RiskModelFactorPortfolio | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class RiskModel(Base):
    coverage: RiskModelCoverage | None = None
    id_: str | None = renamed('id')
    name: str | None = None
    term: RiskModelTerm | None = None
    universe_identifier: RiskModelUniverseIdentifier | None = None
    vendor: str | None = None
    version: float | None = None
    type_: RiskModelType | None = renamed('type')
    created_by_id: str | None = None
    created_time: DateTime | None = None
    description: str | None = None
    entitlements: Entitlements | None = None
    last_updated_by_id: str | None = None
    last_updated_time: DateTime | None = None
    expected_update_time: str | None = None
    owner_id: str | None = None
    universe_size: float | None = None
    tags: tuple[str | None, ...] | None = None


@gs_dataclass
class RiskModelData(Base):
    date: Date | None = None
    asset_data: RiskModelAssetData | None = None
    factor_data: tuple[RiskModelFactorData | None, ...] | None = None
    covariance_matrix: tuple[tuple[float | None, ...] | None, ...] | None = None
    pre_vra_covariance_matrix: tuple[tuple[float | None, ...] | None, ...] | None = renamed('preVRACovarianceMatrix')
    unadjusted_covariance_matrix: tuple[tuple[float | None, ...] | None, ...] | None = None
    currency_rates_data: RiskModelCurrencyRatesData | None = None
    issuer_specific_covariance: RiskModelIssuerSpecificCovarianceData | None = None
    factor_portfolios: RiskModelFactorPortfoliosData | None = None
    name: str | None = name_field()


@gs_dataclass
class RiskModelDataRequest(Base):
    start_date: Date | None = None
    end_date: Date | None = None
    measures: tuple[RiskModelDataMeasure, ...] | None = None
    assets: RiskModelDataAssetsRequest | None = None
    factors: tuple[str, ...] | None = None
    limit_factors: bool | None = True
    base_currency_factor: str | None = None
    factor_identifier_type: FactorIdentifierType | None = FactorIdentifierType.Factor_Id
    format_: Format | None = renamed('format', default=Format.Json)
    name: str | None = name_field()


@gs_dataclass
class RiskModelDataResponse(Base):
    results: tuple[RiskModelData | None, ...] | None = None
    total_results: int | None = None
    missing_dates: tuple[Date | None, ...] | None = None
    name: str | None = name_field()
