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

from gs_quant.base import (
    AnyMarket,
    Base,
    DictLike,
    EnumBase,
    HashableMap,
    InstrumentBase,
    MarketDataScenario,
    Polymorphic,
    Priceable,
    RiskMeasureParameter,
    Scenario,
    gs_dataclass,
    name_field,
    renamed,
    static,
)
from gs_quant.json_convertors import Date, DateOrDateTime, DateOrTenor, DateTime, FloatOrStr


class AccrualConvention(EnumBase, Enum):    
    
    Adjusted = 'Adjusted'
    Unadjusted = 'Unadjusted'    


class AccumOrDecum(EnumBase, Enum):    
    
    Accum = 'Accum'
    Decum = 'Decum'
    Non_Standard = 'Non-Standard'    


class AccumulatorType(EnumBase, Enum):    
    
    Terminating = 'Terminating'
    Non_Terminating = 'Non-Terminating'    


class AggregationLevel(EnumBase, Enum):    
    
    """Aggregation Level"""

    Type = 'Type'
    Asset = 'Asset'
    Class = 'Class'
    Point = 'Point'    


class AssetClass(EnumBase, Enum):    
    
    """Asset classification of security. Assets are classified into broad groups which
       exhibit similar characteristics and behave in a consistent way under
       different market conditions"""

    Cash = 'Cash'
    Commod = 'Commod'
    Credit = 'Credit'
    Cross_Asset = 'Cross Asset'
    Digital_Asset = 'Digital Asset'
    Debt = 'Debt'
    Econ = 'Econ'
    Equity = 'Equity'
    Fund = 'Fund'
    FX = 'FX'
    ListedDerivative = 'ListedDerivative'
    Mortgage = 'Mortgage'
    Rates = 'Rates'
    Repo = 'Repo'
    Loan = 'Loan'
    Social = 'Social'
    Cryptocurrency = 'Cryptocurrency'    


class AssetStatsPeriod(EnumBase, Enum):    
    
    """The period used to produce date range."""

    _1y = '1y'
    _3y = '3y'
    _5y = '5y'
    _10y = '10y'    


class AssetStatsType(EnumBase, Enum):    
    
    """Is it rolling, none etc."""

    Rolling = 'Rolling'
    Calendar = 'Calendar'
    YTD = 'YTD'    


class AssetType(EnumBase, Enum):    
    
    """Asset type differentiates the product categorization or contract type"""

    Access = 'Access'
    Accumulator = 'Accumulator'
    AccumulatorScheduleLeg = 'AccumulatorScheduleLeg'
    AssetSwapFxdFlt = 'AssetSwapFxdFlt'
    AssetSwapFxdFxd = 'AssetSwapFxdFxd'
    Any = 'Any'
    AsianOption = 'AsianOption'
    Autoroll = 'Autoroll'
    AveragePriceOption = 'AveragePriceOption'
    Barrier = 'Barrier'
    Basis = 'Basis'
    BasisSwap = 'BasisSwap'
    Benchmark = 'Benchmark'
    Benchmark_Rate = 'Benchmark Rate'
    Binary = 'Binary'
    BinaryDoubleKnockout = 'BinaryDoubleKnockout'
    Bond = 'Bond'
    Bond_Forward = 'Bond Forward'
    BondFuture = 'BondFuture'
    BondFutureOption = 'BondFutureOption'
    BondOption = 'BondOption'
    Calendar_Spread = 'Calendar Spread'
    Cap = 'Cap'
    CapOrFloor = 'CapOrFloor'
    Cash = 'Cash'
    Certificate = 'Certificate'
    CD = 'CD'
    Cliquet = 'Cliquet'
    CMSOption = 'CMSOption'
    CMSOptionStrip = 'CMSOptionStrip'
    CMSSpreadOption = 'CMSSpreadOption'
    CMSSpreadOptionStrip = 'CMSSpreadOptionStrip'
    Coin = 'Coin'
    Commodity = 'Commodity'
    CommodityReferencePrice = 'CommodityReferencePrice'
    CommodVarianceSwap = 'CommodVarianceSwap'
    CommodityPowerNode = 'CommodityPowerNode'
    CommodityPowerAggregatedNodes = 'CommodityPowerAggregatedNodes'
    CommodityEUNaturalGasHub = 'CommodityEUNaturalGasHub'
    CommodityNaturalGasHub = 'CommodityNaturalGasHub'
    Company = 'Company'
    ContractDivOption = 'ContractDivOption'
    Convertible = 'Convertible'
    CorrelationSwap = 'CorrelationSwap'
    CorrelationSwapLeg = 'CorrelationSwapLeg'
    Credit_Basket = 'Credit Basket'
    Cross = 'Cross'
    CSL = 'CSL'
    Currency = 'Currency'
    Custom_Basket = 'Custom Basket'
    Cryptocurrency = 'Cryptocurrency'
    Default_Swap = 'Default Swap'
    Digital = 'Digital'
    DiscreteLock = 'DiscreteLock'
    DoubleKnockout = 'DoubleKnockout'
    DoubleTouch = 'DoubleTouch'
    DualDoubleKnockout = 'DualDoubleKnockout'
    DualDoubleKnockoutLeg = 'DualDoubleKnockoutLeg'
    Economic = 'Economic'
    Endowment = 'Endowment'
    Equity_Basket = 'Equity Basket'
    EuropeanKnockout = 'EuropeanKnockout'
    ETF = 'ETF'
    ETN = 'ETN'
    Event = 'Event'
    FRA = 'FRA'
    FixedLeg = 'FixedLeg'
    Fixing = 'Fixing'
    FloatLeg = 'FloatLeg'
    Floor = 'Floor'
    Forward = 'Forward'
    ForwardVarianceSwap = 'ForwardVarianceSwap'
    ForwardVolatilityAgreement = 'ForwardVolatilityAgreement'
    Fund = 'Fund'
    Future = 'Future'
    FutureContract = 'FutureContract'
    FutureMarket = 'FutureMarket'
    FutureOption = 'FutureOption'
    FutureStrategy = 'FutureStrategy'
    FXForward = 'FXForward'
    Hedge_Fund = 'Hedge Fund'
    Index = 'Index'
    IndexOption = 'IndexOption'
    IndexSwap = 'IndexSwap'
    InflationSwap = 'InflationSwap'
    Inter_Commodity_Spread = 'Inter-Commodity Spread'
    InvoiceSpread = 'InvoiceSpread'
    Knockout = 'Knockout'
    ListedOption = 'ListedOption'
    ListedOptionPeriod = 'ListedOptionPeriod'
    ListedSwap = 'ListedSwap'
    ListedSwapPeriod = 'ListedSwapPeriod'
    LockedLadder = 'LockedLadder'
    MacroBasket = 'MacroBasket'
    Market_Location = 'Market Location'
    MLF = 'MLF'
    Multi_Asset_Allocation = 'Multi-Asset Allocation'
    MultiCrossBinary = 'MultiCrossBinary'
    MultiCrossBinaryLeg = 'MultiCrossBinaryLeg'
    MultiCrossDoubleBinary = 'MultiCrossDoubleBinary'
    MultiCrossDoubleBinaryLeg = 'MultiCrossDoubleBinaryLeg'
    MultiCrossDoubleTouch = 'MultiCrossDoubleTouch'
    MultiCrossDoubleTouchLeg = 'MultiCrossDoubleTouchLeg'
    Mutual_Fund = 'Mutual Fund'
    Native_Asset = 'Native Asset'
    Note = 'Note'
    OneTouch = 'OneTouch'
    Option = 'Option'
    OptionLeg = 'OptionLeg'
    OptionPeriod = 'OptionPeriod'
    OptionStrategy = 'OptionStrategy'
    Peer_Group = 'Peer Group'
    Pension_Fund = 'Pension Fund'
    Pivot = 'Pivot'
    PivotScheduleLeg = 'PivotScheduleLeg'
    Preferred_Stock = 'Preferred Stock'
    Physical = 'Physical'
    Precious_Metal = 'Precious Metal'
    Precious_Metal_Swap = 'Precious Metal Swap'
    Precious_Metal_RFQ = 'Precious Metal RFQ'
    QuantoOption = 'QuantoOption'
    Reference_Entity = 'Reference Entity'
    Research_Basket = 'Research Basket'
    Rate = 'Rate'
    Risk_Premia = 'Risk Premia'
    Roll = 'Roll'
    Securities_Lending_Loan = 'Securities Lending Loan'
    Share_Class = 'Share Class'
    Single_Stock = 'Single Stock'
    ShiftingBermForward = 'ShiftingBermForward'
    Swap = 'Swap'
    SwapData = 'SwapData'
    SwapLeg = 'SwapLeg'
    SwapLPeriod = 'SwapLPeriod'
    SwapPeriod = 'SwapPeriod'
    SwapStrategy = 'SwapStrategy'
    Swaption = 'Swaption'
    Synthetic = 'Synthetic'
    SyntheticDateInfo = 'SyntheticDateInfo'
    Systematic_Hedging = 'Systematic Hedging'
    TBA = 'TBA'
    Tarf = 'Tarf'
    TarfScheduleLeg = 'TarfScheduleLeg'
    Token = 'Token'
    VarianceSwap = 'VarianceSwap'
    VolatilityKnockout = 'VolatilityKnockout'
    VolatilitySwap = 'VolatilitySwap'
    VolVarSwap = 'VolVarSwap'
    WeatherIndex = 'WeatherIndex'
    WindowDoubleKnockout = 'WindowDoubleKnockout'
    WindowKnockout = 'WindowKnockout'
    WorstOf = 'WorstOf'
    WorstOfLeg = 'WorstOfLeg'
    WorstOfKO = 'WorstOfKO'
    WorstOfKOLeg = 'WorstOfKOLeg'
    XccySwap = 'XccySwap'
    XccySwapFixFix = 'XccySwapFixFix'
    XccySwapFixFlt = 'XccySwapFixFlt'
    XccySwapMTM = 'XccySwapMTM'
    SyntheticOETTerms = 'SyntheticOETTerms'
    SyntheticSchedule = 'SyntheticSchedule'
    SyntheticLeg = 'SyntheticLeg'
    NDFSwap = 'NDFSwap'
    NonDeliverableForward = 'NonDeliverableForward'
    PhysicalForwardSeries = 'PhysicalForwardSeries'    


class AswType(EnumBase, Enum):    
    
    """Asset Swap Type"""

    Par = 'Par'
    Proceeds = 'Proceeds'    


class AvailableUnitTypes(EnumBase, Enum):    
    
    """Enum listing supported unit types"""

    percentage = 'percentage'
    percentageWithSymbol = 'percentageWithSymbol'
    bps = 'bps'
    bp = 'bp'
    x = 'x'    


class BasketAction(EnumBase, Enum):    
    
    """Indicates what was the action taken on basket - create/edit/rebalance"""

    Create = 'Create'
    Edit = 'Edit'
    Rebalance = 'Rebalance'    


class BasketValuationSource(EnumBase, Enum):    
    
    """The source of basket pricing"""

    GS = 'GS'
    BVAL = 'BVAL'
    CBBT = 'CBBT'    


class BestWorst(EnumBase, Enum):    
    
    Best = 'Best'
    Worst = 'Worst'    


class BondStrikeType(EnumBase, Enum):    
    
    """The type of the bond strike - price, yield etc"""

    Price = 'Price'
    Yield = 'Yield'    


class BusinessDayConvention(EnumBase, Enum):    
    
    """Business Day Convention"""

    Following = 'Following'
    Modified_Following = 'Modified Following'
    Previous = 'Previous'
    Unadjusted = 'Unadjusted'    


class BuySell(EnumBase, Enum):    
    
    """Buy or Sell side of contract"""

    Buy = 'Buy'
    Sell = 'Sell'    


class CDOptionType(EnumBase, Enum):    
    
    """Credit Option Type"""

    Call = 'Call'
    Put = 'Put'
    Straddle = 'Straddle'
    Payer = 'Payer'
    Receiver = 'Receiver'
    Digital_Call = 'Digital Call'
    Digital_Put = 'Digital Put'    


class CapOrFloor(EnumBase, Enum):    
    
    Cap = 'Cap'
    Floor = 'Floor'
    Straddle = 'Straddle'    


class CashReinvestmentTreatmentType(EnumBase, Enum):    
    
    """Cash reinvestment treatment for cash acquisitions and dividends."""

    Reinvest_At_Open = 'Reinvest At Open'
    Add_To_Index = 'Add To Index'    


class CommodMeanRule(EnumBase, Enum):    
    
    """Commodity mean rule"""

    Do_Not_Remove = 'Do Not Remove'
    Remove_Calculated = 'Remove Calculated'
    Remove_Fixed = 'Remove Fixed'    


class CommodUnit(EnumBase, Enum):    
    
    """A coding scheme value to identify the unit of measure (e.g. Therms) in which the
       undelryer is denominated."""

    Lot = 'Lot'
    MegaWattHour = 'MegaWattHour'
    Metric_Ton = 'Metric Ton'
    Million_British_Thermal_Units = 'Million British Thermal Units'
    Oil_Barrel = 'Oil Barrel'
    Troy_Pound = 'Troy Pound'
    US_Gallon = 'US Gallon'    


class CommoditySector(EnumBase, Enum):    
    
    """The sector of the commodity"""

    Base_metals = 'Base metals'
    Precious_metals = 'Precious metals'
    Energy = 'Energy'
    Agriculturals = 'Agriculturals'
    Power = 'Power'    


class CountryCode(EnumBase, Enum):    
    
    """ISO Country code"""

    AU = 'AU'
    CX = 'CX'
    CC = 'CC'
    HM = 'HM'
    NF = 'NF'
    NZ = 'NZ'
    CK = 'CK'
    NU = 'NU'
    TK = 'TK'
    JP = 'JP'
    JN = 'JN'
    EU = 'EU'
    ER = 'ER'
    EZ = 'EZ'
    AT = 'AT'
    BE = 'BE'
    FI = 'FI'
    FR = 'FR'
    GF = 'GF'
    PF = 'PF'
    TF = 'TF'
    GP = 'GP'
    MQ = 'MQ'
    YT = 'YT'
    NC = 'NC'
    RE = 'RE'
    SH = 'SH'
    PM = 'PM'
    WF = 'WF'
    DE = 'DE'
    GE = 'GE'
    GR = 'GR'
    IE = 'IE'
    IT = 'IT'
    LU = 'LU'
    NL = 'NL'
    AW = 'AW'
    AN = 'AN'
    PT = 'PT'
    ES = 'ES'
    BY = 'BY'
    CH = 'CH'
    SE = 'SE'
    SW = 'SW'
    DK = 'DK'
    FO = 'FO'
    NO = 'NO'
    BV = 'BV'
    SJ = 'SJ'
    LI = 'LI'
    GB = 'GB'
    UK = 'UK'
    AI = 'AI'
    IO = 'IO'
    KY = 'KY'
    FK = 'FK'
    GI = 'GI'
    MS = 'MS'
    PN = 'PN'
    GS = 'GS'
    TC = 'TC'
    VG = 'VG'
    JE = 'JE'
    _02 = '02'
    US = 'US'
    AS = 'AS'
    GU = 'GU'
    MP = 'MP'
    PR = 'PR'
    UM = 'UM'
    VI = 'VI'
    CA = 'CA'
    AR = 'AR'
    BA = 'BA'
    BD = 'BD'
    BG = 'BG'
    BS = 'BS'
    BM = 'BM'
    BO = 'BO'
    BR = 'BR'
    CL = 'CL'
    CN = 'CN'
    CO = 'CO'
    CR = 'CR'
    CZ = 'CZ'
    DO = 'DO'
    EC = 'EC'
    EG = 'EG'
    GA = 'GA'
    GT = 'GT'
    HK = 'HK'
    HR = 'HR'
    HU = 'HU'
    IL = 'IL'
    IM = 'IM'
    IR = 'IR'
    IS = 'IS'
    JO = 'JO'
    KE = 'KE'
    KR = 'KR'
    KZ = 'KZ'
    LB = 'LB'
    LK = 'LK'
    LT = 'LT'
    MA = 'MA'
    MH = 'MH'
    ML = 'ML'
    MO = 'MO'
    MT = 'MT'
    MX = 'MX'
    MY = 'MY'
    NI = 'NI'
    OM = 'OM'
    PA = 'PA'
    PD = 'PD'
    PE = 'PE'
    PH = 'PH'
    PK = 'PK'
    PL = 'PL'
    QA = 'QA'
    RO = 'RO'
    RU = 'RU'
    SA = 'SA'
    SG = 'SG'
    SI = 'SI'
    SK = 'SK'
    SV = 'SV'
    TH = 'TH'
    TN = 'TN'
    TP = 'TP'
    TR = 'TR'
    TW = 'TW'
    UA = 'UA'
    UY = 'UY'
    VE = 'VE'
    VN = 'VN'
    ZA = 'ZA'
    BH = 'BH'
    EE = 'EE'
    GH = 'GH'
    ME = 'ME'
    RS = 'RS'
    ZM = 'ZM'
    ZW = 'ZW'
    TT = 'TT'
    AE = 'AE'
    KW = 'KW'
    BB = 'BB'
    LV = 'LV'
    GG = 'GG'
    CY = 'CY'
    CI = 'CI'
    MU = 'MU'
    PY = 'PY'
    HN = 'HN'
    BZ = 'BZ'
    NA = 'NA'
    FJ = 'FJ'
    BW = 'BW'
    DZ = 'DZ'
    MN = 'MN'
    SN = 'SN'
    TZ = 'TZ'
    AD = 'AD'
    AG = 'AG'
    AL = 'AL'
    AM = 'AM'
    AO = 'AO'
    AZ = 'AZ'
    BF = 'BF'
    BI = 'BI'
    BJ = 'BJ'
    BN = 'BN'
    BT = 'BT'
    CD = 'CD'
    CF = 'CF'
    CG = 'CG'
    CM = 'CM'
    CU = 'CU'
    CV = 'CV'
    CS = 'CS'
    DJ = 'DJ'
    DM = 'DM'
    EH = 'EH'
    ET = 'ET'
    FM = 'FM'
    GD = 'GD'
    GL = 'GL'
    GM = 'GM'
    GN = 'GN'
    GQ = 'GQ'
    GW = 'GW'
    GY = 'GY'
    HT = 'HT'
    ID = 'ID'
    IN = 'IN'
    IQ = 'IQ'
    JM = 'JM'
    KG = 'KG'
    KH = 'KH'
    KI = 'KI'
    KM = 'KM'
    KN = 'KN'
    KP = 'KP'
    LA = 'LA'
    LC = 'LC'
    LR = 'LR'
    LS = 'LS'
    LY = 'LY'
    MC = 'MC'
    MD = 'MD'
    MG = 'MG'
    MK = 'MK'
    MM = 'MM'
    MR = 'MR'
    MV = 'MV'
    MW = 'MW'
    MZ = 'MZ'
    NE = 'NE'
    NG = 'NG'
    NP = 'NP'
    NR = 'NR'
    PG = 'PG'
    PW = 'PW'
    RW = 'RW'
    SB = 'SB'
    SC = 'SC'
    SD = 'SD'
    SL = 'SL'
    SM = 'SM'
    SO = 'SO'
    SR = 'SR'
    ST = 'ST'
    SY = 'SY'
    SZ = 'SZ'
    TD = 'TD'
    TG = 'TG'
    TJ = 'TJ'
    TL = 'TL'
    TM = 'TM'
    TO = 'TO'
    TV = 'TV'
    UG = 'UG'
    UZ = 'UZ'
    VA = 'VA'
    VC = 'VC'
    VU = 'VU'
    WS = 'WS'
    YE = 'YE'    


class CreditBasketType(EnumBase, Enum):    
    
    """Credit basket type with regards to its constituents"""

    Corporate_Bond = 'Corporate Bond'
    CDS = 'CDS'
    Treasury = 'Treasury'
    Mixed = 'Mixed'
    Unknown = 'Unknown'    


class CreditOptionStrikeType(EnumBase, Enum):    
    
    Spread_Adj = 'Spread Adj'
    Delta = 'Delta'    


class CreditOptionType(EnumBase, Enum):    
    
    Payer = 'Payer'
    Receiver = 'Receiver'    


class Currency(EnumBase, Enum):    
    
    """Currency, ISO 4217 currency code or exchange quote modifier (e.g. GBP vs GBp)"""

    _ = ''
    ACU = 'ACU'
    ADP = 'ADP'
    AED = 'AED'
    AFA = 'AFA'
    ALL = 'ALL'
    AMD = 'AMD'
    ANG = 'ANG'
    AOA = 'AOA'
    AOK = 'AOK'
    AON = 'AON'
    ARA = 'ARA'
    ARS = 'ARS'
    ARZ = 'ARZ'
    ATS = 'ATS'
    AUD = 'AUD'
    AUZ = 'AUZ'
    AWG = 'AWG'
    AZM = 'AZM'
    AZN = 'AZN'
    B03 = 'B03'
    BAD = 'BAD'
    BAK = 'BAK'
    BAM = 'BAM'
    BBD = 'BBD'
    BDN = 'BDN'
    BDT = 'BDT'
    BEF = 'BEF'
    BGL = 'BGL'
    BGN = 'BGN'
    BHD = 'BHD'
    BIF = 'BIF'
    BMD = 'BMD'
    BND = 'BND'
    BOB = 'BOB'
    BR6 = 'BR6'
    BRE = 'BRE'
    BRF = 'BRF'
    BRL = 'BRL'
    BRR = 'BRR'
    BSD = 'BSD'
    BTC = 'BTC'
    BTN = 'BTN'
    BTR = 'BTR'
    BWP = 'BWP'
    BYN = 'BYN'
    BYR = 'BYR'
    BZD = 'BZD'
    C23 = 'C23'
    CAC = 'CAC'
    CAD = 'CAD'
    CAZ = 'CAZ'
    CCI = 'CCI'
    CDF = 'CDF'
    CFA = 'CFA'
    CHF = 'CHF'
    CHZ = 'CHZ'
    CLF = 'CLF'
    CLP = 'CLP'
    CLZ = 'CLZ'
    CNH = 'CNH'
    CNO = 'CNO'
    CNY = 'CNY'
    CNZ = 'CNZ'
    COP = 'COP'
    COZ = 'COZ'
    CPB = 'CPB'
    CPI = 'CPI'
    CRC = 'CRC'
    CUP = 'CUP'
    CVE = 'CVE'
    CYP = 'CYP'
    CZH = 'CZH'
    CZK = 'CZK'
    DAX = 'DAX'
    DEM = 'DEM'
    DIJ = 'DIJ'
    DJF = 'DJF'
    DJE = 'DJE'
    DKK = 'DKK'
    DOP = 'DOP'
    DZD = 'DZD'
    E51 = 'E51'
    E52 = 'E52'
    E53 = 'E53'
    E54 = 'E54'
    ECI = 'ECI'
    ECS = 'ECS'
    ECU = 'ECU'
    EEK = 'EEK'
    EF0 = 'EF0'
    EGP = 'EGP'
    ESP = 'ESP'
    ETB = 'ETB'
    ETH = 'ETH'
    EUR = 'EUR'
    EUZ = 'EUZ'
    F06 = 'F06'
    FED = 'FED'
    FIM = 'FIM'
    FJD = 'FJD'
    FKP = 'FKP'
    FRF = 'FRF'
    FT1 = 'FT1'
    GBP = 'GBP'
    GBZ = 'GBZ'
    GEK = 'GEK'
    GEL = 'GEL'
    GHC = 'GHC'
    GHS = 'GHS'
    GHY = 'GHY'
    GIP = 'GIP'
    GLD = 'GLD'
    GLR = 'GLR'
    GMD = 'GMD'
    GNF = 'GNF'
    GQE = 'GQE'
    GRD = 'GRD'
    GTQ = 'GTQ'
    GWP = 'GWP'
    GYD = 'GYD'
    HKB = 'HKB'
    HKD = 'HKD'
    HNL = 'HNL'
    HRK = 'HRK'
    HSI = 'HSI'
    HTG = 'HTG'
    HUF = 'HUF'
    IDB = 'IDB'
    IDO = 'IDO'
    IDR = 'IDR'
    IEP = 'IEP'
    IGP = 'IGP'
    ILS = 'ILS'
    INO = 'INO'
    INP = 'INP'
    INR = 'INR'
    IPA = 'IPA'
    IPX = 'IPX'
    IQD = 'IQD'
    IRR = 'IRR'
    IRS = 'IRS'
    ISI = 'ISI'
    ISK = 'ISK'
    ISO = 'ISO'
    ITL = 'ITL'
    J05 = 'J05'
    JMD = 'JMD'
    JNI = 'JNI'
    JOD = 'JOD'
    JPY = 'JPY'
    JPZ = 'JPZ'
    JZ9 = 'JZ9'
    KES = 'KES'
    KGS = 'KGS'
    KHR = 'KHR'
    KMF = 'KMF'
    KOR = 'KOR'
    KPW = 'KPW'
    KRW = 'KRW'
    KWD = 'KWD'
    KYD = 'KYD'
    KZT = 'KZT'
    LAK = 'LAK'
    LBA = 'LBA'
    LBP = 'LBP'
    LHY = 'LHY'
    LKR = 'LKR'
    LRD = 'LRD'
    LSL = 'LSL'
    LSM = 'LSM'
    LTL = 'LTL'
    LUF = 'LUF'
    LVL = 'LVL'
    LYD = 'LYD'
    MAD = 'MAD'
    MDL = 'MDL'
    MGA = 'MGA'
    MGF = 'MGF'
    MKD = 'MKD'
    MMK = 'MMK'
    MNT = 'MNT'
    MOP = 'MOP'
    MRO = 'MRO'
    MRU = 'MRU'
    MTL = 'MTL'
    MTP = 'MTP'
    MUR = 'MUR'
    MVR = 'MVR'
    MWK = 'MWK'
    MXB = 'MXB'
    MXN = 'MXN'
    MXP = 'MXP'
    MXW = 'MXW'
    MXZ = 'MXZ'
    MYO = 'MYO'
    MYR = 'MYR'
    MZM = 'MZM'
    MZN = 'MZN'
    NAD = 'NAD'
    ND3 = 'ND3'
    NGF = 'NGF'
    NGI = 'NGI'
    NGN = 'NGN'
    NIC = 'NIC'
    NIO = 'NIO'
    NLG = 'NLG'
    NOK = 'NOK'
    NOZ = 'NOZ'
    NPR = 'NPR'
    NZD = 'NZD'
    NZZ = 'NZZ'
    O08 = 'O08'
    OMR = 'OMR'
    PAB = 'PAB'
    PEI = 'PEI'
    PEN = 'PEN'
    PEZ = 'PEZ'
    PGK = 'PGK'
    PHP = 'PHP'
    PKR = 'PKR'
    PLN = 'PLN'
    PLZ = 'PLZ'
    PSI = 'PSI'
    PTE = 'PTE'
    PYG = 'PYG'
    QAR = 'QAR'
    QOF = 'QOF'
    R2K = 'R2K'
    ROL = 'ROL'
    RON = 'RON'
    RSD = 'RSD'
    RUB = 'RUB'
    RUF = 'RUF'
    RUR = 'RUR'
    RWF = 'RWF'
    SAR = 'SAR'
    SBD = 'SBD'
    SCR = 'SCR'
    SDG = 'SDG'
    SDP = 'SDP'
    SDR = 'SDR'
    SEK = 'SEK'
    SET = 'SET'
    SGD = 'SGD'
    SGS = 'SGS'
    SHP = 'SHP'
    SIL = 'SIL'
    SIT = 'SIT'
    SKK = 'SKK'
    SLE = 'SLE'
    SLL = 'SLL'
    SRD = 'SRD'
    SRG = 'SRG'
    SSI = 'SSI'
    STD = 'STD'
    SUR = 'SUR'
    SVC = 'SVC'
    SVT = 'SVT'
    SYP = 'SYP'
    SZL = 'SZL'
    T21 = 'T21'
    T51 = 'T51'
    T52 = 'T52'
    T53 = 'T53'
    T54 = 'T54'
    T55 = 'T55'
    T71 = 'T71'
    TE0 = 'TE0'
    TED = 'TED'
    TF9 = 'TF9'
    THB = 'THB'
    THO = 'THO'
    TMM = 'TMM'
    TND = 'TND'
    TNT = 'TNT'
    TOF = 'TOF'
    TOP = 'TOP'
    TPE = 'TPE'
    TPX = 'TPX'
    TRB = 'TRB'
    TRL = 'TRL'
    TRY = 'TRY'
    TRZ = 'TRZ'
    TTD = 'TTD'
    TWD = 'TWD'
    TZS = 'TZS'
    UAH = 'UAH'
    UCB = 'UCB'
    UDI = 'UDI'
    UFC = 'UFC'
    UFZ = 'UFZ'
    UGS = 'UGS'
    UGX = 'UGX'
    USB = 'USB'
    USD = 'USD'
    UVR = 'UVR'
    UYP = 'UYP'
    UYU = 'UYU'
    UZS = 'UZS'
    VAC = 'VAC'
    VEB = 'VEB'
    VEF = 'VEF'
    VES = 'VES'
    VND = 'VND'
    VUV = 'VUV'
    WST = 'WST'
    XAF = 'XAF'
    XAG = 'XAG'
    XAU = 'XAU'
    XPD = 'XPD'
    XPT = 'XPT'
    XCD = 'XCD'
    XDR = 'XDR'
    XEU = 'XEU'
    XOF = 'XOF'
    XPF = 'XPF'
    YDD = 'YDD'
    YER = 'YER'
    YUD = 'YUD'
    YUN = 'YUN'
    ZAL = 'ZAL'
    ZAR = 'ZAR'
    ZAZ = 'ZAZ'
    ZMK = 'ZMK'
    ZMW = 'ZMW'
    ZRN = 'ZRN'
    ZRZ = 'ZRZ'
    ZWD = 'ZWD'
    ZWL = 'ZWL'
    AUd = 'AUd'
    BWp = 'BWp'
    EUr = 'EUr'
    GBp = 'GBp'
    ILs = 'ILs'
    KWd = 'KWd'
    MWk = 'MWk'
    SGd = 'SGd'
    SZl = 'SZl'
    USd = 'USd'
    ZAr = 'ZAr'    


class CurrencyName(EnumBase, Enum):    
    
    """Currency Names"""

    United_States_Dollar = 'United States Dollar'
    Australian_Dollar = 'Australian Dollar'
    Canadian_Dollar = 'Canadian Dollar'
    Swiss_Franc = 'Swiss Franc'
    Yuan_Renminbi_Hong_Kong = 'Yuan Renminbi (Hong Kong)'
    Czech_Republic_Koruna = 'Czech Republic Koruna'
    Euro = 'Euro'
    Pound_Sterling = 'Pound Sterling'
    Japanese_Yen = 'Japanese Yen'
    South_Korean_Won = 'South Korean Won'
    Malasyan_Ringgit = 'Malasyan Ringgit'
    Norwegian_Krone = 'Norwegian Krone'
    New_Zealand_Dollar = 'New Zealand Dollar'
    Polish_Zloty = 'Polish Zloty'
    Russian_Rouble = 'Russian Rouble'
    Swedish_Krona = 'Swedish Krona'
    South_African_Rand = 'South African Rand'
    Yuan_Renminbi_Onshore = 'Yuan Renminbi (Onshore)'    


class DayCountFraction(EnumBase, Enum):    
    
    """Day Count Fraction"""

    ACT_OVER_360 = 'ACT/360'
    ACT_OVER_360_ISDA = 'ACT/360 ISDA'
    ACT_OVER_365_Fixed = 'ACT/365 (Fixed)'
    ACT_OVER_365_Fixed_ISDA = 'ACT/365 Fixed ISDA'
    ACT_OVER_365L_ISDA = 'ACT/365L ISDA'
    ACT_OVER_ACT_ISDA = 'ACT/ACT ISDA'
    ACT_OVER_ACT_ISMA = 'ACT/ACT ISMA'
    _30_OVER_360 = '30/360'
    _30E_OVER_360 = '30E/360'    


class EntitiesSupported(EnumBase, Enum):    
    
    """Enum listing supported entities"""

    assets = 'assets'
    tds = 'tds'    


class EqBasketHistoryMethodology(EnumBase, Enum):    
    
    """Whether basket history should be backcasted, backtested, or uploaded manually
       after creation."""

    Backcast = 'Backcast'
    Backtest = 'Backtest'
    Custom = 'Custom'    


class EqBasketHolidayCalendar(EnumBase, Enum):    
    
    """Holiday calendar by exchange."""

    NYSE = 'NYSE'
    LNSE = 'LNSE'
    HKGE = 'HKGE'    


class EqBasketRebalanceFrequencyRule(EnumBase, Enum):    
    
    """Expected rebalance frequency for a basket."""

    First_Biz_Day_of_Month = 'First Biz Day of Month'
    Last_Biz_Day_of_Month = 'Last Biz Day of Month'
    First_Biz_Day_of_Quarter = 'First Biz Day of Quarter'
    Last_Biz_Day_of_Quarter = 'Last Biz Day of Quarter'
    Last_Biz_Day_of_Quarter_first_Month = 'Last Biz Day of Quarter first Month'
    Biweekly_Based_on_Last_Rebal = 'Biweekly Based on Last Rebal'
    Custom = 'Custom'    


class FVAStrikeType(EnumBase, Enum):    
    
    Delta_Neutral = 'Delta Neutral'
    ATM_Forward = 'ATM Forward'
    Delta = 'Delta'    


class FVAUnderlyingOptionType(EnumBase, Enum):    
    
    Straddle = 'Straddle'
    Call = 'Call'
    Put = 'Put'    


class FallbackType(EnumBase, Enum):    
    
    """Different Rules for Libor Fallback"""

    RFR = 'RFR'
    LastFixing = 'LastFixing'    


class Field(EnumBase, Enum):    
    
    """Field to be returned"""

    investmentRate = 'investmentRate'
    startingEmmaLegalEntityId = 'startingEmmaLegalEntityId'
    bvalMidPrice = 'bvalMidPrice'
    mdapiClass = 'mdapiClass'
    totalNotionalUSD = 'totalNotionalUSD'
    bidUnadjusted = 'bidUnadjusted'
    poRisk = 'poRisk'
    navTargetQuantity = 'navTargetQuantity'
    invertedCross = 'invertedCross'
    aggressiveFillsPercentage = 'aggressiveFillsPercentage'
    future10yrMarketCap = 'future10yrMarketCap'
    vehicleType = 'vehicleType'
    totalFatalitiesByState = 'totalFatalitiesByState'
    newActive = 'newActive'
    dailyRisk = 'dailyRisk'
    energy = 'energy'
    currentConstituentsNetDebtToEbitda = 'currentConstituentsNetDebtToEbitda'
    sunshineDailyForecast = 'sunshineDailyForecast'
    sentimentScore = 'sentimentScore'
    customerBuySell = 'customerBuySell'
    assetParametersUnderlierType = 'assetParametersUnderlierType'
    annualizedZCRate = 'annualizedZCRate'
    fxQuotedDeltaNoPremiumAdjustment = 'fxQuotedDeltaNoPremiumAdjustment'
    settlementRequested = 'settlementRequested'
    _0 = '0'
    _1 = '1'
    _2 = '2'
    _3 = '3'
    correlation = 'correlation'
    exposure = 'exposure'
    size = 'size'
    _4 = '4'
    _5 = '5'
    _6 = '6'
    _7 = '7'
    marketDataAsset = 'marketDataAsset'
    _8 = '8'
    _9 = '9'
    buy75cents = 'buy75cents'
    unadjustedHigh = 'unadjustedHigh'
    sourceImportance = 'sourceImportance'
    closingYield = 'closingYield'
    wind = 'wind'
    sc16 = 'sc16'
    sc15 = 'sc15'
    sc12 = 'sc12'
    sc11 = 'sc11'
    primaryVwapInLimitUnrealizedBps = 'primaryVwapInLimitUnrealizedBps'
    displayName = 'displayName'
    minutesToTrade100Pct = 'minutesToTrade100Pct'
    sc14 = 'sc14'
    cumulativeVolumeInShares = 'cumulativeVolumeInShares'
    sc13 = 'sc13'
    newFatalities = 'newFatalities'
    buy50bps = 'buy50bps'
    numStaffedBeds = 'numStaffedBeds'
    upfrontPayment = 'upfrontPayment'
    annualizedRMCTRisk = 'annualizedRMCTRisk'
    arrivalMidRealizedCash = 'arrivalMidRealizedCash'
    sc10 = 'sc10'
    lowLeverage = 'lowLeverage'
    sc05 = 'sc05'
    lastTradingDateRule = 'lastTradingDateRule'
    a = 'a'
    sc04 = 'sc04'
    manualPricingTrader = 'manualPricingTrader'
    b = 'b'
    sc07 = 'sc07'
    c = 'c'
    yieldToMaturity = 'yieldToMaturity'
    sc06 = 'sc06'
    address = 'address'
    sc01 = 'sc01'
    leg2PaymentFrequency = 'leg2PaymentFrequency'
    sc03 = 'sc03'
    sc02 = 'sc02'
    geographyName = 'geographyName'
    borrower = 'borrower'
    shareClassType = 'shareClassType'
    settlePrice = 'settlePrice'
    currentConstituentsDividendYield = 'currentConstituentsDividendYield'
    assetParametersPutAmount = 'assetParametersPutAmount'
    assetParametersUnderlier = 'assetParametersUnderlier'
    performanceContribution = 'performanceContribution'
    nextRebalanceDate = 'nextRebalanceDate'
    sc09 = 'sc09'
    assetClassificationsDigitalAssetClass = 'assetClassificationsDigitalAssetClass'
    mktClass = 'mktClass'
    sc08 = 'sc08'
    collateralization = 'collateralization'
    futureMonthU26 = 'futureMonthU26'
    fxCalcDelta = 'fxCalcDelta'
    futureMonthU25 = 'futureMonthU25'
    futureMonthU24 = 'futureMonthU24'
    futureMonthU23 = 'futureMonthU23'
    futureMonthU22 = 'futureMonthU22'
    statementId = 'statementId'
    futureMonthU21 = 'futureMonthU21'
    assetParametersSettlementDate = 'assetParametersSettlementDate'
    modifiedDuration = 'modifiedDuration'
    impliedRetailSellPctShares = 'impliedRetailSellPctShares'
    vol180d = 'vol180d'
    fxQuotedDelta = 'fxQuotedDelta'
    shortRatesContribution = 'shortRatesContribution'
    impliedNormalVolatility = 'impliedNormalVolatility'
    solarGeneration = 'solarGeneration'
    requestedSide = 'requestedSide'
    mtmPrice = 'mtmPrice'
    swapSpreadChange = 'swapSpreadChange'
    realizedArrivalPerformanceUSD = 'realizedArrivalPerformanceUSD'
    portfolioAssets = 'portfolioAssets'
    tcmCostHorizon3Hour = 'tcmCostHorizon3Hour'
    exchangeRate = 'exchangeRate'
    potentialBedCapInc = 'potentialBedCapInc'
    numberCovered = 'numberCovered'
    numberOfPositions = 'numberOfPositions'
    openUnadjusted = 'openUnadjusted'
    strikeTime = 'strikeTime'
    askPrice = 'askPrice'
    eventId = 'eventId'
    sectors = 'sectors'
    additionalPriceNotationType = 'additionalPriceNotationType'
    grossInvestmentQtd = 'grossInvestmentQtd'
    annualizedRisk = 'annualizedRisk'
    estimatedHoldingTimeShort = 'estimatedHoldingTimeShort'
    impliedRetailBuyShares = 'impliedRetailBuyShares'
    outrightBid = 'outrightBid'
    midcurvePremium = 'midcurvePremium'
    volumeComposite = 'volumeComposite'
    sharpeQtd = 'sharpeQtd'
    clearingExceptionOrExemptionIndicator = 'clearingExceptionOrExemptionIndicator'
    estimatedHoldingTimeLong = 'estimatedHoldingTimeLong'
    external = 'external'
    trackerName = 'trackerName'
    sell50cents = 'sell50cents'
    tradePrice = 'tradePrice'
    cleared = 'cleared'
    primeIdNumeric = 'primeIdNumeric'
    buy8bps = 'buy8bps'
    totalNotionalLocal = 'totalNotionalLocal'
    cid = 'cid'
    totalConfirmedSeniorHome = 'totalConfirmedSeniorHome'
    ctdFwdPrice = 'ctdFwdPrice'
    sinkFactor = 'sinkFactor'
    assetParametersNotionalAmountInOtherCurrency = 'assetParametersNotionalAmountInOtherCurrency'
    assetParametersPair = 'assetParametersPair'
    temperatureForecast = 'temperatureForecast'
    primaryAssetClass = 'primaryAssetClass'
    bidHigh = 'bidHigh'
    pnlQtd = 'pnlQtd'
    buy50cents = 'buy50cents'
    impliedRetailPctNotional = 'impliedRetailPctNotional'
    sell4bps = 'sell4bps'
    receiverDayCountFraction = 'receiverDayCountFraction'
    auctionClosePercentage = 'auctionClosePercentage'
    targetPrice = 'targetPrice'
    bosInBpsDescription = 'bosInBpsDescription'
    lowPrice = 'lowPrice'
    adv22DayPct = 'adv22DayPct'
    contractMonthLetters = 'contractMonthLetters'
    gateType = 'gateType'
    currentRatio = 'currentRatio'
    matchedMaturitySwapSpread12m = 'matchedMaturitySwapSpread12m'
    priceRangeInTicksLabel = 'priceRangeInTicksLabel'
    ticker = 'ticker'
    notionalUnit = 'notionalUnit'
    tcmCostHorizon1Day = 'tcmCostHorizon1Day'
    approval = 'approval'
    testMeasure = 'testMeasure'
    fwdSpreadMode = 'fwdSpreadMode'
    optionLockOutPeriod = 'optionLockOutPeriod'
    executionTime = 'executionTime'
    retailActivity = 'retailActivity'
    sourceValueForecast = 'sourceValueForecast'
    leg2Spread = 'leg2Spread'
    annualizedMCTRisk = 'annualizedMCTRisk'
    shortConvictionLarge = 'shortConvictionLarge'
    leg1FloatingRateIndex = 'leg1FloatingRateIndex'
    ccgName = 'ccgName'
    multiTags = 'multiTags'
    bidGSpread = 'bidGSpread'
    dollarExcessReturn = 'dollarExcessReturn'
    gsn = 'gsn'
    tradeEndDate = 'tradeEndDate'
    receiverRateOption = 'receiverRateOption'
    gss = 'gss'
    percentOfMediandv1m = 'percentOfMediandv1m'
    lendables = 'lendables'
    sell75cents = 'sell75cents'
    optionAdjustedSpread = 'optionAdjustedSpread'
    optionAdjustedSwapSpread = 'optionAdjustedSwapSpread'
    bosInTicksLabel = 'bosInTicksLabel'
    positionSourceId = 'positionSourceId'
    buy1bps = 'buy1bps'
    activeIDAtClient = 'activeIDAtClient'
    buy3point5bps = 'buy3point5bps'
    gsSustainRegion = 'gsSustainRegion'
    absoluteReturnWtd = 'absoluteReturnWtd'
    deploymentId = 'deploymentId'
    tradedActiveID = 'tradedActiveID'
    assetParametersSeniority = 'assetParametersSeniority'
    askSpread = 'askSpread'
    flow = 'flow'
    futureMonthH26 = 'futureMonthH26'
    loanRebate = 'loanRebate'
    futureMonthH25 = 'futureMonthH25'
    period = 'period'
    indexCreateSource = 'indexCreateSource'
    futureMonthH24 = 'futureMonthH24'
    futureMonthH23 = 'futureMonthH23'
    futureMonthH22 = 'futureMonthH22'
    futureMonthH21 = 'futureMonthH21'
    nonUsdOis = 'nonUsdOis'
    realTWIContribution = 'realTWIContribution'
    averageExposure = 'averageExposure'
    mktAsset = 'mktAsset'
    leg2IndexLocation = 'leg2IndexLocation'
    twapUnrealizedBps = 'twapUnrealizedBps'
    fwdEbookPointSpreadAllInMultBid = 'fwdEbookPointSpreadAllInMultBid'
    quantityUnitOfMeasure = 'quantityUnitOfMeasure'
    lastUpdatedMessage = 'lastUpdatedMessage'
    loanValue = 'loanValue'
    optionAdjustedOISSpread = 'optionAdjustedOISSpread'
    clientFwdSpreadMultiplier = 'clientFwdSpreadMultiplier'
    totalReturnPrice = 'totalReturnPrice'
    valueCurrency = 'valueCurrency'
    weightedPercentInModel = 'weightedPercentInModel'
    initLoanSpreadRequired = 'initLoanSpreadRequired'
    electionPeriod = 'electionPeriod'
    fundingAskPrice = 'fundingAskPrice'
    historicalBeta = 'historicalBeta'
    bondRiskPremiumIndex = 'bondRiskPremiumIndex'
    hitRateYtd = 'hitRateYtd'
    girGsdeerGsfeer = 'girGsdeerGsfeer'
    numUnits = 'numUnits'
    assetParametersReceiverFrequency = 'assetParametersReceiverFrequency'
    expenseRatioGrossBps = 'expenseRatioGrossBps'
    relativePayoffWtd = 'relativePayoffWtd'
    ctdPrice = 'ctdPrice'
    paceOfRollNow = 'paceOfRollNow'
    product = 'product'
    leg2ReturnType = 'leg2ReturnType'
    agentLenderFee = 'agentLenderFee'
    baseUSDFwdRevenue = 'baseUSDFwdRevenue'
    assetParametersTradeAs = 'assetParametersTradeAs'
    disseminationId = 'disseminationId'
    optionStrikePrice = 'optionStrikePrice'
    precipitationType = 'precipitationType'
    lowerBound = 'lowerBound'
    entity = 'entity'
    active1yrMarketCap = 'active1yrMarketCap'
    arrivalMidNormalized = 'arrivalMidNormalized'
    underlyingAsset2 = 'underlyingAsset2'
    underlyingAsset1 = 'underlyingAsset1'
    legalEntity = 'legalEntity'
    performanceFee = 'performanceFee'
    orderState = 'orderState'
    actualDataQuality = 'actualDataQuality'
    indexRatio = 'indexRatio'
    traderDescription = 'traderDescription'
    queueInLotsLabel = 'queueInLotsLabel'
    adv10DayPct = 'adv10DayPct'
    longConvictionMedium = 'longConvictionMedium'
    relativeHitRateWtd = 'relativeHitRateWtd'
    dailyTrackingError = 'dailyTrackingError'
    sell140cents = 'sell140cents'
    sell10bps = 'sell10bps'
    aggressiveOffsetFromLast = 'aggressiveOffsetFromLast'
    longitude = 'longitude'
    newIcu = 'newIcu'
    marketCap = 'marketCap'
    entryType = 'entryType'
    weightedAverageMid = 'weightedAverageMid'
    clusterRegion = 'clusterRegion'
    valoren = 'valoren'
    indexName = 'indexName'
    averageExecutionPrice = 'averageExecutionPrice'
    assetParametersNumberOfOptions = 'assetParametersNumberOfOptions'
    usdFwdRevenue = 'usdFwdRevenue'
    proceedsAssetOISSwapSpread1m = 'proceedsAssetOISSwapSpread1m'
    payoffWtd = 'payoffWtd'
    basis = 'basis'
    investmentRateTrend = 'investmentRateTrend'
    grossInvestmentMtd = 'grossInvestmentMtd'
    _200 = '200'
    hedgeId = 'hedgeId'
    _201 = '201'
    sharpeMtd = 'sharpeMtd'
    _202 = '202'
    _203 = '203'
    tcmCostHorizon8Day = 'tcmCostHorizon8Day'
    _204 = '204'
    residualVariance = 'residualVariance'
    _205 = '205'
    restrictInternalDerivedData = 'restrictInternalDerivedData'
    _206 = '206'
    _207 = '207'
    _208 = '208'
    adv5DayPct = 'adv5DayPct'
    _209 = '209'
    midpointFillsPercentage = 'midpointFillsPercentage'
    riskPackages = 'riskPackages'
    openInterest = 'openInterest'
    turnoverCompositeUnadjusted = 'turnoverCompositeUnadjusted'
    fwdPoints = 'fwdPoints'
    relativeReturnWtd = 'relativeReturnWtd'
    units = 'units'
    payerRateOption = 'payerRateOption'
    assetClassificationsRiskCountryName = 'assetClassificationsRiskCountryName'
    extMktPoint3 = 'extMktPoint3'
    _210 = '210'
    _211 = '211'
    matchedMaturitySwapSpread = 'matchedMaturitySwapSpread'
    _212 = '212'
    cityName = 'cityName'
    _213 = '213'
    hourlyBucket = 'hourlyBucket'
    _214 = '214'
    averageImpliedVolatility = 'averageImpliedVolatility'
    totalHospitalizedWithSymptoms = 'totalHospitalizedWithSymptoms'
    _215 = '215'
    _216 = '216'
    _217 = '217'
    daysOpenRealizedCash = 'daysOpenRealizedCash'
    _218 = '218'
    _219 = '219'
    adjustedHighPrice = 'adjustedHighPrice'
    proceedsAssetOISSwapSpread = 'proceedsAssetOISSwapSpread'
    m2RPrice = 'm2RPrice'
    extMktPoint1 = 'extMktPoint1'
    direction = 'direction'
    extMktPoint2 = 'extMktPoint2'
    subRegionCode = 'subRegionCode'
    assetParametersFixedRate = 'assetParametersFixedRate'
    tsdbSyncedSymbol = 'tsdbSyncedSymbol'
    factorProportionOfRisk = 'factorProportionOfRisk'
    isEstimatedReturn = 'isEstimatedReturn'
    valueForecast = 'valueForecast'
    totalIcu = 'totalIcu'
    positionSourceType = 'positionSourceType'
    previousCloseUnrealizedCash = 'previousCloseUnrealizedCash'
    minimumDenomination = 'minimumDenomination'
    assetParametersStrikePriceRelative = 'assetParametersStrikePriceRelative'
    futureValueNotional = 'futureValueNotional'
    participationRate = 'participationRate'
    obfr = 'obfr'
    _220 = '220'
    _221 = '221'
    _222 = '222'
    buy9point5bps = 'buy9point5bps'
    _223 = '223'
    specificReturn = 'specificReturn'
    _224 = '224'
    _225 = '225'
    optionLockPeriod = 'optionLockPeriod'
    _226 = '226'
    esMomentumPercentile = 'esMomentumPercentile'
    _227 = '227'
    _228 = '228'
    exchangeCurrency = 'exchangeCurrency'
    advPercentage = 'advPercentage'
    _229 = '229'
    leg1AveragingMethod = 'leg1AveragingMethod'
    activeIDLatest = 'activeIDLatest'
    turnoverComposite = 'turnoverComposite'
    forecastDate = 'forecastDate'
    internalIndexCalcRegion = 'internalIndexCalcRegion'
    positionType = 'positionType'
    subAssetClass = 'subAssetClass'
    shortInterest = 'shortInterest'
    referencePeriod = 'referencePeriod'
    adjustedVolume = 'adjustedVolume'
    underlyingAssetIdType = 'underlyingAssetIdType'
    ctdFwdYield = 'ctdFwdYield'
    assetParametersStart = 'assetParametersStart'
    secDB = 'secDB'
    memoryUsed = 'memoryUsed'
    bpeQualityStars = 'bpeQualityStars'
    leg = 'leg'
    _230 = '230'
    _231 = '231'
    _232 = '232'
    ctd = 'ctd'
    _233 = '233'
    _234 = '234'
    _235 = '235'
    _236 = '236'
    _237 = '237'
    _238 = '238'
    _239 = '239'
    intendedParticipationRate = 'intendedParticipationRate'
    leg1PaymentType = 'leg1PaymentType'
    tradingPnl = 'tradingPnl'
    collateralValueRequired = 'collateralValueRequired'
    buy45bps = 'buy45bps'
    freeFloatMarketCapRatio = 'freeFloatMarketCapRatio'
    priceToEarningsPositive = 'priceToEarningsPositive'
    outrightAsk = 'outrightAsk'
    assetParametersPayerCurrency = 'assetParametersPayerCurrency'
    forecast = 'forecast'
    forecastValue = 'forecastValue'
    meanDailyVolume5d = 'meanDailyVolume5d'
    _240 = '240'
    pnl = 'pnl'
    _241 = '241'
    _242 = '242'
    _243 = '243'
    factorZScore = 'factorZScore'
    volumeInLimit = 'volumeInLimit'
    _244 = '244'
    isTerritory = 'isTerritory'
    fwdEbookRiskDirClientSellUnder = 'fwdEbookRiskDirClientSellUnder'
    _245 = '245'
    meanDailyVolume22d = 'meanDailyVolume22d'
    leg2DeliveryPoint = 'leg2DeliveryPoint'
    _246 = '246'
    _247 = '247'
    _248 = '248'
    _249 = '249'
    tcmCostHorizon4Day = 'tcmCostHorizon4Day'
    styles = 'styles'
    shortName = 'shortName'
    resetFrequency1 = 'resetFrequency1'
    buy4bps = 'buy4bps'
    resetFrequency2 = 'resetFrequency2'
    currentConstituentsPriceToSales = 'currentConstituentsPriceToSales'
    otherPriceTerm = 'otherPriceTerm'
    bidGspread = 'bidGspread'
    tradedMktFwdPointsMid = 'tradedMktFwdPointsMid'
    openPrice = 'openPrice'
    rfqState = 'rfqState'
    psId = 'psId'
    hitRateMtd = 'hitRateMtd'
    _250 = '250'
    _251 = '251'
    _252 = '252'
    _253 = '253'
    fairVolatility = 'fairVolatility'
    _254 = '254'
    dollarCross = 'dollarCross'
    _255 = '255'
    portfolioType = 'portfolioType'
    _256 = '256'
    optionExpirationRule = 'optionExpirationRule'
    _257 = '257'
    _258 = '258'
    _259 = '259'
    currency = 'currency'
    clusterClass = 'clusterClass'
    sell50bps = 'sell50bps'
    futureMonthM21 = 'futureMonthM21'
    bidSize = 'bidSize'
    coordinateId = 'coordinateId'
    arrivalMid = 'arrivalMid'
    _260 = '260'
    _261 = '261'
    _262 = '262'
    marginalContributionToRiskPercent = 'marginalContributionToRiskPercent'
    _263 = '263'
    _264 = '264'
    _265 = '265'
    _266 = '266'
    assetParametersExchangeCurrency = 'assetParametersExchangeCurrency'
    _267 = '267'
    candidateName = 'candidateName'
    _268 = '268'
    _269 = '269'
    positionDate = 'positionDate'
    impliedLognormalVolatility = 'impliedLognormalVolatility'
    vwapInLimitUnrealizedCash = 'vwapInLimitUnrealizedCash'
    ratingMoodys = 'ratingMoodys'
    futureMonthM26 = 'futureMonthM26'
    futureMonthM25 = 'futureMonthM25'
    futureMonthM24 = 'futureMonthM24'
    futureMonthM23 = 'futureMonthM23'
    developmentStatus = 'developmentStatus'
    futureMonthM22 = 'futureMonthM22'
    flowPct = 'flowPct'
    source = 'source'
    _270 = '270'
    _271 = '271'
    assetClassificationsCountryCode = 'assetClassificationsCountryCode'
    _272 = '272'
    settleDrop = 'settleDrop'
    _273 = '273'
    _274 = '274'
    _275 = '275'
    _276 = '276'
    dataSetSubCategory = 'dataSetSubCategory'
    _277 = '277'
    _278 = '278'
    sell9point5bps = 'sell9point5bps'
    _279 = '279'
    quantityBucket = 'quantityBucket'
    optionStyleSDR = 'optionStyleSDR'
    assetParametersIdentifier = 'assetParametersIdentifier'
    initialIndexLevel = 'initialIndexLevel'
    cvaDollarChargeAsk = 'cvaDollarChargeAsk'
    oeName = 'oeName'
    given = 'given'
    leg2DayCountConvention = 'leg2DayCountConvention'
    liquidityScoreSell = 'liquidityScoreSell'
    delistingDate = 'delistingDate'
    weight = 'weight'
    accruedInterest = 'accruedInterest'
    businessScope = 'businessScope'
    _280 = '280'
    _281 = '281'
    _282 = '282'
    wtdDegreeDays = 'wtdDegreeDays'
    _283 = '283'
    _284 = '284'
    _285 = '285'
    absoluteWeight = 'absoluteWeight'
    _286 = '286'
    _287 = '287'
    _288 = '288'
    measure = 'measure'
    _289 = '289'
    return30d = 'return30d'
    temperatureHourlyForecast = 'temperatureHourlyForecast'
    icebergTipRateType = 'icebergTipRateType'
    sharpeYtd = 'sharpeYtd'
    windSpeedForecast = 'windSpeedForecast'
    grossInvestmentYtd = 'grossInvestmentYtd'
    yieldPrice = 'yieldPrice'
    paymentFrequencyPeriodMultiplier2 = 'paymentFrequencyPeriodMultiplier2'
    paymentFrequencyPeriodMultiplier1 = 'paymentFrequencyPeriodMultiplier1'
    leg1TotalNotionalUnit = 'leg1TotalNotionalUnit'
    absoluteAttribution = 'absoluteAttribution'
    issuePrice = 'issuePrice'
    quantityCcy = 'quantityCcy'
    askHigh = 'askHigh'
    expectedDataQuality = 'expectedDataQuality'
    regionName = 'regionName'
    _290 = '290'
    _291 = '291'
    _292 = '292'
    _293 = '293'
    _294 = '294'
    _295 = '295'
    _296 = '296'
    valueRevised = 'valueRevised'
    _297 = '297'
    _298 = '298'
    _299 = '299'
    discretionUpperBound = 'discretionUpperBound'
    adjustedTradePrice = 'adjustedTradePrice'
    forecastTime = 'forecastTime'
    isoSubdivisionCodeAlpha2 = 'isoSubdivisionCodeAlpha2'
    ctdConversionFactor = 'ctdConversionFactor'
    impliedRetailNotionalw5kFilter = 'impliedRetailNotionalw5kFilter'
    proceedsAssetSwapSpread = 'proceedsAssetSwapSpread'
    isADR = 'isADR'
    issueDate = 'issueDate'
    serviceId = 'serviceId'
    yes = 'yes'
    gScore = 'gScore'
    impliedRetailNotionalw10kFilter = 'impliedRetailNotionalw10kFilter'
    marketValue = 'marketValue'
    entityId = 'entityId'
    notionalCurrency1 = 'notionalCurrency1'
    netDebtToEbitda = 'netDebtToEbitda'
    numUnitsUpper = 'numUnitsUpper'
    notionalCurrency2 = 'notionalCurrency2'
    inLimitParticipationRate = 'inLimitParticipationRate'
    spotMarketBid = 'spotMarketBid'
    pressureForecast = 'pressureForecast'
    paid = 'paid'
    fixedRate = 'fixedRate'
    short = 'short'
    time = 'time'
    buy4point5bps = 'buy4point5bps'
    sell30cents = 'sell30cents'
    eventEndDateTime = 'eventEndDateTime'
    leg1PaymentFrequency = 'leg1PaymentFrequency'
    cmId = 'cmId'
    taxonomy = 'taxonomy'
    buy45cents = 'buy45cents'
    measures = 'measures'
    seasonalAdjustment = 'seasonalAdjustment'
    clientDescription = 'clientDescription'
    assetParametersNotionalAmount = 'assetParametersNotionalAmount'
    currentConstituentsEarningsPerShare = 'currentConstituentsEarningsPerShare'
    rankWtd = 'rankWtd'
    underlyer = 'underlyer'
    createdTime = 'createdTime'
    return1yr = 'return1yr'
    matchingOrderFwdPointBid = 'matchingOrderFwdPointBid'
    identifier = 'identifier'
    priceUnit = 'priceUnit'
    tradeReportRefId = 'tradeReportRefId'
    subdivisionId = 'subdivisionId'
    tokenId = 'tokenId'
    primaryMarketVolume = 'primaryMarketVolume'
    unadjustedLow = 'unadjustedLow'
    buy160cents = 'buy160cents'
    portfolioId = 'portfolioId'
    zSpread = 'zSpread'
    floatingRateResetFrequencyPeriod2 = 'floatingRateResetFrequencyPeriod2'
    capFloorAtmFwdRate = 'capFloorAtmFwdRate'
    esPercentile = 'esPercentile'
    tdapi = 'tdapi'
    floatingRateResetFrequencyPeriod1 = 'floatingRateResetFrequencyPeriod1'
    locationCode = 'locationCode'
    yieldToConvention = 'yieldToConvention'
    rcic = 'rcic'
    nameRaw = 'nameRaw'
    simonAssetTags = 'simonAssetTags'
    hitRateQtd = 'hitRateQtd'
    primaryVolumeInLimit = 'primaryVolumeInLimit'
    precipitationDailyForecastPercent = 'precipitationDailyForecastPercent'
    aumEnd = 'aumEnd'
    mktFwdPointMid = 'mktFwdPointMid'
    premium = 'premium'
    low = 'low'
    crossGroup = 'crossGroup'
    reportRunTime = 'reportRunTime'
    fiveDayPriceChangeBps = 'fiveDayPriceChangeBps'
    holdings = 'holdings'
    precipitationDailyForecast = 'precipitationDailyForecast'
    fixedRecoveryCDSFinalPrice = 'fixedRecoveryCDSFinalPrice'
    priceMethod = 'priceMethod'
    assetParametersFixedRateFrequency = 'assetParametersFixedRateFrequency'
    oisXccy = 'oisXccy'
    clientFwdPointsBid = 'clientFwdPointsBid'
    daysOpen = 'daysOpen'
    buy110cents = 'buy110cents'
    highInterestCoverage = 'highInterestCoverage'
    averageSpreadBps = 'averageSpreadBps'
    buy55cents = 'buy55cents'
    assetParametersReceiverCurrency = 'assetParametersReceiverCurrency'
    underlyingAssetIdSDR = 'underlyingAssetIdSDR'
    futureMonthQ26 = 'futureMonthQ26'
    issueSize = 'issueSize'
    futureMonthQ25 = 'futureMonthQ25'
    futureMonthQ24 = 'futureMonthQ24'
    futureMonthQ23 = 'futureMonthQ23'
    futureMonthQ22 = 'futureMonthQ22'
    pendingLoanCount = 'pendingLoanCount'
    futureMonthQ21 = 'futureMonthQ21'
    priceSpotStopLossUnit = 'priceSpotStopLossUnit'
    priceRangeInTicksDescription = 'priceRangeInTicksDescription'
    tradeVolume = 'tradeVolume'
    primaryCountryRic = 'primaryCountryRic'
    chargeInBps = 'chargeInBps'
    optionExpirationFrequency = 'optionExpirationFrequency'
    assetParametersIndexVersion = 'assetParametersIndexVersion'
    assetParametersCommodityReferencePrice = 'assetParametersCommodityReferencePrice'
    isActive = 'isActive'
    useMachineLearning = 'useMachineLearning'
    growthScore = 'growthScore'
    bufferThreshold = 'bufferThreshold'
    buy120cents = 'buy120cents'
    matchedMaturitySwapRate = 'matchedMaturitySwapRate'
    underlyingAssetName = 'underlyingAssetName'
    primaryVwap = 'primaryVwap'
    exchangeTypeId = 'exchangeTypeId'
    basisSwapRate = 'basisSwapRate'
    exchangeCode = 'exchangeCode'
    group = 'group'
    assetParametersTerminationDate = 'assetParametersTerminationDate'
    estimatedSpread = 'estimatedSpread'
    yieldChangeOnDay = 'yieldChangeOnDay'
    created = 'created'
    autoTags = 'autoTags'
    tcmCost = 'tcmCost'
    sustainJapan = 'sustainJapan'
    historyStartDate = 'historyStartDate'
    bidSpread = 'bidSpread'
    usdQuantity = 'usdQuantity'
    currentConstituentsPriceToEarningsPositive = 'currentConstituentsPriceToEarningsPositive'
    percentageComplete = 'percentageComplete'
    marketSymbol = 'marketSymbol'
    hedgeTrackingError = 'hedgeTrackingError'
    assetParametersPutCurrency = 'assetParametersPutCurrency'
    termStatus = 'termStatus'
    windSpeedType = 'windSpeedType'
    strikePrice = 'strikePrice'
    lowInterestCoverage = 'lowInterestCoverage'
    parAssetSwapSpread12m = 'parAssetSwapSpread12m'
    tradeReportId = 'tradeReportId'
    adjustedOpenPrice = 'adjustedOpenPrice'
    countryId = 'countryId'
    point = 'point'
    pnlMtd = 'pnlMtd'
    totalReturns = 'totalReturns'
    lender = 'lender'
    annReturn1Year = 'annReturn1Year'
    ctdFwdDv01 = 'ctdFwdDv01'
    effYield7Day = 'effYield7Day'
    meetingDate = 'meetingDate'
    alias = 'alias'
    calendarSpreadMispricing = 'calendarSpreadMispricing'
    buy140cents = 'buy140cents'
    priceNotation2Type = 'priceNotation2Type'
    fundFocus = 'fundFocus'
    relativeStrike = 'relativeStrike'
    fwdEbookRiskDirClientBuyOver = 'fwdEbookRiskDirClientBuyOver'
    flagship = 'flagship'
    additionalPriceNotation = 'additionalPriceNotation'
    factorCategory = 'factorCategory'
    equityDelta = 'equityDelta'
    grossWeight = 'grossWeight'
    listed = 'listed'
    sell7bps = 'sell7bps'
    earningsRecordType = 'earningsRecordType'
    mean = 'mean'
    askYield = 'askYield'
    shockStyle = 'shockStyle'
    impliedRetailShares = 'impliedRetailShares'
    methodology = 'methodology'
    buy25cents = 'buy25cents'
    amountOutstanding = 'amountOutstanding'
    marketPnl = 'marketPnl'
    sustainAsiaExJapan = 'sustainAsiaExJapan'
    sell6point5bps = 'sell6point5bps'
    neighbourAssetId = 'neighbourAssetId'
    countIdeasYtd = 'countIdeasYtd'
    simonIntlAssetTags = 'simonIntlAssetTags'
    path = 'path'
    preferredRiskModel = 'preferredRiskModel'
    vwapUnrealizedCash = 'vwapUnrealizedCash'
    payoffMtd = 'payoffMtd'
    spread2 = 'spread2'
    bosInBpsLabel = 'bosInBpsLabel'
    spread1 = 'spread1'
    bosInBps = 'bosInBps'
    pointClass = 'pointClass'
    fxSpot = 'fxSpot'
    currentConstituentsPriceToBook = 'currentConstituentsPriceToBook'
    restrictNamedIndividuals = 'restrictNamedIndividuals'
    pricedBy = 'pricedBy'
    hedgeVolatility = 'hedgeVolatility'
    tags = 'tags'
    population = 'population'
    underlyingAssetId = 'underlyingAssetId'
    realLongRatesContribution = 'realLongRatesContribution'
    pctprices_return = 'pctprices_return'
    domain = 'domain'
    buy80cents = 'buy80cents'
    forwardTenor = 'forwardTenor'
    averagePrice = 'averagePrice'
    assetParametersTotalQuantity = 'assetParametersTotalQuantity'
    impliedRetailPctShares = 'impliedRetailPctShares'
    expectedUpdateTime = 'expectedUpdateTime'
    targetPriceRealizedBps = 'targetPriceRealizedBps'
    leg2FixedRate = 'leg2FixedRate'
    shareClassAssets = 'shareClassAssets'
    annuity = 'annuity'
    totalCount = 'totalCount'
    quoteType = 'quoteType'
    corporateActionStatus = 'corporateActionStatus'
    peggedTipSize = 'peggedTipSize'
    uid = 'uid'
    esPolicyPercentile = 'esPolicyPercentile'
    usdOis = 'usdOis'
    term = 'term'
    restrictInternalGsNtk = 'restrictInternalGsNtk'
    fairValueGapStandardDeviation = 'fairValueGapStandardDeviation'
    tcmCostParticipationRate100Pct = 'tcmCostParticipationRate100Pct'
    relativeUniverse = 'relativeUniverse'
    measureIdx = 'measureIdx'
    executedQuantity = 'executedQuantity'
    fredId = 'fredId'
    twiContribution = 'twiContribution'
    cloudCoverType = 'cloudCoverType'
    delisted = 'delisted'
    currentConstituentsPriceToCash = 'currentConstituentsPriceToCash'
    regionalFocus = 'regionalFocus'
    volumePrimary = 'volumePrimary'
    assetParametersPayerDesignatedMaturity = 'assetParametersPayerDesignatedMaturity'
    buy30cents = 'buy30cents'
    numLegs = 'numLegs'
    fundingBidPrice = 'fundingBidPrice'
    series = 'series'
    sell3bps = 'sell3bps'
    settlementPrice = 'settlementPrice'
    quarter = 'quarter'
    outrightMarketBid = 'outrightMarketBid'
    sell18bps = 'sell18bps'
    assetParametersFloatingRateOption = 'assetParametersFloatingRateOption'
    TRSAskPrice = 'TRSAskPrice'
    realizedVwapPerformanceBps = 'realizedVwapPerformanceBps'
    voteShare = 'voteShare'
    servicingCostShortPnl = 'servicingCostShortPnl'
    totalConfirmed = 'totalConfirmed'
    isLive = 'isLive'
    currentConstituentsEarningsPerSharePositive = 'currentConstituentsEarningsPerSharePositive'
    economicForecast = 'economicForecast'
    plotId = 'plotId'
    clusterDescription = 'clusterDescription'
    concentrationLimit = 'concentrationLimit'
    windSpeed = 'windSpeed'
    observationHour = 'observationHour'
    signal = 'signal'
    borrowerId = 'borrowerId'
    dataProduct = 'dataProduct'
    buy7point5bps = 'buy7point5bps'
    limitPrice = 'limitPrice'
    bmPrimeId = 'bmPrimeId'
    dataType = 'dataType'
    count = 'count'
    conviction = 'conviction'
    benchmarkMaturity = 'benchmarkMaturity'
    grossFlowNormalized = 'grossFlowNormalized'
    buy14bps = 'buy14bps'
    factorId = 'factorId'
    futureMonthV26 = 'futureMonthV26'
    stsFxCurrency = 'stsFxCurrency'
    futureMonthV25 = 'futureMonthV25'
    bidChange = 'bidChange'
    month = 'month'
    futureMonthV24 = 'futureMonthV24'
    investmentWtd = 'investmentWtd'
    futureMonthV23 = 'futureMonthV23'
    fixOrderRoutingRegion = 'fixOrderRoutingRegion'
    futureMonthV22 = 'futureMonthV22'
    futureMonthV21 = 'futureMonthV21'
    expiration = 'expiration'
    leg2ResetFrequency = 'leg2ResetFrequency'
    controversyScore = 'controversyScore'
    proceedAssetSwapSpread = 'proceedAssetSwapSpread'
    debtEquityRatio = 'debtEquityRatio'
    concentrationLevel = 'concentrationLevel'
    weightOfFaceValue = 'weightOfFaceValue'
    importance = 'importance'
    assetClassificationsGicsSector = 'assetClassificationsGicsSector'
    stsAssetName = 'stsAssetName'
    figi = 'figi'
    netExposureClassification = 'netExposureClassification'
    settlementMethod = 'settlementMethod'
    receiverDesignatedMaturity = 'receiverDesignatedMaturity'
    title = 'title'
    xRefTypeId = 'xRefTypeId'
    duration = 'duration'
    load = 'load'
    highLeverage = 'highLeverage'
    alpha = 'alpha'
    datasetId = 'datasetId'
    company = 'company'
    settlementFrequency = 'settlementFrequency'
    distAvg7Day = 'distAvg7Day'
    inRiskModel = 'inRiskModel'
    dailyNetShareholderFlowsPercent = 'dailyNetShareholderFlowsPercent'
    filledNotionalLocal = 'filledNotionalLocal'
    everHospitalized = 'everHospitalized'
    lastRebalanceApprovalId = 'lastRebalanceApprovalId'
    meetingNumber = 'meetingNumber'
    midGspread = 'midGspread'
    daysOpenUnrealizedBps = 'daysOpenUnrealizedBps'
    longLevel = 'longLevel'
    dataDescription = 'dataDescription'
    temperatureType = 'temperatureType'
    isSpecialDay = 'isSpecialDay'
    tradedUSDDiscountFactor = 'tradedUSDDiscountFactor'
    gsideid = 'gsideid'
    repoRate = 'repoRate'
    division = 'division'
    cloudCoverDailyForecast = 'cloudCoverDailyForecast'
    windSpeedDailyForecast = 'windSpeedDailyForecast'
    executionVenueType = 'executionVenueType'
    assetParametersFloatingRateDayCountFraction = 'assetParametersFloatingRateDayCountFraction'
    firstCloseDate = 'firstCloseDate'
    tradeAction = 'tradeAction'
    action = 'action'
    ctdYield = 'ctdYield'
    arrivalHaircutVwapNormalized = 'arrivalHaircutVwapNormalized'
    priceComponent = 'priceComponent'
    queueClockTimeDescription = 'queueClockTimeDescription'
    assetParametersReceiverDayCountFraction = 'assetParametersReceiverDayCountFraction'
    percentMidExecutionQuantity = 'percentMidExecutionQuantity'
    deltaStrike = 'deltaStrike'
    cloudCover = 'cloudCover'
    assetParametersNotionalCurrency = 'assetParametersNotionalCurrency'
    buy18bps = 'buy18bps'
    valueActual = 'valueActual'
    upi = 'upi'
    tradeRejectionReason = 'tradeRejectionReason'
    fixedRate1 = 'fixedRate1'
    collateralCurrency = 'collateralCurrency'
    originalCountry = 'originalCountry'
    fixedRate2 = 'fixedRate2'
    field = 'field'
    geographicFocus = 'geographicFocus'
    daysOpenRealizedBps = 'daysOpenRealizedBps'
    hedgeGroupId = 'hedgeGroupId'
    fxRiskPremiumIndex = 'fxRiskPremiumIndex'
    skew = 'skew'
    status = 'status'
    notionalCurrency = 'notionalCurrency'
    sustainEmergingMarkets = 'sustainEmergingMarkets'
    eventDateTime = 'eventDateTime'
    leg1DesignatedMaturity = 'leg1DesignatedMaturity'
    clientName = 'clientName'
    totalPrice = 'totalPrice'
    onBehalfOf = 'onBehalfOf'
    testType = 'testType'
    accruedInterestStandard = 'accruedInterestStandard'
    futureMonthZ26 = 'futureMonthZ26'
    futureMonthZ25 = 'futureMonthZ25'
    ccgCode = 'ccgCode'
    shortExposure = 'shortExposure'
    leg1FixedPaymentCurrency = 'leg1FixedPaymentCurrency'
    map = 'map'
    arrivalHaircutVwap = 'arrivalHaircutVwap'
    executionDays = 'executionDays'
    recallDueDate = 'recallDueDate'
    mktFwdSpreadMultiplier = 'mktFwdSpreadMultiplier'
    impliedRetailNotionalw2kFilter = 'impliedRetailNotionalw2kFilter'
    forward = 'forward'
    strike = 'strike'
    spreadLimit = 'spreadLimit'
    sopr = 'sopr'
    otherPaymentAmount = 'otherPaymentAmount'
    productScope = 'productScope'
    redemptionPeriod = 'redemptionPeriod'
    assetParametersIssuerType = 'assetParametersIssuerType'
    currency1 = 'currency1'
    currency2 = 'currency2'
    _300 = '300'
    previousCloseRealizedBps = 'previousCloseRealizedBps'
    _301 = '301'
    _302 = '302'
    daysSinceReported = 'daysSinceReported'
    _303 = '303'
    eventStatus = 'eventStatus'
    _304 = '304'
    _305 = '305'
    _306 = '306'
    vwapInLimit = 'vwapInLimit'
    _307 = '307'
    fwdDuration = 'fwdDuration'
    _308 = '308'
    _309 = '309'
    _return = 'return'
    isPairBasket = 'isPairBasket'
    notionalAmount = 'notionalAmount'
    optionPremiumAmount = 'optionPremiumAmount'
    payOrReceive = 'payOrReceive'
    impliedRetailSellPctNotional = 'impliedRetailSellPctNotional'
    totalSevere = 'totalSevere'
    _310 = '310'
    unexecutedNotionalUSD = 'unexecutedNotionalUSD'
    _311 = '311'
    expectedResidualPercentage = 'expectedResidualPercentage'
    _312 = '312'
    _313 = '313'
    maturityDate = 'maturityDate'
    _314 = '314'
    traceAdvSell = 'traceAdvSell'
    _315 = '315'
    _316 = '316'
    eventName = 'eventName'
    _317 = '317'
    addressLine2 = 'addressLine2'
    _318 = '318'
    indicationOfOtherPriceAffectingTerm = 'indicationOfOtherPriceAffectingTerm'
    _319 = '319'
    unadjustedBid = 'unadjustedBid'
    backtestType = 'backtestType'
    gsdeer = 'gsdeer'
    assetParametersIssuer = 'assetParametersIssuer'
    gRegionalPercentile = 'gRegionalPercentile'
    coverageChecked = 'coverageChecked'
    oisXccyExSpike = 'oisXccyExSpike'
    chargeInEntityCurrency = 'chargeInEntityCurrency'
    totalRisk = 'totalRisk'
    mnav = 'mnav'
    marketVolume = 'marketVolume'
    swapAnnuity = 'swapAnnuity'
    parAssetSwapSpread = 'parAssetSwapSpread'
    currYield7Day = 'currYield7Day'
    pressure = 'pressure'
    shortDescription = 'shortDescription'
    factorProfile = 'factorProfile'
    futureMonthZ24 = 'futureMonthZ24'
    feed = 'feed'
    futureMonthZ23 = 'futureMonthZ23'
    _320 = '320'
    mktPoint1 = 'mktPoint1'
    futureMonthZ22 = 'futureMonthZ22'
    _321 = '321'
    futureMonthZ21 = 'futureMonthZ21'
    _322 = '322'
    futureMonthZ20 = 'futureMonthZ20'
    _323 = '323'
    _324 = '324'
    assetParametersCommoditySector = 'assetParametersCommoditySector'
    priceNotation2 = 'priceNotation2'
    _325 = '325'
    _326 = '326'
    _327 = '327'
    marketBufferThreshold = 'marketBufferThreshold'
    priceNotation3 = 'priceNotation3'
    _328 = '328'
    _329 = '329'
    mktPoint3 = 'mktPoint3'
    mktPoint2 = 'mktPoint2'
    leg2Type = 'leg2Type'
    mktPoint4 = 'mktPoint4'
    degreeDaysType = 'degreeDaysType'
    sentiment = 'sentiment'
    investmentIncome = 'investmentIncome'
    groupType = 'groupType'
    forwardPointImm = 'forwardPointImm'
    twap = 'twap'
    clientShortName = 'clientShortName'
    groupCategory = 'groupCategory'
    bidPlusAsk = 'bidPlusAsk'
    foreignCcyRate = 'foreignCcyRate'
    electionOdds = 'electionOdds'
    windDirectionForecast = 'windDirectionForecast'
    commoditiesRelated = 'commoditiesRelated'
    requireAnonClientName = 'requireAnonClientName'
    _330 = '330'
    _331 = '331'
    _332 = '332'
    _333 = '333'
    _334 = '334'
    _335 = '335'
    _336 = '336'
    _337 = '337'
    _338 = '338'
    _339 = '339'
    pricingLocation = 'pricingLocation'
    beta = 'beta'
    lastReturnsEndDate = 'lastReturnsEndDate'
    upfrontPaymentDate = 'upfrontPaymentDate'
    sell1point5bps = 'sell1point5bps'
    longExposure = 'longExposure'
    sell4point5bps = 'sell4point5bps'
    tcmCostParticipationRate20Pct = 'tcmCostParticipationRate20Pct'
    venueType = 'venueType'
    currentActivityIndicator = 'currentActivityIndicator'
    multiAssetClassSwap = 'multiAssetClassSwap'
    assetParametersMultiplier = 'assetParametersMultiplier'
    tradedPrice = 'tradedPrice'
    medianDailyVolume5d = 'medianDailyVolume5d'
    _340 = '340'
    _341 = '341'
    _342 = '342'
    _343 = '343'
    deltaChangeId = 'deltaChangeId'
    _344 = '344'
    implementationId = 'implementationId'
    _345 = '345'
    _346 = '346'
    _347 = '347'
    leg1FixedPayment = 'leg1FixedPayment'
    _348 = '348'
    esNumericScore = 'esNumericScore'
    _349 = '349'
    inBenchmark = 'inBenchmark'
    actionSDR = 'actionSDR'
    nearbyContractRule = 'nearbyContractRule'
    quantityFrequency = 'quantityFrequency'
    countIdeasQtd = 'countIdeasQtd'
    knockOutPrice = 'knockOutPrice'
    spreadCurrency1 = 'spreadCurrency1'
    spreadCurrency2 = 'spreadCurrency2'
    currentSupply = 'currentSupply'
    ctdAssetId = 'ctdAssetId'
    _350 = '350'
    _351 = '351'
    buy10bps = 'buy10bps'
    _352 = '352'
    precipitation = 'precipitation'
    _353 = '353'
    _354 = '354'
    _355 = '355'
    impliedRetailSellShares = 'impliedRetailSellShares'
    _356 = '356'
    _357 = '357'
    _358 = '358'
    valueType = 'valueType'
    _359 = '359'
    betaAdjustedNetExposure = 'betaAdjustedNetExposure'
    pairCalculation = 'pairCalculation'
    estimatedRodVolume = 'estimatedRodVolume'
    sell14bps = 'sell14bps'
    _10 = '10'
    _11 = '11'
    _12 = '12'
    _13 = '13'
    excessReturnPrice = 'excessReturnPrice'
    _14 = '14'
    _15 = '15'
    _16 = '16'
    _17 = '17'
    _18 = '18'
    _19 = '19'
    fxPnl = 'fxPnl'
    fixingDate = 'fixingDate'
    leg2FloatingRateIndex = 'leg2FloatingRateIndex'
    _360 = '360'
    _361 = '361'
    _362 = '362'
    _363 = '363'
    _364 = '364'
    _365 = '365'
    _366 = '366'
    assetClassificationsGicsIndustryGroup = 'assetClassificationsGicsIndustryGroup'
    _367 = '367'
    meanDailyVolume10d = 'meanDailyVolume10d'
    _368 = '368'
    indexConstituents = 'indexConstituents'
    _369 = '369'
    lendingSecId = 'lendingSecId'
    dollarDuration = 'dollarDuration'
    equityTheta = 'equityTheta'
    dv01 = 'dv01'
    startDate = 'startDate'
    _20 = '20'
    _21 = '21'
    fwdTier = 'fwdTier'
    _22 = '22'
    _23 = '23'
    mixedSwap = 'mixedSwap'
    swaptionPremium = 'swaptionPremium'
    _24 = '24'
    _25 = '25'
    _26 = '26'
    snowfall = 'snowfall'
    liquidityBucketBuy = 'liquidityBucketBuy'
    dayOpen = 'dayOpen'
    _27 = '27'
    mic = 'mic'
    hurdleType = 'hurdleType'
    _28 = '28'
    latitude = 'latitude'
    _29 = '29'
    mid = 'mid'
    impliedRepo = 'impliedRepo'
    _370 = '370'
    _371 = '371'
    long = 'long'
    _372 = '372'
    _373 = '373'
    firstExecutionTime = 'firstExecutionTime'
    shares = 'shares'
    _374 = '374'
    _375 = '375'
    coveredBond = 'coveredBond'
    regionCode = 'regionCode'
    buy20cents = 'buy20cents'
    _376 = '376'
    _377 = '377'
    _378 = '378'
    longWeight = 'longWeight'
    calculationTime = 'calculationTime'
    liquidityBucketSell = 'liquidityBucketSell'
    _379 = '379'
    daysOpenUnrealizedCash = 'daysOpenUnrealizedCash'
    temperature = 'temperature'
    averageRealizedVariance = 'averageRealizedVariance'
    leg1CommodityUnderlyerId = 'leg1CommodityUnderlyerId'
    ratingFitch = 'ratingFitch'
    financialReturnsScore = 'financialReturnsScore'
    transitionPlanTransparencyPercentage = 'transitionPlanTransparencyPercentage'
    yearOrQuarter = 'yearOrQuarter'
    _30 = '30'
    _31 = '31'
    _32 = '32'
    nonSymbolDimensions = 'nonSymbolDimensions'
    _33 = '33'
    commoditiesForecast = 'commoditiesForecast'
    _34 = '34'
    _35 = '35'
    covid19ByState = 'covid19ByState'
    _36 = '36'
    _37 = '37'
    _38 = '38'
    _39 = '39'
    percentageExpectedResidual = 'percentageExpectedResidual'
    hospitalName = 'hospitalName'
    _380 = '380'
    _381 = '381'
    _382 = '382'
    buy90cents = 'buy90cents'
    _383 = '383'
    _384 = '384'
    _385 = '385'
    _386 = '386'
    _387 = '387'
    periodType = 'periodType'
    _388 = '388'
    assetClassificationsCountryName = 'assetClassificationsCountryName'
    totalHospitalized = 'totalHospitalized'
    _389 = '389'
    peggedRefillInterval = 'peggedRefillInterval'
    fatalitiesProbable = 'fatalitiesProbable'
    tenorCurveBucket = 'tenorCurveBucket'
    _40 = '40'
    administrativeRegion = 'administrativeRegion'
    _41 = '41'
    open = 'open'
    _42 = '42'
    _43 = '43'
    _44 = '44'
    _45 = '45'
    cusip = 'cusip'
    totalConfirmedByState = 'totalConfirmedByState'
    _46 = '46'
    ideaActivityTime = 'ideaActivityTime'
    _47 = '47'
    _48 = '48'
    _49 = '49'
    tagsToExclude = 'tagsToExclude'
    windAttribute = 'windAttribute'
    spreadOptionAtmFwdRate = 'spreadOptionAtmFwdRate'
    netExposure = 'netExposure'
    optionEntitlement = 'optionEntitlement'
    _390 = '390'
    _391 = '391'
    _392 = '392'
    _393 = '393'
    _394 = '394'
    _395 = '395'
    _396 = '396'
    _397 = '397'
    _398 = '398'
    isLegacyPairBasket = 'isLegacyPairBasket'
    _399 = '399'
    issuerType = 'issuerType'
    buy70cents = 'buy70cents'
    strikeReference = 'strikeReference'
    assetCount = 'assetCount'
    matchingOrderFwdPointAsk = 'matchingOrderFwdPointAsk'
    _50 = '50'
    _51 = '51'
    isOrderInLimit = 'isOrderInLimit'
    _52 = '52'
    _53 = '53'
    assetParametersLastFixingDate = 'assetParametersLastFixingDate'
    _54 = '54'
    fundamentalMetric = 'fundamentalMetric'
    _55 = '55'
    _56 = '56'
    quoteStatusId = 'quoteStatusId'
    assetParametersMethodOfSettlement = 'assetParametersMethodOfSettlement'
    _57 = '57'
    absoluteValue = 'absoluteValue'
    closingReport = 'closingReport'
    redemptionNoticePeriod = 'redemptionNoticePeriod'
    _58 = '58'
    previousTotalConfirmed = 'previousTotalConfirmed'
    _59 = '59'
    longTenor = 'longTenor'
    multiplier = 'multiplier'
    buy40cents = 'buy40cents'
    assetCountPriced = 'assetCountPriced'
    voteDirection = 'voteDirection'
    impliedRepoRate = 'impliedRepoRate'
    settlementCurrency = 'settlementCurrency'
    wtdDegreeDaysForecast = 'wtdDegreeDaysForecast'
    indicationOfCollateralization = 'indicationOfCollateralization'
    futureMonthN26 = 'futureMonthN26'
    _60 = '60'
    lendingPartnerFee = 'lendingPartnerFee'
    futureMonthN25 = 'futureMonthN25'
    _61 = '61'
    futureMonthN24 = 'futureMonthN24'
    _62 = '62'
    primaryVwapRealizedBps = 'primaryVwapRealizedBps'
    futureMonthN23 = 'futureMonthN23'
    _63 = '63'
    futureMonthN22 = 'futureMonthN22'
    _64 = '64'
    futureMonthN21 = 'futureMonthN21'
    _65 = '65'
    _66 = '66'
    _67 = '67'
    _68 = '68'
    _69 = '69'
    breakEvenInflation = 'breakEvenInflation'
    pnlYtd = 'pnlYtd'
    leg1ReturnType = 'leg1ReturnType'
    tenor2 = 'tenor2'
    resetFrequency = 'resetFrequency'
    assetParametersPayerFrequency = 'assetParametersPayerFrequency'
    degreeDaysForecast = 'degreeDaysForecast'
    isManuallySilenced = 'isManuallySilenced'
    buy3bps = 'buy3bps'
    lastUpdatedById = 'lastUpdatedById'
    legalEntityAcct = 'legalEntityAcct'
    targetShareholderMeetingDate = 'targetShareholderMeetingDate'
    assetParametersForwardPrice = 'assetParametersForwardPrice'
    _70 = '70'
    _71 = '71'
    _72 = '72'
    paceOfRollp0 = 'paceOfRollp0'
    _73 = '73'
    _74 = '74'
    controversyPercentile = 'controversyPercentile'
    leg1NotionalCurrency = 'leg1NotionalCurrency'
    _75 = '75'
    complianceEffectiveTime = 'complianceEffectiveTime'
    expirationDate = 'expirationDate'
    _76 = '76'
    _77 = '77'
    _78 = '78'
    _79 = '79'
    floatingRateDayCountFraction = 'floatingRateDayCountFraction'
    callLastDate = 'callLastDate'
    factorReturn = 'factorReturn'
    passiveFlowRatio = 'passiveFlowRatio'
    composite5DayAdv = 'composite5DayAdv'
    marginalContributionToRisk = 'marginalContributionToRisk'
    closeDate = 'closeDate'
    temperatureHourForecast = 'temperatureHourForecast'
    newIdeasWtd = 'newIdeasWtd'
    assetClassSDR = 'assetClassSDR'
    yieldToWorst = 'yieldToWorst'
    assetParametersForwardRate = 'assetParametersForwardRate'
    _80 = '80'
    closingPrice = 'closingPrice'
    clientFwdPointsAsk = 'clientFwdPointsAsk'
    _81 = '81'
    turnoverCompositeAdjusted = 'turnoverCompositeAdjusted'
    comment = 'comment'
    sourceSymbol = 'sourceSymbol'
    _82 = '82'
    _83 = '83'
    _84 = '84'
    askUnadjusted = 'askUnadjusted'
    appliedSpeedBump = 'appliedSpeedBump'
    _85 = '85'
    _86 = '86'
    restrictExternalDerivedData = 'restrictExternalDerivedData'
    _87 = '87'
    _88 = '88'
    _89 = '89'
    askChange = 'askChange'
    countIdeasMtd = 'countIdeasMtd'
    endDate = 'endDate'
    sunshine = 'sunshine'
    contractType = 'contractType'
    momentumType = 'momentumType'
    specificRisk = 'specificRisk'
    chargeInQuoteConventionTwo = 'chargeInQuoteConventionTwo'
    assetParametersIndex = 'assetParametersIndex'
    freeFloatMarketCap = 'freeFloatMarketCap'
    mdapi = 'mdapi'
    payoffQtd = 'payoffQtd'
    loss = 'loss'
    midcurveVol = 'midcurveVol'
    sell6bps = 'sell6bps'
    tradingCostPnl = 'tradingCostPnl'
    priceNotationType = 'priceNotationType'
    price = 'price'
    paymentQuantity = 'paymentQuantity'
    _90 = '90'
    strategyAum = 'strategyAum'
    defensive = 'defensive'
    _91 = '91'
    _92 = '92'
    _93 = '93'
    assetParametersCallAmount = 'assetParametersCallAmount'
    _94 = '94'
    _95 = '95'
    outrightMarketAsk = 'outrightMarketAsk'
    _96 = '96'
    _97 = '97'
    _98 = '98'
    redemptionDate = 'redemptionDate'
    _99 = '99'
    leg2NotionalCurrency = 'leg2NotionalCurrency'
    subRegion = 'subRegion'
    productId = 'productId'
    currentConstituentsSalesPerShare = 'currentConstituentsSalesPerShare'
    benchmark = 'benchmark'
    nvtAdj = 'nvtAdj'
    tcmCostParticipationRate15Pct = 'tcmCostParticipationRate15Pct'
    fiscalYear = 'fiscalYear'
    recallDate = 'recallDate'
    internal = 'internal'
    gender = 'gender'
    assetClassificationsGicsIndustry = 'assetClassificationsGicsIndustry'
    adjustedBidPrice = 'adjustedBidPrice'
    lowUnadjusted = 'lowUnadjusted'
    MACSSecondaryAssetClass = 'MACSSecondaryAssetClass'
    confirmedPerMillion = 'confirmedPerMillion'
    aggregatedUsdSpotExposure = 'aggregatedUsdSpotExposure'
    exchangeRateBasis = 'exchangeRateBasis'
    assetClassOrgDrgname = 'assetClassOrgDrgname'
    dataSourceId = 'dataSourceId'
    integratedScore = 'integratedScore'
    buy7bps = 'buy7bps'
    arrivalMidUnrealizedCash = 'arrivalMidUnrealizedCash'
    knockInPrice = 'knockInPrice'
    event = 'event'
    isIntradayAuction = 'isIntradayAuction'
    locationName = 'locationName'
    coupon = 'coupon'
    percentageAuctionExecutedQuantity = 'percentageAuctionExecutedQuantity'
    avgYield7Day = 'avgYield7Day'
    referenceRateEur = 'referenceRateEur'
    originalDisseminationId = 'originalDisseminationId'
    totalOnVent = 'totalOnVent'
    twapUnrealizedCash = 'twapUnrealizedCash'
    stsCreditMarket = 'stsCreditMarket'
    assetClassificationsDigitalAssetSector = 'assetClassificationsDigitalAssetSector'
    weightOfMarketValue = 'weightOfMarketValue'
    onsCode = 'onsCode'
    passiveTouchFillsPercentage = 'passiveTouchFillsPercentage'
    seniority = 'seniority'
    inflationDelta = 'inflationDelta'
    leg1Index = 'leg1Index'
    highUnadjusted = 'highUnadjusted'
    relativeMarginalContributionToRisk = 'relativeMarginalContributionToRisk'
    submissionEvent = 'submissionEvent'
    TVProductMnemonic = 'TVProductMnemonic'
    avgTradeRateLabel = 'avgTradeRateLabel'
    lastActivityDate = 'lastActivityDate'
    disseminationTime = 'disseminationTime'
    priceToCash = 'priceToCash'
    buy10cents = 'buy10cents'
    fwdEbookPointSpreadAllInMultAsk = 'fwdEbookPointSpreadAllInMultAsk'
    realizedMarketCapRatio = 'realizedMarketCapRatio'
    failed = 'failed'
    navSpread = 'navSpread'
    venueMIC = 'venueMIC'
    dollarTotalReturn = 'dollarTotalReturn'
    blockUnit = 'blockUnit'
    emissionsIntensityEnterpriseValue = 'emissionsIntensityEnterpriseValue'
    midSpread = 'midSpread'
    istatProvinceCode = 'istatProvinceCode'
    totalRecoveredByState = 'totalRecoveredByState'
    displayId = 'displayId'
    repurchaseRate = 'repurchaseRate'
    dataSource = 'dataSource'
    totalBeingTested = 'totalBeingTested'
    clearedOrBilateral = 'clearedOrBilateral'
    cvaMultiplier = 'cvaMultiplier'
    metricName = 'metricName'
    emissionsIntensityRevenue = 'emissionsIntensityRevenue'
    askGspread = 'askGspread'
    forecastHour = 'forecastHour'
    leg2PaymentType = 'leg2PaymentType'
    calSpreadMisPricing = 'calSpreadMisPricing'
    totalTestedNegative = 'totalTestedNegative'
    impliedRetailNotional = 'impliedRetailNotional'
    rate366 = 'rate366'
    currentConstituentsReturnOnEquity = 'currentConstituentsReturnOnEquity'
    platform = 'platform'
    rate365 = 'rate365'
    fixedRateFrequency = 'fixedRateFrequency'
    rate360 = 'rate360'
    medianDailyVolume22d = 'medianDailyVolume22d'
    globalPredictedBeta = 'globalPredictedBeta'
    notionalQuantity2 = 'notionalQuantity2'
    notionalQuantity1 = 'notionalQuantity1'
    isContinuous = 'isContinuous'
    value = 'value'
    payerDesignatedMaturity = 'payerDesignatedMaturity'
    productType = 'productType'
    mdv22Day = 'mdv22Day'
    nvtAdjFf90 = 'nvtAdjFf90'
    twapRealizedBps = 'twapRealizedBps'
    testMeasureLabel = 'testMeasureLabel'
    quantity = 'quantity'
    reportId = 'reportId'
    indexWeight = 'indexWeight'
    MACSPrimaryAssetClass = 'MACSPrimaryAssetClass'
    traded = 'traded'
    trader = 'trader'
    leg2PriceType = 'leg2PriceType'
    floatingRateResetFrequencyPeriodMultiplier2 = 'floatingRateResetFrequencyPeriodMultiplier2'
    totalActive = 'totalActive'
    floatingRateResetFrequencyPeriodMultiplier1 = 'floatingRateResetFrequencyPeriodMultiplier1'
    gsid2 = 'gsid2'
    matchedMaturityOISSwapSpread = 'matchedMaturityOISSwapSpread'
    currentConstituentsPriceToEarnings = 'currentConstituentsPriceToEarnings'
    valuationDate = 'valuationDate'
    restrictGsFederation = 'restrictGsFederation'
    positionSource = 'positionSource'
    tcmCostHorizon6Hour = 'tcmCostHorizon6Hour'
    commodityReferencePrice = 'commodityReferencePrice'
    buy200cents = 'buy200cents'
    vwapUnrealizedBps = 'vwapUnrealizedBps'
    priceToBook = 'priceToBook'
    isin = 'isin'
    fwdEbookRiskSpreadMultBid = 'fwdEbookRiskSpreadMultBid'
    transitionPlanTransparencyPercentile = 'transitionPlanTransparencyPercentile'
    assetParametersStrikeType = 'assetParametersStrikeType'
    plId = 'plId'
    lastReturnsStartDate = 'lastReturnsStartDate'
    collateralValueVariance = 'collateralValueVariance'
    year = 'year'
    forecastPeriod = 'forecastPeriod'
    callFirstDate = 'callFirstDate'
    dataSetIds = 'dataSetIds'
    economicTermsHash = 'economicTermsHash'
    numBeds = 'numBeds'
    sell20bps = 'sell20bps'
    clientType = 'clientType'
    percentageCloseExecutedQuantity = 'percentageCloseExecutedQuantity'
    averageFillPriceExcludingFees = 'averageFillPriceExcludingFees'
    macaulayDuration = 'macaulayDuration'
    availableInventory = 'availableInventory'
    est1DayCompletePct = 'est1DayCompletePct'
    relativeHitRateYtd = 'relativeHitRateYtd'
    gSpread = 'gSpread'
    rai = 'rai'
    impliedRetailBuyPctNotional = 'impliedRetailBuyPctNotional'
    createdById = 'createdById'
    marketDataType = 'marketDataType'
    realShortRatesContribution = 'realShortRatesContribution'
    metricCategory = 'metricCategory'
    assetParametersCapFloor = 'assetParametersCapFloor'
    annualizedCarry = 'annualizedCarry'
    valuePrevious = 'valuePrevious'
    transmissionClassification = 'transmissionClassification'
    avgTradeRate = 'avgTradeRate'
    shortLevel = 'shortLevel'
    version = 'version'
    categoryType = 'categoryType'
    policyRateExpectation = 'policyRateExpectation'
    uploadDate = 'uploadDate'
    blockOffFacility = 'blockOffFacility'
    unrealizedVwapPerformanceUSD = 'unrealizedVwapPerformanceUSD'
    paceOfRollp75 = 'paceOfRollp75'
    earningsPerSharePositive = 'earningsPerSharePositive'
    numIcuBeds = 'numIcuBeds'
    bucketVolumeInPercentage = 'bucketVolumeInPercentage'
    estimatedTradingCost = 'estimatedTradingCost'
    assetClassificationsUnderliersAssetClass = 'assetClassificationsUnderliersAssetClass'
    eid = 'eid'
    calculationRegion = 'calculationRegion'
    relativeReturnQtd = 'relativeReturnQtd'
    assessedTestMeasure = 'assessedTestMeasure'
    mktQuotingStyle = 'mktQuotingStyle'
    expirationTenor = 'expirationTenor'
    tradedPriceNoMarkup = 'tradedPriceNoMarkup'
    priceLimit = 'priceLimit'
    marketModelId = 'marketModelId'
    receiverFrequency = 'receiverFrequency'
    realizedCorrelation = 'realizedCorrelation'
    issueStatus = 'issueStatus'
    collateralValueActual = 'collateralValueActual'
    atmFwdRate = 'atmFwdRate'
    tcmCostParticipationRate75Pct = 'tcmCostParticipationRate75Pct'
    close = 'close'
    vol30d = 'vol30d'
    esProductImpactScore = 'esProductImpactScore'
    equityVega = 'equityVega'
    executedFillQuantity = 'executedFillQuantity'
    lenderPayment = 'lenderPayment'
    fiveDayMove = 'fiveDayMove'
    realizedMarketCap = 'realizedMarketCap'
    valueFormat = 'valueFormat'
    xrefs = 'xrefs'
    windChillForecast = 'windChillForecast'
    assetParametersTenor = 'assetParametersTenor'
    targetNotional = 'targetNotional'
    fillLegId = 'fillLegId'
    rationale = 'rationale'
    realizedTwapPerformanceBps = 'realizedTwapPerformanceBps'
    lastUpdatedSince = 'lastUpdatedSince'
    totalTests = 'totalTests'
    equitiesContribution = 'equitiesContribution'
    fwdEbookPointSpreadMultAsk = 'fwdEbookPointSpreadMultAsk'
    simonId = 'simonId'
    congestion = 'congestion'
    leg2CommodityInstrumentId = 'leg2CommodityInstrumentId'
    notes = 'notes'
    totalProbableSeniorHome = 'totalProbableSeniorHome'
    eventCategory = 'eventCategory'
    averageFillRate = 'averageFillRate'
    cins = 'cins'
    unadjustedOpen = 'unadjustedOpen'
    criticality = 'criticality'
    bidAskSpread = 'bidAskSpread'
    arrivalMidUnrealizedBps = 'arrivalMidUnrealizedBps'
    optionType = 'optionType'
    terminationDate = 'terminationDate'
    queriesPerSecond = 'queriesPerSecond'
    liquidityType = 'liquidityType'
    creditLimit = 'creditLimit'
    rankQtd = 'rankQtd'
    combinedKey = 'combinedKey'
    girFxForecast = 'girFxForecast'
    effectiveTenor = 'effectiveTenor'
    girCommoditiesForecast = 'girCommoditiesForecast'
    relativeHumidityDailyForecast = 'relativeHumidityDailyForecast'
    std30DaysSubsidizedYield = 'std30DaysSubsidizedYield'
    annualizedTrackingError = 'annualizedTrackingError'
    futureMonthF26 = 'futureMonthF26'
    futureMonthF25 = 'futureMonthF25'
    volSwap = 'volSwap'
    futureMonthF24 = 'futureMonthF24'
    heatIndexDailyForecast = 'heatIndexDailyForecast'
    futureMonthF23 = 'futureMonthF23'
    realFCI = 'realFCI'
    blockTradesAndLargeNotionalOffFacilitySwaps = 'blockTradesAndLargeNotionalOffFacilitySwaps'
    futureMonthF22 = 'futureMonthF22'
    buy1point5bps = 'buy1point5bps'
    futureMonthF21 = 'futureMonthF21'
    expirationSettlementDate = 'expirationSettlementDate'
    absoluteReturnQtd = 'absoluteReturnQtd'
    grossExposure = 'grossExposure'
    volume = 'volume'
    adv = 'adv'
    shortConvictionMedium = 'shortConvictionMedium'
    completeTestMeasure = 'completeTestMeasure'
    percentPricesReturn = 'percentPricesReturn'
    fxQuotedVega = 'fxQuotedVega'
    exchange = 'exchange'
    esPolicyScore = 'esPolicyScore'
    rollVolumeStd = 'rollVolumeStd'
    temperatureDailyForecast = 'temperatureDailyForecast'
    relativePayoffQtd = 'relativePayoffQtd'
    onLoanPercentage = 'onLoanPercentage'
    fxCalcDeltaNoPremiumAdjustment = 'fxCalcDeltaNoPremiumAdjustment'
    twapRemainingSlices = 'twapRemainingSlices'
    fairVariance = 'fairVariance'
    hitRateWtd = 'hitRateWtd'
    previousCloseRealizedCash = 'previousCloseRealizedCash'
    estimationUniverseWeight = 'estimationUniverseWeight'
    realizedVolatility = 'realizedVolatility'
    unexecutedQuantity = 'unexecutedQuantity'
    clientOutrightBid = 'clientOutrightBid'
    proceedsAssetSwapSpread1m = 'proceedsAssetSwapSpread1m'
    cloneParentId = 'cloneParentId'
    windSpeedHourlyForecast = 'windSpeedHourlyForecast'
    impliedRetailSellNotional = 'impliedRetailSellNotional'
    etfFlowRatio = 'etfFlowRatio'
    assetParametersReceiverRateOption = 'assetParametersReceiverRateOption'
    buy60cents = 'buy60cents'
    securitySubTypeId = 'securitySubTypeId'
    coinMetricsId = 'coinMetricsId'
    TRSNotional = 'TRSNotional'
    denominated = 'denominated'
    message = 'message'
    stsRatesCountry = 'stsRatesCountry'
    sell65cents = 'sell65cents'
    assetParametersPremiumPaymentDate = 'assetParametersPremiumPaymentDate'
    horizon = 'horizon'
    wouldIfGoodLevel = 'wouldIfGoodLevel'
    bufferThresholdRequired = 'bufferThresholdRequired'
    faceValue = 'faceValue'
    rollVolumeHist = 'rollVolumeHist'
    counterPartyStatus = 'counterPartyStatus'
    composite22DayAdv = 'composite22DayAdv'
    percentageFarExecutedQuantity = 'percentageFarExecutedQuantity'
    tradingCentre = 'tradingCentre'
    loanSpreadRequired = 'loanSpreadRequired'
    fixingRequested = 'fixingRequested'
    assetClass = 'assetClass'
    assetClassificationsVendor = 'assetClassificationsVendor'
    sovereignSpreadContribution = 'sovereignSpreadContribution'
    ric = 'ric'
    bucketEndTime = 'bucketEndTime'
    rateType = 'rateType'
    totalFatalitiesSeniorHome = 'totalFatalitiesSeniorHome'
    loanStatus = 'loanStatus'
    shortWeight = 'shortWeight'
    geographyId = 'geographyId'
    sell7point5bps = 'sell7point5bps'
    nav = 'nav'
    fiscalQuarter = 'fiscalQuarter'
    versionString = 'versionString'
    payoffYtd = 'payoffYtd'
    marketImpact = 'marketImpact'
    eventType = 'eventType'
    fillPrice = 'fillPrice'
    assetCountLong = 'assetCountLong'
    sell180cents = 'sell180cents'
    expirationDateRule = 'expirationDateRule'
    updateSeconds = 'updateSeconds'
    _400 = '400'
    _401 = '401'
    _402 = '402'
    spot = 'spot'
    _403 = '403'
    _404 = '404'
    _405 = '405'
    _406 = '406'
    _407 = '407'
    applicationId = 'applicationId'
    indicativeClosePrice = 'indicativeClosePrice'
    _408 = '408'
    swapSpread = 'swapSpread'
    _409 = '409'
    tradingRestriction = 'tradingRestriction'
    assetParametersPayOrReceive = 'assetParametersPayOrReceive'
    priceSpotEntryUnit = 'priceSpotEntryUnit'
    unrealizedArrivalPerformanceBps = 'unrealizedArrivalPerformanceBps'
    city = 'city'
    assetParametersIndexSeries = 'assetParametersIndexSeries'
    pnlWtd = 'pnlWtd'
    covariance = 'covariance'
    bucketVolumeInShares = 'bucketVolumeInShares'
    commodityForecast = 'commodityForecast'
    valid = 'valid'
    stsCommodity = 'stsCommodity'
    initialPricingDate = 'initialPricingDate'
    indicationOfEndUserException = 'indicationOfEndUserException'
    _410 = '410'
    _411 = '411'
    windDirectionHourlyForecast = 'windDirectionHourlyForecast'
    _412 = '412'
    esScore = 'esScore'
    _413 = '413'
    _yield = 'yield'
    _414 = '414'
    numberOfPositionsExploded = 'numberOfPositionsExploded'
    fatalitiesUnderlyingConditionsPresent = 'fatalitiesUnderlyingConditionsPresent'
    _415 = '415'
    priceRangeInTicks = 'priceRangeInTicks'
    swapPointsMarketAsk = 'swapPointsMarketAsk'
    _416 = '416'
    _417 = '417'
    _418 = '418'
    paceOfRollp25 = 'paceOfRollp25'
    _419 = '419'
    dayCloseRealizedUSD = 'dayCloseRealizedUSD'
    pctChange = 'pctChange'
    brightnessType = 'brightnessType'
    futureMonth3M = 'futureMonth3M'
    fwdEbookRiskSpreadMultAsk = 'fwdEbookRiskSpreadMultAsk'
    numberOfRolls = 'numberOfRolls'
    isoCountryCodeNumeric = 'isoCountryCodeNumeric'
    priceType = 'priceType'
    realizedVwapPerformanceUSD = 'realizedVwapPerformanceUSD'
    orderSide = 'orderSide'
    tradingDesk = 'tradingDesk'
    _420 = '420'
    _421 = '421'
    fuelType = 'fuelType'
    _422 = '422'
    bbid = 'bbid'
    _423 = '423'
    vegaNotionalAmount = 'vegaNotionalAmount'
    _424 = '424'
    _425 = '425'
    _426 = '426'
    _427 = '427'
    _428 = '428'
    _429 = '429'
    fatalitiesUnderlyingConditionsAbsent = 'fatalitiesUnderlyingConditionsAbsent'
    effectiveDate = 'effectiveDate'
    TRSBidPrice = 'TRSBidPrice'
    capped = 'capped'
    rating = 'rating'
    optionCurrency = 'optionCurrency'
    isCloseAuction = 'isCloseAuction'
    volatility = 'volatility'
    assetClassificationsDigitalAssetMarket = 'assetClassificationsDigitalAssetMarket'
    avgVentUtil = 'avgVentUtil'
    _430 = '430'
    underlyingAssetIds = 'underlyingAssetIds'
    buy6point5bps = 'buy6point5bps'
    vwapInLimitRealizedCash = 'vwapInLimitRealizedCash'
    _431 = '431'
    _432 = '432'
    estimatedClosingAuctionVolume = 'estimatedClosingAuctionVolume'
    _433 = '433'
    _434 = '434'
    _435 = '435'
    sell2bps = 'sell2bps'
    _436 = '436'
    _437 = '437'
    _438 = '438'
    annualRisk = 'annualRisk'
    _439 = '439'
    eti = 'eti'
    vwapInLimitRealizedBps = 'vwapInLimitRealizedBps'
    rankMtd = 'rankMtd'
    marketBuffer = 'marketBuffer'
    futureMonthJ24 = 'futureMonthJ24'
    lastUploadedTime = 'lastUploadedTime'
    futureMonthJ23 = 'futureMonthJ23'
    oeId = 'oeId'
    futureMonthJ22 = 'futureMonthJ22'
    futureMonthJ21 = 'futureMonthJ21'
    bbidEquivalent = 'bbidEquivalent'
    initBufferThresholdRequired = 'initBufferThresholdRequired'
    leg2DesignatedMaturity = 'leg2DesignatedMaturity'
    matchedMaturityOISSwapRate = 'matchedMaturityOISSwapRate'
    fairPrice = 'fairPrice'
    participationRateInLimit = 'participationRateInLimit'
    extMktClass = 'extMktClass'
    _440 = '440'
    _441 = '441'
    priceCurrency = 'priceCurrency'
    _442 = '442'
    failedCount = 'failedCount'
    _443 = '443'
    leg1IndexLocation = 'leg1IndexLocation'
    _444 = '444'
    _445 = '445'
    _446 = '446'
    supraStrategy = 'supraStrategy'
    _447 = '447'
    _448 = '448'
    dayCountConvention = 'dayCountConvention'
    _449 = '449'
    roundedNotionalAmount1 = 'roundedNotionalAmount1'
    roundedNotionalAmount2 = 'roundedNotionalAmount2'
    factorSource = 'factorSource'
    futureMonthJ26 = 'futureMonthJ26'
    lendingSecType = 'lendingSecType'
    futureMonthJ25 = 'futureMonthJ25'
    exposureOrgDrgname = 'exposureOrgDrgname'
    leverage = 'leverage'
    factorExposure = 'factorExposure'
    forecastDay = 'forecastDay'
    optionFamily = 'optionFamily'
    generatorOutput = 'generatorOutput'
    priceSpotStopLossValue = 'priceSpotStopLossValue'
    kpiId = 'kpiId'
    windGeneration = 'windGeneration'
    percentageMidExecutedQuantity = 'percentageMidExecutedQuantity'
    staticVolumeForecast = 'staticVolumeForecast'
    borrowCost = 'borrowCost'
    knockOutDirection = 'knockOutDirection'
    screenId = 'screenId'
    riskModel = 'riskModel'
    assetParametersVendor = 'assetParametersVendor'
    assetParametersIndex1Tenor = 'assetParametersIndex1Tenor'
    isPublic = 'isPublic'
    fairValue = 'fairValue'
    openTime = 'openTime'
    pressureHourlyForecast = 'pressureHourlyForecast'
    localCcyRate = 'localCcyRate'
    endUserException = 'endUserException'
    sell90cents = 'sell90cents'
    executionVenue = 'executionVenue'
    nonStandardizedPricingIndicator = 'nonStandardizedPricingIndicator'
    primaryVwapInLimitRealizedBps = 'primaryVwapInLimitRealizedBps'
    approveRebalance = 'approveRebalance'
    adjustedClosePrice = 'adjustedClosePrice'
    lmsId = 'lmsId'
    rebateRate = 'rebateRate'
    sell130cents = 'sell130cents'
    speedBumpDelay = 'speedBumpDelay'
    priceUnitOfMeasure1 = 'priceUnitOfMeasure1'
    sell32bps = 'sell32bps'
    paceOfRollp50 = 'paceOfRollp50'
    priceMoveVsArrival = 'priceMoveVsArrival'
    strikeRelative = 'strikeRelative'
    pressureType = 'pressureType'
    buy40bps = 'buy40bps'
    priceNotation = 'priceNotation'
    strategy = 'strategy'
    vintageName = 'vintageName'
    priceUnitOfMeasure2 = 'priceUnitOfMeasure2'
    issueStatusDate = 'issueStatusDate'
    lenderIncome = 'lenderIncome'
    settlementCcy = 'settlementCcy'
    pbClientId = 'pbClientId'
    istatRegionCode = 'istatRegionCode'
    sell9bps = 'sell9bps'
    ownerId = 'ownerId'
    composite10DayAdv = 'composite10DayAdv'
    maxLoanBalance = 'maxLoanBalance'
    ideaActivityType = 'ideaActivityType'
    sell60cents = 'sell60cents'
    ideaSource = 'ideaSource'
    compositeFigi = 'compositeFigi'
    everOnVent = 'everOnVent'
    otcVolume = 'otcVolume'
    buy15cents = 'buy15cents'
    unadjustedAsk = 'unadjustedAsk'
    dynamicVolumeForecast = 'dynamicVolumeForecast'
    margin = 'margin'
    contributionName = 'contributionName'
    givenPlusPaid = 'givenPlusPaid'
    lastFillPrice = 'lastFillPrice'
    soprOut = 'soprOut'
    clientSpotAsk = 'clientSpotAsk'
    shortConvictionSmall = 'shortConvictionSmall'
    upfrontPaymentCurrency = 'upfrontPaymentCurrency'
    spotSettlementDate = 'spotSettlementDate'
    matrixOrder = 'matrixOrder'
    dayClose = 'dayClose'
    dateIndex = 'dateIndex'
    payerDayCountFraction = 'payerDayCountFraction'
    assetClassificationsIsPrimary = 'assetClassificationsIsPrimary'
    breakEvenInflationChange = 'breakEvenInflationChange'
    buy130cents = 'buy130cents'
    dwiContribution = 'dwiContribution'
    asset2Id = 'asset2Id'
    economicForecasts = 'economicForecasts'
    averageFillPrice = 'averageFillPrice'
    depthSpreadScore = 'depthSpreadScore'
    sell10cents = 'sell10cents'
    secType = 'secType'
    subAccount = 'subAccount'
    buy65cents = 'buy65cents'
    bondCdsBasis = 'bondCdsBasis'
    vendor = 'vendor'
    passMessage = 'passMessage'
    dataSet = 'dataSet'
    totalNotionalQuantity2 = 'totalNotionalQuantity2'
    totalNotionalQuantity1 = 'totalNotionalQuantity1'
    notionalAmount2 = 'notionalAmount2'
    notionalAmount1 = 'notionalAmount1'
    queueingTime = 'queueingTime'
    annReturn5Year = 'annReturn5Year'
    volumeStartOfDay = 'volumeStartOfDay'
    priceNotation3Type = 'priceNotation3Type'
    assetParametersFloatingRateDesignatedMaturity = 'assetParametersFloatingRateDesignatedMaturity'
    impliedRetailBuyPctShares = 'impliedRetailBuyPctShares'
    executedNotionalLocal = 'executedNotionalLocal'
    tsdbShortname = 'tsdbShortname'
    businessSponsor = 'businessSponsor'
    unexplained = 'unexplained'
    seasonalAdjustmentShort = 'seasonalAdjustmentShort'
    metric = 'metric'
    ask = 'ask'
    closePrice = 'closePrice'
    endTime = 'endTime'
    sell100cents = 'sell100cents'
    executionTimestamp = 'executionTimestamp'
    buy180cents = 'buy180cents'
    predictedBeta = 'predictedBeta'
    absoluteStrike = 'absoluteStrike'
    liquidity = 'liquidity'
    sell3point5bps = 'sell3point5bps'
    liquidityScoreBuy = 'liquidityScoreBuy'
    paymentFrequency = 'paymentFrequency'
    expenseRatioNetBps = 'expenseRatioNetBps'
    metricType = 'metricType'
    rankYtd = 'rankYtd'
    leg1Spread = 'leg1Spread'
    coverageRegion = 'coverageRegion'
    absoluteReturnYtd = 'absoluteReturnYtd'
    dayCountConvention2 = 'dayCountConvention2'
    degreeDays = 'degreeDays'
    fwdPointsAsk = 'fwdPointsAsk'
    turnoverAdjusted = 'turnoverAdjusted'
    priceSpotTargetValue = 'priceSpotTargetValue'
    marketDataPoint = 'marketDataPoint'
    numOfFunds = 'numOfFunds'
    ebcsOutrightMid = 'ebcsOutrightMid'
    tradeTime = 'tradeTime'
    executionId = 'executionId'
    turnoverUnadjusted = 'turnoverUnadjusted'
    leg1FloatingIndex = 'leg1FloatingIndex'
    hedgeAnnualizedVolatility = 'hedgeAnnualizedVolatility'
    benchmarkCurrency = 'benchmarkCurrency'
    futuresContract = 'futuresContract'
    name = 'name'
    aum = 'aum'
    leg1DayCountConvention = 'leg1DayCountConvention'
    cbsCode = 'cbsCode'
    folderName = 'folderName'
    apiUsage = 'apiUsage'
    twapInterval = 'twapInterval'
    factorPnl = 'factorPnl'
    parameters = 'parameters'
    paymentFrequencyPeriod1 = 'paymentFrequencyPeriod1'
    uniqueId = 'uniqueId'
    optionExpirationDate = 'optionExpirationDate'
    paymentFrequencyPeriod2 = 'paymentFrequencyPeriod2'
    swaptionAtmFwdRate = 'swaptionAtmFwdRate'
    liveDate = 'liveDate'
    volumeForecastAdjustment = 'volumeForecastAdjustment'
    corporateActionType = 'corporateActionType'
    primeId = 'primeId'
    description = 'description'
    assetClassificationsIsCountryPrimary = 'assetClassificationsIsCountryPrimary'
    rebateRateLimit = 'rebateRateLimit'
    spotAsk = 'spotAsk'
    swapPointsMarketBid = 'swapPointsMarketBid'
    extId = 'extId'
    underLyingAssetsCoverage = 'underLyingAssetsCoverage'
    factor = 'factor'
    daysOnLoan = 'daysOnLoan'
    longConvictionSmall = 'longConvictionSmall'
    sell40cents = 'sell40cents'
    relativePayoffYtd = 'relativePayoffYtd'
    gsfeer = 'gsfeer'
    relativeHitRateQtd = 'relativeHitRateQtd'
    wam = 'wam'
    wal = 'wal'
    backtestId = 'backtestId'
    dirtyPrice = 'dirtyPrice'
    darkWouldRefPrice = 'darkWouldRefPrice'
    corporateSpreadContribution = 'corporateSpreadContribution'
    relativeHumidityHourlyForecast = 'relativeHumidityHourlyForecast'
    multipleScore = 'multipleScore'
    betaAdjustedExposure = 'betaAdjustedExposure'
    momentum = 'momentum'
    isAnnualized = 'isAnnualized'
    dividendPoints = 'dividendPoints'
    brightness = 'brightness'
    factorStandardDeviation = 'factorStandardDeviation'
    assetParametersReceiverDesignatedMaturity = 'assetParametersReceiverDesignatedMaturity'
    bosInTicksDescription = 'bosInTicksDescription'
    testId = 'testId'
    risk = 'risk'
    impliedCorrelation = 'impliedCorrelation'
    normalizedPerformance = 'normalizedPerformance'
    overnightNewsEndTime = 'overnightNewsEndTime'
    bytesConsumed = 'bytesConsumed'
    swaptionVol = 'swaptionVol'
    estimatedClosingVolume = 'estimatedClosingVolume'
    issuer = 'issuer'
    dividendYield = 'dividendYield'
    marketType = 'marketType'
    numUnitsLower = 'numUnitsLower'
    sourceOrigin = 'sourceOrigin'
    proceedsAssetSwapSpread3m = 'proceedsAssetSwapSpread3m'
    totalQuantity = 'totalQuantity'
    internalUser = 'internalUser'
    factSetRegionalId = 'factSetRegionalId'
    sell40bps = 'sell40bps'
    redemptionOption = 'redemptionOption'
    notionalUnit2 = 'notionalUnit2'
    notionalUnit1 = 'notionalUnit1'
    sedol = 'sedol'
    roundingCostPnl = 'roundingCostPnl'
    midYield = 'midYield'
    unexecutedNotionalLocal = 'unexecutedNotionalLocal'
    classifications = 'classifications'
    sustainGlobal = 'sustainGlobal'
    endingDate = 'endingDate'
    proceedsAssetSwapSpread12m = 'proceedsAssetSwapSpread12m'
    rvtAdj90 = 'rvtAdj90'
    grossInvestmentWtd = 'grossInvestmentWtd'
    annReturn3Year = 'annReturn3Year'
    sharpeWtd = 'sharpeWtd'
    discountFactor = 'discountFactor'
    swapPointsBid = 'swapPointsBid'
    relativeReturnMtd = 'relativeReturnMtd'
    exchangeCalendar = 'exchangeCalendar'
    priceChangeOnDay = 'priceChangeOnDay'
    buy100cents = 'buy100cents'
    forwardPoint = 'forwardPoint'
    increment = 'increment'
    fci = 'fci'
    enabled = 'enabled'
    recallQuantity = 'recallQuantity'
    strikePriceCurrency = 'strikePriceCurrency'
    fxPositioning = 'fxPositioning'
    openToPortableAlpha = 'openToPortableAlpha'
    gsidEquivalent = 'gsidEquivalent'
    categories = 'categories'
    extMktAsset = 'extMktAsset'
    quotingStyle = 'quotingStyle'
    isInPosition = 'isInPosition'
    errorMessage = 'errorMessage'
    compoundedFixedRate = 'compoundedFixedRate'
    midPrice = 'midPrice'
    proceedsAssetSwapSpread6m = 'proceedsAssetSwapSpread6m'
    stsEmDm = 'stsEmDm'
    TimeinYears = 'TimeinYears'
    embeddedOption = 'embeddedOption'
    tcmCostHorizon2Day = 'tcmCostHorizon2Day'
    ageBand = 'ageBand'
    returnsEnabled = 'returnsEnabled'
    runId = 'runId'
    queueInLots = 'queueInLots'
    tenderOfferExpirationDate = 'tenderOfferExpirationDate'
    assetParametersExpirationTime = 'assetParametersExpirationTime'
    midcurveAnnuity = 'midcurveAnnuity'
    lendingFundNavTrend = 'lendingFundNavTrend'
    cloudCoverForecast = 'cloudCoverForecast'
    tcmCostParticipationRate5Pct = 'tcmCostParticipationRate5Pct'
    defaultBackcast = 'defaultBackcast'
    assetParametersNumberOfShares = 'assetParametersNumberOfShares'
    lockup = 'lockup'
    lockupType = 'lockupType'
    newsOnIntensity = 'newsOnIntensity'
    priceFormingContinuationData = 'priceFormingContinuationData'
    adjustedShortInterest = 'adjustedShortInterest'
    newHospitalized = 'newHospitalized'
    assetParametersStrike = 'assetParametersStrike'
    buy35cents = 'buy35cents'
    impliedRetailBuyNotional = 'impliedRetailBuyNotional'
    leg2TotalNotional = 'leg2TotalNotional'
    assetParametersEffectiveDate = 'assetParametersEffectiveDate'
    annReturn10Year = 'annReturn10Year'
    numAdultIcuBeds = 'numAdultIcuBeds'
    daysToExpiration = 'daysToExpiration'
    continuationEvent = 'continuationEvent'
    leg2CommodityUnderlyerId = 'leg2CommodityUnderlyerId'
    fillPriceExcludingFees = 'fillPriceExcludingFees'
    wiId = 'wiId'
    marketCapCategory = 'marketCapCategory'
    historicalVolume = 'historicalVolume'
    buy5cents = 'buy5cents'
    eventStartDate = 'eventStartDate'
    leg1FixedRate = 'leg1FixedRate'
    transitionPerformancePercentage = 'transitionPerformancePercentage'
    equityGamma = 'equityGamma'
    rptId = 'rptId'
    grossIncome = 'grossIncome'
    emId = 'emId'
    assetCountInModel = 'assetCountInModel'
    stsCreditRegion = 'stsCreditRegion'
    minTemperature = 'minTemperature'
    bucketStartTime = 'bucketStartTime'
    medianDailyVolume10d = 'medianDailyVolume10d'
    fillType = 'fillType'
    closeTime = 'closeTime'
    failPct = 'failPct'
    isoCountryCodeAlpha2 = 'isoCountryCodeAlpha2'
    isoCountryCodeAlpha3 = 'isoCountryCodeAlpha3'
    assetParametersOptionType = 'assetParametersOptionType'
    amount = 'amount'
    lendingFundAcct = 'lendingFundAcct'
    fwdPricingSource = 'fwdPricingSource'
    rebate = 'rebate'
    electionType = 'electionType'
    relativeHitRateMtd = 'relativeHitRateMtd'
    impliedVolatility = 'impliedVolatility'
    spread = 'spread'
    variance = 'variance'
    wtdDegreeDaysDailyForecast = 'wtdDegreeDaysDailyForecast'
    swaptionAnnuity = 'swaptionAnnuity'
    latestEndDate = 'latestEndDate'
    buy6bps = 'buy6bps'
    g10Currency = 'g10Currency'
    humidityForecast = 'humidityForecast'
    relativePeriod = 'relativePeriod'
    user = 'user'
    fwdEbookPointSpreadMultBid = 'fwdEbookPointSpreadMultBid'
    customer = 'customer'
    leg1ResetFrequency = 'leg1ResetFrequency'
    queueClockTimeLabel = 'queueClockTimeLabel'
    settlementResolved = 'settlementResolved'
    paceOfRollp100 = 'paceOfRollp100'
    assetClassificationsGicsSubIndustry = 'assetClassificationsGicsSubIndustry'
    dewPointHourlyForecast = 'dewPointHourlyForecast'
    locationType = 'locationType'
    facetDivisionalReportingGroupId = 'facetDivisionalReportingGroupId'
    realizedTwapPerformanceUSD = 'realizedTwapPerformanceUSD'
    swapRate = 'swapRate'
    algoExecutionStyle = 'algoExecutionStyle'
    mktFwdPointBid = 'mktFwdPointBid'
    clientContact = 'clientContact'
    minTemperatureHour = 'minTemperatureHour'
    tradingCurrency = 'tradingCurrency'
    totalByOnset = 'totalByOnset'
    agencySwapSpread = 'agencySwapSpread'
    rank = 'rank'
    mixedSwapOtherReportedSDR = 'mixedSwapOtherReportedSDR'
    humidity = 'humidity'
    dataSetCategory = 'dataSetCategory'
    vwapRealizedBps = 'vwapRealizedBps'
    buy9bps = 'buy9bps'
    totalTested = 'totalTested'
    fatalitiesConfirmed = 'fatalitiesConfirmed'
    universeId1 = 'universeId1'
    fwdPointsBid = 'fwdPointsBid'
    assetParametersPayerDayCountFraction = 'assetParametersPayerDayCountFraction'
    universeId2 = 'universeId2'
    bbg = 'bbg'
    bidLow = 'bidLow'
    bucketizePrice = 'bucketizePrice'
    fairVarianceVolatility = 'fairVarianceVolatility'
    cleanPrice = 'cleanPrice'
    covid19 = 'covid19'
    clientExposure = 'clientExposure'
    leg2TotalNotionalUnit = 'leg2TotalNotionalUnit'
    sell45cents = 'sell45cents'
    gsSustainSubSector = 'gsSustainSubSector'
    sinkable = 'sinkable'
    isReal = 'isReal'
    maxTemperatureHour = 'maxTemperatureHour'
    leg2AveragingMethod = 'leg2AveragingMethod'
    pricingDate = 'pricingDate'
    jsn = 'jsn'
    sell160cents = 'sell160cents'
    firstExerciseDate = 'firstExerciseDate'
    spotBid = 'spotBid'
    knockInDirection = 'knockInDirection'
    finalCloseDate = 'finalCloseDate'
    dayCloseUnrealizedUSD = 'dayCloseUnrealizedUSD'
    tenor = 'tenor'
    pricingConvention = 'pricingConvention'
    dealableAuto = 'dealableAuto'
    popularity = 'popularity'
    floatingRateOption = 'floatingRateOption'
    tradedNeutralSpotMid = 'tradedNeutralSpotMid'
    hedgeValueType = 'hedgeValueType'
    assetParametersClearingHouse = 'assetParametersClearingHouse'
    disclaimer = 'disclaimer'
    payerFrequency = 'payerFrequency'
    assetParametersOptionStyle = 'assetParametersOptionStyle'
    loanFee = 'loanFee'
    deploymentVersion = 'deploymentVersion'
    buy16bps = 'buy16bps'
    tradeDayCount = 'tradeDayCount'
    transitionPerformancePercentile = 'transitionPerformancePercentile'
    transactionType = 'transactionType'
    priceToSales = 'priceToSales'
    secMasterId = 'secMasterId'
    newIdeasQtd = 'newIdeasQtd'
    subdivisionName = 'subdivisionName'
    adjustedAskPrice = 'adjustedAskPrice'
    fwdPointsMarketAsk = 'fwdPointsMarketAsk'
    factorUniverse = 'factorUniverse'
    arrivalRt = 'arrivalRt'
    internalIndexCalcAgent = 'internalIndexCalcAgent'
    excessMarginValue = 'excessMarginValue'
    transactionCost = 'transactionCost'
    centralBankSwapRate = 'centralBankSwapRate'
    previousNewConfirmed = 'previousNewConfirmed'
    unrealizedVwapPerformanceBps = 'unrealizedVwapPerformanceBps'
    degreeDaysDailyForecast = 'degreeDaysDailyForecast'
    positionAmount = 'positionAmount'
    heatIndexHourlyForecast = 'heatIndexHourlyForecast'
    maRank = 'maRank'
    fxPositioningSource = 'fxPositioningSource'
    vol60d = 'vol60d'
    eventStartDateTime = 'eventStartDateTime'
    impliedVolatilityByDeltaStrike = 'impliedVolatilityByDeltaStrike'
    mqSymbol = 'mqSymbol'
    numTotalUnits = 'numTotalUnits'
    corporateAction = 'corporateAction'
    leg1PriceType = 'leg1PriceType'
    assetParametersPayerRateOption = 'assetParametersPayerRateOption'
    sell20cents = 'sell20cents'
    leg2FixedPaymentCurrency = 'leg2FixedPaymentCurrency'
    gRegionalScore = 'gRegionalScore'
    hardToBorrow = 'hardToBorrow'
    sell5bps = 'sell5bps'
    rollVwap = 'rollVwap'
    wpk = 'wpk'
    bespokeSwap = 'bespokeSwap'
    assetParametersExpirationDate = 'assetParametersExpirationDate'
    countryName = 'countryName'
    carry = 'carry'
    startingDate = 'startingDate'
    loanId = 'loanId'
    onboarded = 'onboarded'
    liquidityScore = 'liquidityScore'
    longRatesContribution = 'longRatesContribution'
    sourceDateSpan = 'sourceDateSpan'
    annYield6Month = 'annYield6Month'
    underlyingDataSetId = 'underlyingDataSetId'
    closeUnadjusted = 'closeUnadjusted'
    valueUnit = 'valueUnit'
    voiceCurveReason = 'voiceCurveReason'
    quantityUnit = 'quantityUnit'
    adjustedLowPrice = 'adjustedLowPrice'
    isMomentum = 'isMomentum'
    longConvictionLarge = 'longConvictionLarge'
    spotTier = 'spotTier'
    oad = 'oad'
    rate = 'rate'
    couponType = 'couponType'
    client = 'client'
    esgDetailedMetric = 'esgDetailedMetric'
    markToRT = 'markToRT'
    convictionList = 'convictionList'
    passiveEtfRatio = 'passiveEtfRatio'
    futureMonthG26 = 'futureMonthG26'
    futureMonthG25 = 'futureMonthG25'
    futureMonthG24 = 'futureMonthG24'
    futureMonthG23 = 'futureMonthG23'
    typeOfReturn = 'typeOfReturn'
    futureMonthG22 = 'futureMonthG22'
    servicingCostLongPnl = 'servicingCostLongPnl'
    excessMarginPercentage = 'excessMarginPercentage'
    futureMonthG21 = 'futureMonthG21'
    totalMild = 'totalMild'
    realizedArrivalPerformanceBps = 'realizedArrivalPerformanceBps'
    precipitationDailyForecastInches = 'precipitationDailyForecastInches'
    exchangeId = 'exchangeId'
    leg2FixedPayment = 'leg2FixedPayment'
    tcmCostHorizon20Day = 'tcmCostHorizon20Day'
    assetClassificationsDigitalAssetIndustry = 'assetClassificationsDigitalAssetIndustry'
    realm = 'realm'
    goneManual = 'goneManual'
    gate = 'gate'
    bid = 'bid'
    hedgeValue = 'hedgeValue'
    isSeasonallyAdjusted = 'isSeasonallyAdjusted'
    orderStartTime = 'orderStartTime'
    isAggressive = 'isAggressive'
    floatingRateDesignatedMaturity = 'floatingRateDesignatedMaturity'
    percentageNearExecutedQuantity = 'percentageNearExecutedQuantity'
    orderId = 'orderId'
    hospitalType = 'hospitalType'
    aggregatePnl = 'aggregatePnl'
    dayCloseRealizedBps = 'dayCloseRealizedBps'
    precipitationHourlyForecast = 'precipitationHourlyForecast'
    forwardPriceNg = 'forwardPriceNg'
    marketCapUSD = 'marketCapUSD'
    auctionFillsPercentage = 'auctionFillsPercentage'
    highPrice = 'highPrice'
    absoluteShares = 'absoluteShares'
    fixedRateDayCountFraction = 'fixedRateDayCountFraction'
    model = 'model'
    unrealizedTwapPerformanceUSD = 'unrealizedTwapPerformanceUSD'
    id = 'id'
    maturity = 'maturity'
    deltaChange = 'deltaChange'
    index = 'index'
    finalIndexLevel = 'finalIndexLevel'
    unrealizedArrivalPerformanceUSD = 'unrealizedArrivalPerformanceUSD'
    icebergSlippage = 'icebergSlippage'
    sell120cents = 'sell120cents'
    futureMonthX26 = 'futureMonthX26'
    assetTypes = 'assetTypes'
    futureMonthX25 = 'futureMonthX25'
    bcid = 'bcid'
    mktPoint = 'mktPoint'
    futureMonthX24 = 'futureMonthX24'
    restrictionStartDate = 'restrictionStartDate'
    touchLiquidityScore = 'touchLiquidityScore'
    futureMonthX23 = 'futureMonthX23'
    futureMonthX22 = 'futureMonthX22'
    factorCategoryId = 'factorCategoryId'
    securityTypeId = 'securityTypeId'
    futureMonthX21 = 'futureMonthX21'
    vintage = 'vintage'
    investmentYtd = 'investmentYtd'
    leg2Notional = 'leg2Notional'
    sell1bps = 'sell1bps'
    sell200cents = 'sell200cents'
    expectedCompletionDate = 'expectedCompletionDate'
    spreadOptionVol = 'spreadOptionVol'
    sell80cents = 'sell80cents'
    impliedRetailPctAdv = 'impliedRetailPctAdv'
    inflationSwapRate = 'inflationSwapRate'
    activeQueries = 'activeQueries'
    sell45bps = 'sell45bps'
    gsLiquidityScore = 'gsLiquidityScore'
    embededOption = 'embededOption'
    chargeInLocalCurrency = 'chargeInLocalCurrency'
    eventSource = 'eventSource'
    qisPermNo = 'qisPermNo'
    settlement = 'settlement'
    shareclassId = 'shareclassId'
    feature2 = 'feature2'
    feature3 = 'feature3'
    settlementCurrency2 = 'settlementCurrency2'
    stsCommoditySector = 'stsCommoditySector'
    exceptionStatus = 'exceptionStatus'
    overnightNewsIntensity = 'overnightNewsIntensity'
    salesCoverage = 'salesCoverage'
    feature1 = 'feature1'
    tcmCostParticipationRate10Pct = 'tcmCostParticipationRate10Pct'
    eventTime = 'eventTime'
    positionSourceName = 'positionSourceName'
    covid19Vaccine = 'covid19Vaccine'
    deliveryDate = 'deliveryDate'
    settlementCurrency1 = 'settlementCurrency1'
    cyclical = 'cyclical'
    interestRate = 'interestRate'
    side = 'side'
    dynamicHybridAggressiveStyle = 'dynamicHybridAggressiveStyle'
    complianceRestrictedStatus = 'complianceRestrictedStatus'
    borrowFee = 'borrowFee'
    everIcu = 'everIcu'
    noWorseThanLevel = 'noWorseThanLevel'
    updateTime = 'updateTime'
    loanSpread = 'loanSpread'
    tcmCostHorizon12Hour = 'tcmCostHorizon12Hour'
    dewPoint = 'dewPoint'
    researchCommission = 'researchCommission'
    buy2bps = 'buy2bps'
    assetClassificationsRiskCountryCode = 'assetClassificationsRiskCountryCode'
    newIdeasMtd = 'newIdeasMtd'
    varSwapByExpiry = 'varSwapByExpiry'
    sellDate = 'sellDate'
    aumStart = 'aumStart'
    fwdEbookRiskDirClientSellOver = 'fwdEbookRiskDirClientSellOver'
    feedbackType = 'feedbackType'
    assetParametersSettlement = 'assetParametersSettlement'
    maxTemperature = 'maxTemperature'
    acquirerShareholderMeetingDate = 'acquirerShareholderMeetingDate'
    cusip8 = 'cusip8'
    countIdeasWtd = 'countIdeasWtd'
    arrivalRtNormalized = 'arrivalRtNormalized'
    reportType = 'reportType'
    sourceURL = 'sourceURL'
    estimatedReturn = 'estimatedReturn'
    tradedFwdPoints = 'tradedFwdPoints'
    high = 'high'
    sourceLastUpdate = 'sourceLastUpdate'
    sunshineForecast = 'sunshineForecast'
    quantityMW = 'quantityMW'
    sell70cents = 'sell70cents'
    sell110cents = 'sell110cents'
    pnodeId = 'pnodeId'
    price1 = 'price1'
    price2 = 'price2'
    referenceRate = 'referenceRate'
    humidityType = 'humidityType'
    prevCloseAsk = 'prevCloseAsk'
    level = 'level'
    impliedVolatilityByExpiration = 'impliedVolatilityByExpiration'
    hurdle = 'hurdle'
    assetParametersFixedRateDayCountFraction = 'assetParametersFixedRateDayCountFraction'
    esMomentumScore = 'esMomentumScore'
    leg1CommodityInstrumentId = 'leg1CommodityInstrumentId'
    leg2Index = 'leg2Index'
    netWeight = 'netWeight'
    portfolioManagers = 'portfolioManagers'
    bosInTicks = 'bosInTicks'
    assetParametersCouponType = 'assetParametersCouponType'
    swapPointsAsk = 'swapPointsAsk'
    expectedResidualQuantity = 'expectedResidualQuantity'
    clientSwapPointsBid = 'clientSwapPointsBid'
    rollDate = 'rollDate'
    dynamicHybridSpeed = 'dynamicHybridSpeed'
    capFloorVol = 'capFloorVol'
    targetQuantity = 'targetQuantity'
    submitter = 'submitter'
    no = 'no'
    notional = 'notional'
    esDisclosurePercentage = 'esDisclosurePercentage'
    closeExecutedQuantityPercentage = 'closeExecutedQuantityPercentage'
    twapRealizedCash = 'twapRealizedCash'
    isOpenAuction = 'isOpenAuction'
    leg1Type = 'leg1Type'
    wetBulbTempHourlyForecast = 'wetBulbTempHourlyForecast'
    cleanupPrice = 'cleanupPrice'
    externalRejectReason = 'externalRejectReason'
    total = 'total'
    filledNotionalUSD = 'filledNotionalUSD'
    assetId = 'assetId'
    blockTradeElectionIndicator = 'blockTradeElectionIndicator'
    testStatus = 'testStatus'
    mktType = 'mktType'
    covidDisrupted = 'covidDisrupted'
    lastUpdatedTime = 'lastUpdatedTime'
    yield30Day = 'yield30Day'
    optionPutPremium = 'optionPutPremium'
    buy28bps = 'buy28bps'
    proportionOfRisk = 'proportionOfRisk'
    futureMonthK23 = 'futureMonthK23'
    futureMonthK22 = 'futureMonthK22'
    futureMonthK21 = 'futureMonthK21'
    primaryEntityId = 'primaryEntityId'
    cross = 'cross'
    ideaStatus = 'ideaStatus'
    inCode = 'inCode'
    contractSubtype = 'contractSubtype'
    sri = 'sri'
    fxForecast = 'fxForecast'
    fixingTimeLabel = 'fixingTimeLabel'
    isETF = 'isETF'
    _100 = '100'
    _101 = '101'
    _102 = '102'
    _103 = '103'
    _104 = '104'
    fillId = 'fillId'
    excessReturns = 'excessReturns'
    _105 = '105'
    _106 = '106'
    dollarReturn = 'dollarReturn'
    orderInLimit = 'orderInLimit'
    expiryTime = 'expiryTime'
    _107 = '107'
    returnOnEquity = 'returnOnEquity'
    _108 = '108'
    _109 = '109'
    futureMonthK26 = 'futureMonthK26'
    futureMonthK25 = 'futureMonthK25'
    futureMonthK24 = 'futureMonthK24'
    restrictionEndDate = 'restrictionEndDate'
    queueInLotsDescription = 'queueInLotsDescription'
    volumeLimit = 'volumeLimit'
    objective = 'objective'
    navPrice = 'navPrice'
    leg1UnderlyingAsset = 'leg1UnderlyingAsset'
    _110 = '110'
    bbgid = 'bbgid'
    _111 = '111'
    _112 = '112'
    _113 = '113'
    privatePlacementType = 'privatePlacementType'
    _114 = '114'
    hedgeNotional = 'hedgeNotional'
    _115 = '115'
    dailyReturn = 'dailyReturn'
    _116 = '116'
    askLow = 'askLow'
    intendedPRate = 'intendedPRate'
    _117 = '117'
    _118 = '118'
    _119 = '119'
    expiry = 'expiry'
    assetParametersIndexFamily = 'assetParametersIndexFamily'
    avgMonthlyYield = 'avgMonthlyYield'
    periodDirection = 'periodDirection'
    prevRptId = 'prevRptId'
    earningsPerShare = 'earningsPerShare'
    strikePercentage = 'strikePercentage'
    esProductImpactPercentile = 'esProductImpactPercentile'
    vwapRealizedCash = 'vwapRealizedCash'
    parAssetSwapSpread1m = 'parAssetSwapSpread1m'
    prevCloseBid = 'prevCloseBid'
    minimumIncrement = 'minimumIncrement'
    tcmCostHorizon16Day = 'tcmCostHorizon16Day'
    investmentMtd = 'investmentMtd'
    settlementDate = 'settlementDate'
    weightedAverageMidNormalized = 'weightedAverageMidNormalized'
    _120 = '120'
    windowLength = 'windowLength'
    _121 = '121'
    _122 = '122'
    salesPerShare = 'salesPerShare'
    _123 = '123'
    _124 = '124'
    _125 = '125'
    unadjustedClose = 'unadjustedClose'
    _126 = '126'
    _127 = '127'
    _128 = '128'
    _129 = '129'
    loanDate = 'loanDate'
    matchedMaturitySwapSpread1m = 'matchedMaturitySwapSpread1m'
    collateralPercentageActual = 'collateralPercentageActual'
    vwapInLimitUnrealizedBps = 'vwapInLimitUnrealizedBps'
    rSquared = 'rSquared'
    metricValue = 'metricValue'
    autoExecState = 'autoExecState'
    totalRecovered = 'totalRecovered'
    relativeReturnYtd = 'relativeReturnYtd'
    _130 = '130'
    tickServer = 'tickServer'
    _131 = '131'
    _132 = '132'
    _133 = '133'
    clientOutrightAsk = 'clientOutrightAsk'
    _134 = '134'
    cumulativeVolumeInPercentage = 'cumulativeVolumeInPercentage'
    _135 = '135'
    underlyingRic = 'underlyingRic'
    _136 = '136'
    _137 = '137'
    _138 = '138'
    _139 = '139'
    realTimeRestrictionStatus = 'realTimeRestrictionStatus'
    tradeType = 'tradeType'
    settlementType = 'settlementType'
    netChange = 'netChange'
    percentOfIssueOutstanding = 'percentOfIssueOutstanding'
    numberOfUnderliers = 'numberOfUnderliers'
    swapType = 'swapType'
    forecastType = 'forecastType'
    leg1Notional = 'leg1Notional'
    sellSettleDate = 'sellSettleDate'
    _140 = '140'
    _141 = '141'
    _142 = '142'
    _143 = '143'
    _144 = '144'
    _145 = '145'
    _146 = '146'
    _147 = '147'
    newIdeasYtd = 'newIdeasYtd'
    managementFee = 'managementFee'
    _148 = '148'
    _149 = '149'
    parAssetSwapSpread3m = 'parAssetSwapSpread3m'
    sell36bps = 'sell36bps'
    matchedMaturitySwapSpread3m = 'matchedMaturitySwapSpread3m'
    sourceId = 'sourceId'
    country = 'country'
    optionPremiumCurrency = 'optionPremiumCurrency'
    vwap = 'vwap'
    touchSpreadScore = 'touchSpreadScore'
    lastRebalanceDate = 'lastRebalanceDate'
    ratingSecondHighest = 'ratingSecondHighest'
    sell24bps = 'sell24bps'
    _150 = '150'
    _151 = '151'
    _152 = '152'
    frequency = 'frequency'
    _153 = '153'
    _154 = '154'
    activityId = 'activityId'
    _155 = '155'
    estimatedImpact = 'estimatedImpact'
    sell35cents = 'sell35cents'
    _156 = '156'
    loanSpreadBucket = 'loanSpreadBucket'
    _157 = '157'
    _158 = '158'
    coronavirusGlobalActivityTracker = 'coronavirusGlobalActivityTracker'
    _159 = '159'
    underlyers = 'underlyers'
    assetParametersPricingLocation = 'assetParametersPricingLocation'
    eventDescription = 'eventDescription'
    icebergMaxSize = 'icebergMaxSize'
    assetParametersCoupon = 'assetParametersCoupon'
    details = 'details'
    sector = 'sector'
    mktFwdPointAsk = 'mktFwdPointAsk'
    avgBedUtilRate = 'avgBedUtilRate'
    buy20bps = 'buy20bps'
    indexLevel = 'indexLevel'
    epidemic = 'epidemic'
    mctr = 'mctr'
    exchangeTime = 'exchangeTime'
    historicalClose = 'historicalClose'
    fipsCode = 'fipsCode'
    _160 = '160'
    chargeInQuoteConvention = 'chargeInQuoteConvention'
    _161 = '161'
    buy32bps = 'buy32bps'
    _162 = '162'
    _163 = '163'
    ideaId = 'ideaId'
    commentStatus = 'commentStatus'
    marginalCost = 'marginalCost'
    _164 = '164'
    _165 = '165'
    _166 = '166'
    _167 = '167'
    _168 = '168'
    clientWeight = 'clientWeight'
    _169 = '169'
    leg1DeliveryPoint = 'leg1DeliveryPoint'
    sell5cents = 'sell5cents'
    liqWkly = 'liqWkly'
    unrealizedTwapPerformanceBps = 'unrealizedTwapPerformanceBps'
    region = 'region'
    temperatureHour = 'temperatureHour'
    upperBound = 'upperBound'
    sell55cents = 'sell55cents'
    spreadToBenchmark = 'spreadToBenchmark'
    _170 = '170'
    _171 = '171'
    numPediIcuBeds = 'numPediIcuBeds'
    _172 = '172'
    bidYield = 'bidYield'
    _173 = '173'
    assetParametersStrikePrice = 'assetParametersStrikePrice'
    _174 = '174'
    expectedResidual = 'expectedResidual'
    _175 = '175'
    fairValueGapPercent = 'fairValueGapPercent'
    _176 = '176'
    optionPremium = 'optionPremium'
    _177 = '177'
    _178 = '178'
    _179 = '179'
    ownerName = 'ownerName'
    parAssetSwapSpread6m = 'parAssetSwapSpread6m'
    zScore = 'zScore'
    sell12bps = 'sell12bps'
    eventStartTime = 'eventStartTime'
    matchedMaturitySwapSpread6m = 'matchedMaturitySwapSpread6m'
    turnover = 'turnover'
    priceSpotTargetUnit = 'priceSpotTargetUnit'
    coverage = 'coverage'
    gPercentile = 'gPercentile'
    _180 = '180'
    rvtAdj = 'rvtAdj'
    _181 = '181'
    _182 = '182'
    cloudCoverHourlyForecast = 'cloudCoverHourlyForecast'
    _183 = '183'
    assetParametersPayerSpread = 'assetParametersPayerSpread'
    _184 = '184'
    lendingFundNav = 'lendingFundNav'
    sourceOriginalCategory = 'sourceOriginalCategory'
    percentCloseExecutionQuantity = 'percentCloseExecutionQuantity'
    _185 = '185'
    latestExecutionTime = 'latestExecutionTime'
    _186 = '186'
    _187 = '187'
    arrivalMidRealizedBps = 'arrivalMidRealizedBps'
    _188 = '188'
    _189 = '189'
    location = 'location'
    scenarioId = 'scenarioId'
    terminationTenor = 'terminationTenor'
    queueClockTime = 'queueClockTime'
    discretionLowerBound = 'discretionLowerBound'
    tcmCostParticipationRate50Pct = 'tcmCostParticipationRate50Pct'
    ratingLinear = 'ratingLinear'
    previousCloseUnrealizedBps = 'previousCloseUnrealizedBps'
    _190 = '190'
    _191 = '191'
    subAssetClassForOtherCommodity = 'subAssetClassForOtherCommodity'
    _192 = '192'
    forwardPrice = 'forwardPrice'
    _193 = '193'
    type = 'type'
    fwdPointsMarketBid = 'fwdPointsMarketBid'
    _194 = '194'
    strikeRef = 'strikeRef'
    _195 = '195'
    _196 = '196'
    _197 = '197'
    cumulativePnl = 'cumulativePnl'
    _198 = '198'
    shortTenor = 'shortTenor'
    sell28bps = 'sell28bps'
    fundClass = 'fundClass'
    _199 = '199'
    unadjustedVolume = 'unadjustedVolume'
    buy36bps = 'buy36bps'
    positionIdx = 'positionIdx'
    cvaDollarChargeBid = 'cvaDollarChargeBid'
    midZSpread = 'midZSpread'
    windChillHourlyForecast = 'windChillHourlyForecast'
    secName = 'secName'
    impliedVolatilityByRelativeStrike = 'impliedVolatilityByRelativeStrike'
    assetParametersIndex2Tenor = 'assetParametersIndex2Tenor'
    percentADV = 'percentADV'
    referenceRateUSD = 'referenceRateUSD'
    leg1TotalNotional = 'leg1TotalNotional'
    contract = 'contract'
    nvtAdj90 = 'nvtAdj90'
    paymentFrequency1 = 'paymentFrequency1'
    paymentFrequency2 = 'paymentFrequency2'
    bespoke = 'bespoke'
    repoTenor = 'repoTenor'
    sell15cents = 'sell15cents'
    quoteId = 'quoteId'
    investmentQtd = 'investmentQtd'
    openToSMA = 'openToSMA'
    heatIndexForecast = 'heatIndexForecast'
    ratingStandardAndPoors = 'ratingStandardAndPoors'
    qualityStars = 'qualityStars'
    leg2FloatingIndex = 'leg2FloatingIndex'
    sourceTicker = 'sourceTicker'
    primaryVwapUnrealizedBps = 'primaryVwapUnrealizedBps'
    assetParametersCreditIndexSeries = 'assetParametersCreditIndexSeries'
    gsid = 'gsid'
    lendingFund = 'lendingFund'
    assetClassificationsDigitalAssetSubsector = 'assetClassificationsDigitalAssetSubsector'
    sensitivity = 'sensitivity'
    clientSwapPointsAsk = 'clientSwapPointsAsk'
    embeddedOptionType = 'embeddedOptionType'
    domainsData = 'domainsData'
    dayCount = 'dayCount'
    sell16bps = 'sell16bps'
    relativeBreakEvenInflationChange = 'relativeBreakEvenInflationChange'
    sell25cents = 'sell25cents'
    varSwap = 'varSwap'
    buy5point5bps = 'buy5point5bps'
    blockLargeNotional = 'blockLargeNotional'
    sell2point5bps = 'sell2point5bps'
    capacity = 'capacity'
    sectorsRaw = 'sectorsRaw'
    chargeInDollars = 'chargeInDollars'
    primaryVwapInLimit = 'primaryVwapInLimit'
    shareclassPrice = 'shareclassPrice'
    fwdEbookRiskDirClientBuyUnder = 'fwdEbookRiskDirClientBuyUnder'
    tradeSize = 'tradeSize'
    priceSpotEntryValue = 'priceSpotEntryValue'
    buy8point5bps = 'buy8point5bps'
    symbolDimensions = 'symbolDimensions'
    buy24bps = 'buy24bps'
    auctionCloseQuantity = 'auctionCloseQuantity'
    sidePocket = 'sidePocket'
    observation = 'observation'
    optionTypeSDR = 'optionTypeSDR'
    isEntity = 'isEntity'
    scenarioGroupId = 'scenarioGroupId'
    averageImpliedVariance = 'averageImpliedVariance'
    avgTradeRateDescription = 'avgTradeRateDescription'
    fraction = 'fraction'
    assetCountShort = 'assetCountShort'
    collateralPercentageRequired = 'collateralPercentageRequired'
    spotMarketAsk = 'spotMarketAsk'
    sell5point5bps = 'sell5point5bps'
    date = 'date'
    zipCode = 'zipCode'
    totalStdReturnSinceInception = 'totalStdReturnSinceInception'
    sourceCategory = 'sourceCategory'
    volumeUnadjusted = 'volumeUnadjusted'
    passiveRatio = 'passiveRatio'
    priceToEarnings = 'priceToEarnings'
    orderDepth = 'orderDepth'
    annYield3Month = 'annYield3Month'
    netFlowStd = 'netFlowStd'
    eZeroPriceWhenTraded = 'eZeroPriceWhenTraded'
    assetParametersFeeCurrency = 'assetParametersFeeCurrency'
    encodedStats = 'encodedStats'
    buy5bps = 'buy5bps'
    runTime = 'runTime'
    askSize = 'askSize'
    absoluteReturnMtd = 'absoluteReturnMtd'
    std30DaysUnsubsidizedYield = 'std30DaysUnsubsidizedYield'
    assetParametersReceiverSpread = 'assetParametersReceiverSpread'
    resource = 'resource'
    averageRealizedVolatility = 'averageRealizedVolatility'
    traceAdvBuy = 'traceAdvBuy'
    newConfirmed = 'newConfirmed'
    tax = 'tax'
    sell8bps = 'sell8bps'
    bidPrice = 'bidPrice'
    optionCallPremium = 'optionCallPremium'
    sell8point5bps = 'sell8point5bps'
    targetPriceUnrealizedBps = 'targetPriceUnrealizedBps'
    clientSpotBid = 'clientSpotBid'
    assetParametersCallCurrency = 'assetParametersCallCurrency'
    esNumericPercentile = 'esNumericPercentile'
    leg2UnderlyingAsset = 'leg2UnderlyingAsset'
    csaTerms = 'csaTerms'
    relativePayoffMtd = 'relativePayoffMtd'
    dailyNetShareholderFlows = 'dailyNetShareholderFlows'
    buy2point5bps = 'buy2point5bps'
    cai = 'cai'
    executedNotionalUSD = 'executedNotionalUSD'
    systemTime = 'systemTime'
    totalHomeIsolation = 'totalHomeIsolation'
    stationName = 'stationName'
    passPct = 'passPct'
    openingReport = 'openingReport'
    eventTimestamp = 'eventTimestamp'
    tcm = 'tcm'
    midcurveAtmFwdRate = 'midcurveAtmFwdRate'
    precipitationForecast = 'precipitationForecast'
    equityRiskPremiumIndex = 'equityRiskPremiumIndex'
    fatalitiesUnderlyingConditionsUnknown = 'fatalitiesUnderlyingConditionsUnknown'
    tradeDate = 'tradeDate'
    buy12bps = 'buy12bps'
    clearingHouse = 'clearingHouse'
    dayCloseUnrealizedBps = 'dayCloseUnrealizedBps'
    stsRatesMaturity = 'stsRatesMaturity'
    stsIncludeSstkAnalytics = 'stsIncludeSstkAnalytics'
    nonOwnerId = 'nonOwnerId'
    dividendsPerShare = 'dividendsPerShare'
    liqDly = 'liqDly'
    contributorRole = 'contributorRole'
    totalFatalities = 'totalFatalities'
    internalRejectReason = 'internalRejectReason'
    adjustedClose = 'adjustedClose'
    averageValue = 'averageValue'
    avgInterestRate = 'avgInterestRate'
    basisDuration = 'basisDuration'
    bestMonthDate = 'bestMonthDate'
    bloombergTicker = 'bloombergTicker'
    capexDepreciation = 'capexDepreciation'
    capexSales = 'capexSales'
    cashConversion = 'cashConversion'
    category = 'category'
    convexity = 'convexity'
    countryCode = 'countryCode'
    croci = 'croci'
    currentValue = 'currentValue'
    dacf = 'dacf'
    dailyVolatility = 'dailyVolatility'
    divYield = 'divYield'
    dpsGrowth = 'dpsGrowth'
    drawdownOverReturn = 'drawdownOverReturn'
    ebitdaGrowth = 'ebitdaGrowth'
    ebitdaMargin = 'ebitdaMargin'
    ebitGrowth = 'ebitGrowth'
    ebitMargin = 'ebitMargin'
    evGci = 'evGci'
    fcfConversion = 'fcfConversion'
    fcfYield = 'fcfYield'
    gci = 'gci'
    grossProfTotAssets = 'grossProfTotAssets'
    historicCPR = 'historicCPR'
    incrementalMargin = 'incrementalMargin'
    industry = 'industry'
    informationRatio = 'informationRatio'
    interestCover = 'interestCover'
    lastChange = 'lastChange'
    lastChangePct = 'lastChangePct'
    lastDate = 'lastDate'
    lastValue = 'lastValue'
    liborMatchedMaturitySwap = 'liborMatchedMaturitySwap'
    liborOAS = 'liborOAS'
    liborProceedsASW = 'liborProceedsASW'
    liborzSpread = 'liborzSpread'
    manEarningGrowthMeas = 'manEarningGrowthMeas'
    marginalRiskContribution = 'marginalRiskContribution'
    maxDrawdown = 'maxDrawdown'
    netDebtEbitda = 'netDebtEbitda'
    netDebtEquity = 'netDebtEquity'
    niGrowth = 'niGrowth'
    niMargin = 'niMargin'
    oisMatchedMaturitySwap = 'oisMatchedMaturitySwap'
    oisProceedsASW = 'oisProceedsASW'
    oiszSpread = 'oiszSpread'
    optionStyle = 'optionStyle'
    payup = 'payup'
    preTaxProfitGrowth = 'preTaxProfitGrowth'
    riskPremiaStyles = 'riskPremiaStyles'
    roce = 'roce'
    rolldown = 'rolldown'
    salesGrowth = 'salesGrowth'
    sharpeRatio = 'sharpeRatio'
    totalDebtCapital = 'totalDebtCapital'
    totalDebtTotalAsset = 'totalDebtTotalAsset'
    totalReturn = 'totalReturn'
    unleveredFcfYield = 'unleveredFcfYield'
    worstMonthDate = 'worstMonthDate'    


class FiniteDifferenceMethod(EnumBase, Enum):    
    
    """Direction and dimension of finite difference"""

    Up = 'Up'
    Centered = 'Centered'
    Down = 'Down'
    CenteredSecondOrder = 'CenteredSecondOrder'    


class Format(EnumBase, Enum):    
    
    """Alternative format for data to be returned in"""

    Json = 'Json'
    Excel = 'Excel'
    MessagePack = 'MessagePack'
    Pdf = 'Pdf'    


class FrequencyInterval(EnumBase, Enum):    
    
    """Frequency interval."""

    Weekly = 'Weekly'
    Monthly = 'Monthly'
    Quarterly = 'Quarterly'
    Annually = 'Annually'    


class InOut(EnumBase, Enum):    
    
    In = 'In'
    Out = 'Out'    


class IndexCalculationType(EnumBase, Enum):    
    
    """Quote type that is used for the bond price"""

    Price_Return = 'Price Return'    


class IndexNotTradingReasons(EnumBase, Enum):    
    
    """Reasons the index was not traded"""

    Cost = 'Cost'
    Client_does_not_like_the_construction = 'Client does not like the construction'
    Basket_created_prematurely = 'Basket created prematurely'
    Economics_of_the_basket_changed__client_no_longer_interested_in_trading = 'Economics of the basket changed: client no longer interested in trading'
    GS_booking_OVER_operational_issues = 'GS booking/operational issues'
    _ = ''    


class KnockoutConvention(EnumBase, Enum):    
    
    """Knockout convention"""

    Continuous = 'Continuous'
    Brazil = 'Brazil'
    INR = 'INR'
    Korean = 'Korean'
    Malaysia = 'Malaysia'
    Philippines = 'Philippines'
    Taipei = 'Taipei'    


class LiquidityMeasure(EnumBase, Enum):    
    
    """A list of the different liquidity measures to choose from."""

    Summary = 'Summary'
    Constituent_Transaction_Costs = 'Constituent Transaction Costs'
    Constituents = 'Constituents'
    Largest_Holdings_By_Weight = 'Largest Holdings By Weight'
    Least_Liquid_Holdings = 'Least Liquid Holdings'
    ADV_Percent_Buckets = 'ADV Percent Buckets'
    Market_Cap_Buckets = 'Market Cap Buckets'
    Region_Buckets = 'Region Buckets'
    Country_Buckets = 'Country Buckets'
    Sector_Buckets = 'Sector Buckets'
    Industry_Buckets = 'Industry Buckets'
    Currency_Buckets = 'Currency Buckets'
    Risk_Buckets = 'Risk Buckets'
    Factor_Risk_Buckets = 'Factor Risk Buckets'
    Exposure_Buckets = 'Exposure Buckets'
    Factor_Exposure_Buckets = 'Factor Exposure Buckets'
    Percent_Of_Trade_Complete_Over_Time = 'Percent Of Trade Complete Over Time'
    Execution_Cost_With_Different_Time_Horizons = 'Execution Cost With Different Time Horizons'
    Participation_Rate_With_Different_Time_Horizons = 'Participation Rate With Different Time Horizons'
    Risk_With_Different_Time_Horizons = 'Risk With Different Time Horizons'
    Historical_ADV_Percent_Curve = 'Historical ADV Percent Curve'
    Time_Series_Data = 'Time Series Data'    


class LongShort(EnumBase, Enum):    
    
    """Client long or short on tarf"""

    Long = 'Long'
    Short = 'Short'    


class MarketBehaviour(EnumBase, Enum):    
    
    ContraintsBased = 'ContraintsBased'
    Calibrated = 'Calibrated'    


class MarketDataFrequency(EnumBase, Enum):    
    
    Real_Time = 'Real Time'
    End_Of_Day = 'End Of Day'    


class MarketDataShockType(EnumBase, Enum):    
    
    """Market data shock type"""

    Absolute = 'Absolute'
    Proportional = 'Proportional'
    Invalid = 'Invalid'
    Override = 'Override'
    StdDev = 'StdDev'
    AutoDefault = 'AutoDefault'
    CSWFFR = 'CSWFFR'
    StdVolFactor = 'StdVolFactor'
    StdVolFactorProportional = 'StdVolFactorProportional'    


class MarketDataVendor(EnumBase, Enum):    
    
    Goldman_Sachs = 'Goldman Sachs'
    Thomson_Reuters = 'Thomson Reuters'
    Solactive = 'Solactive'
    Bloomberg = 'Bloomberg'
    Axioma = 'Axioma'
    Goldman_Sachs_Prime_Services = 'Goldman Sachs Prime Services'
    Goldman_Sachs_Global_Investment_Research = 'Goldman Sachs Global Investment Research'
    National_Weather_Service = 'National Weather Service'
    WM = 'WM'
    Hedge_Fund_Research__Inc_ = 'Hedge Fund Research, Inc.'
    London_Stock_Exchange = 'London Stock Exchange'
    Goldman_Sachs_MDFarm = 'Goldman Sachs MDFarm'
    PredictIt = 'PredictIt'
    Iowa_Electronic_Markets = 'Iowa Electronic Markets'
    RealClearPolitics = 'RealClearPolitics'
    _538 = '538'
    FiveThirtyEight = 'FiveThirtyEight'
    Opinium = 'Opinium'
    YouGov = 'YouGov'
    MorningStar = 'MorningStar'
    Survation = 'Survation'
    Survation__YouGov = 'Survation, YouGov'
    European_Centre_for_Disease_Prevention_and_Control = 'European Centre for Disease Prevention and Control'
    Centers_for_Disease_Control_and_Prevention = 'Centers for Disease Control and Prevention'
    Johns_Hopkins_University = 'Johns Hopkins University'
    Google = 'Google'
    National_Health_Service = 'National Health Service'
    World_Health_Organization = 'World Health Organization'
    Wikipedia = 'Wikipedia'
    StarSchema = 'StarSchema'
    Covid_Working_Group = 'Covid Working Group'
    CovidTracking = 'CovidTracking'
    Bing = 'Bing'
    FRED = 'FRED'
    Institute_for_Health_Metrics_and_Evaluation = 'Institute for Health Metrics and Evaluation'
    Refinitiv = 'Refinitiv'
    Goldman_Sachs_Global_Investment_Research__Refinitiv = 'Goldman Sachs Global Investment Research, Refinitiv'
    EPFR = 'EPFR'
    Coin_Metrics = 'Coin Metrics'
    MSCI = 'MSCI'
    MuniNet = 'MuniNet'
    Rearc_via_AWS_Data_Exchange = 'Rearc via AWS Data Exchange'
    Bank_of_Japan = 'Bank of Japan'
    Wolfe_Research = 'Wolfe Research'
    Qontigo = 'Qontigo'
    Quant_Insight = 'Quant Insight'
    FactSet_via_AWS_Data_Exchange = 'FactSet via AWS Data Exchange'
    Rearc = 'Rearc'
    FactSet = 'FactSet'
    WorldScope = 'WorldScope'
    GS_Muni = 'GS Muni'
    BlackRock = 'BlackRock'
    S3_Partners = 'S3 Partners'
    Turnleaf_Analytics = 'Turnleaf Analytics'
    Alpharoc = 'Alpharoc'
    LSEG = 'LSEG'
    ETF_GLobal = 'ETF GLobal'
    Northfield = 'Northfield'
    Haver_Analytics = 'Haver Analytics'
    Fineon = 'Fineon'
    ICE = 'ICE'
    CME = 'CME'
    Cboe = 'Cboe'
    Rose_AI = 'Rose.AI'
    QuantCube = 'QuantCube'
    Mkt_MediaStats = 'Mkt MediaStats'
    Cognitive_Credit = 'Cognitive Credit'
    TP_Icap = 'TP Icap'
    Kalshi = 'Kalshi'    


class NewOrUnwind(EnumBase, Enum):    
    
    """New or unwnd of product"""

    New = 'New'
    Unwind = 'Unwind'
    Non_Standard = 'Non-Standard'    


class NotionalOrStrike(EnumBase, Enum):    
    
    """Notional or Strke on target adjustment"""

    Notional = 'Notional'
    Strike = 'Strike'
    NA = 'NA'    


class OptionExerciseStyle(EnumBase, Enum):    
    
    """How the option is exercised (e.g. Auto, Manual)"""

    Auto = 'Auto'
    Manual = 'Manual'    


class OptionExpiryType(EnumBase, Enum):    
    
    _1m = '1m'
    _2m = '2m'
    _3m = '3m'
    _4m = '4m'
    _5m = '5m'
    _6m = '6m'    


class OptionSettlementMethod(EnumBase, Enum):    
    
    """How the option is settled (e.g. Cash, Physical)"""

    Cash = 'Cash'
    Physical = 'Physical'
    ElectDfltCash = 'ElectDfltCash'
    ElectDfltPhys = 'ElectDfltPhys'
    NetShares = 'NetShares'    


class OptionStrikeType(EnumBase, Enum):    
    
    Relative = 'Relative'
    Delta = 'Delta'    


class OptionStyle(EnumBase, Enum):    
    
    """Option Exercise Style"""

    European = 'European'
    American = 'American'
    Bermudan = 'Bermudan'
    Asian = 'Asian'    


class OptionType(EnumBase, Enum):    
    
    """Option Type"""

    Call = 'Call'
    Put = 'Put'
    Forward = 'Forward'
    Binary_Call = 'Binary Call'
    Binary_Put = 'Binary Put'
    Digital_Call = 'Digital Call'
    Digital_Put = 'Digital Put'    


class PCOActionType(EnumBase, Enum):    
    
    """Types of PCO Actions"""

    Generate_Orders = 'Generate Orders'
    Update_Parameters = 'Update Parameters'
    Update_Client_Data = 'Update Client Data'
    Update_Open_Hedge_Notional = 'Update Open Hedge Notional'
    Add_Order = 'Add Order'    


class PCOCurrencyType(EnumBase, Enum):    
    
    """Currency Type Options for PCO"""

    Exposure = 'Exposure'
    Base = 'Base'
    Local = 'Local'    


class PCOOrigin(EnumBase, Enum):    
    
    """Origin of PCO Report"""

    PCOGui = 'PCOGui'
    PCOBackend = 'PCOBackend'    


class ParameterRender(EnumBase, Enum):    
    
    """Enum listing supported column definition render types"""

    bar = 'bar'
    boxplot = 'boxplot'
    chart = 'chart'
    color = 'color'
    default = 'default'
    direction = 'direction'
    heatmap = 'heatmap'
    hidden = 'hidden'
    multiColumnHeatmap = 'multiColumnHeatmap'
    progress = 'progress'
    range = 'range'
    scale = 'scale'
    simpleCandlestick = 'simpleCandlestick'
    sparkline = 'sparkline'
    stackedBarChart = 'stackedBarChart'
    text = 'text'
    treemap = 'treemap'
    triColor = 'triColor'    


class PayReceive(EnumBase, Enum):    
    
    """Pay or receive fixed"""

    Pay = 'Pay'
    Payer = 'Payer'
    Receive = 'Receive'
    Receiver = 'Receiver'
    Straddle = 'Straddle'
    Rec = 'Rec'    


class PaymentFrequency(EnumBase, Enum):    
    
    Every_Return = 'Every Return'
    Maturity = 'Maturity'    


class PayoutType(EnumBase, Enum):    
    
    """Delayed or Immediate payout"""

    Delayed = 'Delayed'
    Immediate = 'Immediate'    


class Period(EnumBase, Enum):    
    
    """A coding scheme to define a period corresponding to a quantity amount"""

    Month = 'Month'
    Quarter = 'Quarter'
    Hour = 'Hour'
    Day = 'Day'
    BusinessDay = 'BusinessDay'    


class PositionSetWeightingStrategy(EnumBase, Enum):    
    
    """Strategy used to price the position set."""

    Equal = 'Equal'
    Market_Capitalization = 'Market Capitalization'
    Quantity = 'Quantity'
    Weight = 'Weight'
    Notional = 'Notional'    


class PositionSourceType(EnumBase, Enum):    
    
    """Source object for position data"""

    Portfolio = 'Portfolio'
    Asset = 'Asset'
    Backtest = 'Backtest'
    RiskRequest = 'RiskRequest'
    Hedge = 'Hedge'    


class PricingLocation(EnumBase, Enum):    
    
    """Based on the location of the exchange. Called 'Native Region' in SecDB"""

    NYC = 'NYC'
    LDN = 'LDN'
    TKO = 'TKO'
    HKG = 'HKG'    


class PrincipalExchange(EnumBase, Enum):    
    
    """How principal is exchanged"""

    _None = 'None'
    Both = 'Both'
    First = 'First'
    Last = 'Last'    


class ProductCode(EnumBase, Enum):    
    
    """Override the clearing destination/symbol"""

    CME__BB = 'CME::BB'
    CME__BK = 'CME::BK'
    CME__BY = 'CME::BY'
    CME__BZ = 'CME::BZ'
    CME__CL = 'CME::CL'
    CME__CL_BZ = 'CME::CL-BZ'
    CME__CS = 'CME::CS'
    CME__CY = 'CME::CY'
    CME__HK = 'CME::HK'
    CME__HO = 'CME::HO'
    CME__HOB = 'CME::HOB'
    CME__HO_CL = 'CME::HO-CL'
    CME__MP = 'CME::MP'
    CME__NG = 'CME::NG'
    CME__NLS = 'CME::NLS'
    CME__RB = 'CME::RB'
    CME__RBB = 'CME::RBB'
    CME__RB_BZ = 'CME::RB-BZ'
    CME__RB_CL = 'CME::RB-CL'
    CME__RH = 'CME::RH'
    CME__RL = 'CME::RL'
    CME__RM = 'CME::RM'
    CME__WS = 'CME::WS'
    CME_ICE__RB_B = 'CME-ICE::RB-B'
    ICE__B = 'ICE::B'
    ICE__BNB = 'ICE::BNB'
    ICE__BTD = 'ICE::BTD'
    ICE__G = 'ICE::G'
    ICE__G_B = 'ICE::G-B'
    ICE__HBT = 'ICE::HBT'
    ICE__HNG = 'ICE::HNG'
    ICE__HOF = 'ICE::HOF'
    ICE__I = 'ICE::I'
    ICE__N = 'ICE::N'
    ICE__N_B = 'ICE::N-B'
    ICE__O = 'ICE::O'
    ICE__O_B = 'ICE::O-B'
    ICE__R = 'ICE::R'
    ICE__RBR = 'ICE::RBR'
    ICE__T = 'ICE::T'
    ICE__T_B = 'ICE::T-B'
    ICE__ULA = 'ICE::ULA'
    ICE__ULC = 'ICE::ULC'
    ICE__ULD = 'ICE::ULD'
    ICE__ULM = 'ICE::ULM'
    ICE__WTB = 'ICE::WTB'
    LME__MAL = 'LME::MAL'
    LME__MNI = 'LME::MNI'
    LME__MPB = 'LME::MPB'
    LME__MZN = 'LME::MZN'
    OTC__BRT = 'OTC::BRT'
    OTC__GO = 'OTC::GO'
    OTC__GO_BRT = 'OTC::GO-BRT'
    OTC__HO = 'OTC::HO'
    OTC__HO_BRT = 'OTC::HO-BRT'
    OTC__HO_GO = 'OTC::HO-GO'
    OTC__HO_WTI = 'OTC::HO-WTI'
    OTC__MAL = 'OTC::MAL'
    OTC__MNI = 'OTC::MNI'
    OTC__MPB = 'OTC::MPB'
    OTC__MZN = 'OTC::MZN'
    OTC__NG = 'OTC::NG'
    OTC__RB = 'OTC::RB'
    OTC__RB_BRT = 'OTC::RB-BRT'
    OTC__RB_HO = 'OTC::RB-HO'
    OTC__RB_WTI = 'OTC::RB-WTI'
    OTC__WTI = 'OTC::WTI'
    OTC__WTI_BRT = 'OTC::WTI-BRT'    


class ProductGroup(EnumBase, Enum):    
    
    """Commod Physicals Product Group"""

    Metal_Physical = 'Metal Physical'
    Emissions_Physical = 'Emissions Physical'    


class ProductType(EnumBase, Enum):    
    
    """Product type of basket"""

    Flow = 'Flow'
    MPS = 'MPS'
    PWM = 'PWM'
    Volatility = 'Volatility'
    Single_Stock = 'Single Stock'
    Indexified_Basket = 'Indexified Basket'    


class QuoteType(EnumBase, Enum):    
    
    """Quote type that is used for the bond price"""

    Dirty_Price = 'Dirty Price'
    Clean_Price = 'Clean Price'
    BM_Spread = 'BM Spread'
    Yield = 'Yield'
    Z_Spread = 'Z-Spread'
    G_Spread = 'G-Spread'
    TRS = 'TRS'
    TRS_w_OVER__Funding = 'TRS w/ Funding'
    TRS_w_OVER__Full_Funding = 'TRS w/ Full Funding'    


class Region(EnumBase, Enum):    
    
    """Regional classification for the asset"""

    _ = ''
    Americas = 'Americas'
    Asia = 'Asia'
    EM = 'EM'
    Europe = 'Europe'
    Global = 'Global'    


class ReportJobPriority(EnumBase, Enum):    
    
    """Report job priority."""

    High = 'High'
    Normal = 'Normal'    


class ReportMeasures(EnumBase, Enum):    
    
    """Enums for measures to be outputted for the report"""

    _ = ''
    pnl = 'pnl'
    longExposure = 'longExposure'
    shortExposure = 'shortExposure'
    assetCount = 'assetCount'
    turnover = 'turnover'
    assetCountLong = 'assetCountLong'
    assetCountShort = 'assetCountShort'
    netExposure = 'netExposure'
    grossExposure = 'grossExposure'
    tradingPnl = 'tradingPnl'
    tradingCostPnl = 'tradingCostPnl'
    servicingCostLongPnl = 'servicingCostLongPnl'
    servicingCostShortPnl = 'servicingCostShortPnl'
    exposure = 'exposure'
    sensitivity = 'sensitivity'
    mctr = 'mctr'
    annualizedMCTRisk = 'annualizedMCTRisk'
    annualizedRMCTRisk = 'annualizedRMCTRisk'
    poRisk = 'poRisk'
    price = 'price'
    basePrice = 'basePrice'    


class ReportStatus(EnumBase, Enum):    
    
    """Status of report run"""

    new = 'new'
    ready = 'ready'
    executing = 'executing'
    calculating = 'calculating'
    done = 'done'
    error = 'error'
    cancelled = 'cancelled'
    waiting = 'waiting'
    queued = 'queued'    


class ReportType(EnumBase, Enum):    
    
    """Type of report to execute"""

    Portfolio_Performance_Analytics = 'Portfolio Performance Analytics'
    Portfolio_Factor_Risk = 'Portfolio Factor Risk'
    Portfolio_Aging = 'Portfolio Aging'
    Portfolio_Thematic_Analytics = 'Portfolio Thematic Analytics'
    Asset_Factor_Risk = 'Asset Factor Risk'
    Asset_Thematic_Analytics = 'Asset Thematic Analytics'
    Basket_Create = 'Basket Create'
    Basket_Backcast = 'Basket Backcast'
    Basket_Rebalance_Auto_Approval = 'Basket Rebalance Auto Approval'
    Scenario = 'Scenario'
    Iselect_Backtest = 'Iselect Backtest'
    Backtest_Run = 'Backtest Run'
    Analytics = 'Analytics'
    Risk_Calculation = 'Risk Calculation'
    Factor_Overview_Email = 'Factor Overview Email'
    FactSet_Fundamentals_Analytics = 'FactSet Fundamentals Analytics'
    PCO = 'PCO'
    Systematic_Hedging = 'Systematic Hedging'    


class ReturnStyle(EnumBase, Enum):    
    
    """Return calculation style"""

    Rate_of_Return = 'Rate of Return'
    Price_Return = 'Price Return'    


class ReturnType(EnumBase, Enum):    
    
    """Sum or Product of periodic return, relevant only if paying at maturity"""

    Sum = 'Sum'
    Product = 'Product'    


class RiskAumSource(EnumBase, Enum):    
    
    """Source of AUM for portfolio risk calculations."""

    Gross = 'Gross'
    Long = 'Long'
    Short = 'Short'
    Custom_AUM = 'Custom AUM'
    Net = 'Net'    


class RiskMeasureType(EnumBase, Enum):    
    
    """The type of measure to perform risk on. e.g. Greeks"""

    Annual_ATM_Implied_Volatility = 'Annual ATM Implied Volatility'
    Annual_ATMF_Implied_Volatility = 'Annual ATMF Implied Volatility'
    Annual_Implied_Volatility = 'Annual Implied Volatility'
    AnnuityLocalCcy = 'AnnuityLocalCcy'
    ATM_Spread = 'ATM Spread'
    BaseCPI = 'BaseCPI'
    Basis = 'Basis'
    BSPrice = 'BSPrice'
    BSPricePct = 'BSPricePct'
    CRIF_IRCurve = 'CRIF IRCurve'
    Cashflows = 'Cashflows'
    CDIForward = 'CDIForward'
    CDIIndexDelta = 'CDIIndexDelta'
    CDIIndexVega = 'CDIIndexVega'
    CDIOptionPremium = 'CDIOptionPremium'
    CDIOptionPremiumFlatFwd = 'CDIOptionPremiumFlatFwd'
    CDIOptionPremiumFlatVol = 'CDIOptionPremiumFlatVol'
    CDISpot = 'CDISpot'
    CDISpreadDV01 = 'CDISpreadDV01'
    CDIUpfrontPrice = 'CDIUpfrontPrice'
    Compounded_Fixed_Rate = 'Compounded Fixed Rate'
    Correlation = 'Correlation'
    Cross_Multiplier = 'Cross Multiplier'
    Cross = 'Cross'
    Daily_Implied_Volatility = 'Daily Implied Volatility'
    Delta = 'Delta'
    DeltaLocalCcy = 'DeltaLocalCcy'
    Description = 'Description'
    Dollar_Price = 'Dollar Price'
    DV01 = 'DV01'
    ExpiryInYears = 'ExpiryInYears'
    FairPremium = 'FairPremium'
    FairPremiumPct = 'FairPremiumPct'
    Fair_Price = 'Fair Price'
    FairVarStrike = 'FairVarStrike'
    FairVolStrike = 'FairVolStrike'
    FinalCPI = 'FinalCPI'
    Forward_Price = 'Forward Price'
    Forward_Rate = 'Forward Rate'
    Forward_Spread = 'Forward Spread'
    FX_BF_25_Vol = 'FX BF 25 Vol'
    FX_Calculated_Delta = 'FX Calculated Delta'
    FX_Calculated_Delta_No_Premium_Adjustment = 'FX Calculated Delta No Premium Adjustment'
    FX_Delta_Local_Ccy = 'FX Delta Local Ccy'
    FX_Discount_Factor_Over = 'FX Discount Factor Over'
    FX_Discount_Factor_Under = 'FX Discount Factor Under'
    FX_Gamma_Local_Ccy = 'FX Gamma Local Ccy'
    FX_Hedge_Delta = 'FX Hedge Delta'
    FX_Hedge_Delta_Local_Ccy = 'FX Hedge Delta Local Ccy'
    FX_Premium = 'FX Premium'
    FX_Premium_Pct = 'FX Premium Pct'
    FX_Premium_Pct_Flat_Fwd = 'FX Premium Pct Flat Fwd'
    FX_Quoted_Delta_No_Premium_Adjustment = 'FX Quoted Delta No Premium Adjustment'
    FX_Quoted_Vega = 'FX Quoted Vega'
    FX_Quoted_Vega_Bps = 'FX Quoted Vega Bps'
    FX_RR_25_Vol = 'FX RR 25 Vol'
    FX_Theta_Local_Ccy = 'FX Theta Local Ccy'
    FX_Vega_Local_Ccy = 'FX Vega Local Ccy'
    FXSpotVal = 'FXSpotVal'
    Price = 'Price'
    Gamma = 'Gamma'
    GammaLocalCcy = 'GammaLocalCcy'
    Implied_Volatility = 'Implied Volatility'
    InflationDelta = 'InflationDelta'
    Inflation_Compounding_Period = 'Inflation Compounding Period'
    Inflation_Delta_in_Bps = 'Inflation Delta in Bps'
    Local_Currency_Accrual_in_Cents = 'Local Currency Accrual in Cents'
    Local_Currency_Annuity = 'Local Currency Annuity'
    Market_Data = 'Market Data'
    Market = 'Market'
    Market_Data_Assets = 'Market Data Assets'
    MV = 'MV'
    NonUSDOisDomesticRate = 'NonUSDOisDomesticRate'
    OAS = 'OAS'
    OisFXSpreadRateExcludingSpikes = 'OisFXSpreadRateExcludingSpikes'
    OisFXSpreadRate = 'OisFXSpreadRate'
    ParallelBasis = 'ParallelBasis'
    ParallelDelta = 'ParallelDelta'
    ParallelDeltaLocalCcy = 'ParallelDeltaLocalCcy'
    ParallelDiscountDelta = 'ParallelDiscountDelta'
    ParallelDiscountDeltaLocalCcy = 'ParallelDiscountDeltaLocalCcy'
    ParallelInflationDelta = 'ParallelInflationDelta'
    ParallelIndexDelta = 'ParallelIndexDelta'
    ParallelIndexDeltaLocalCcy = 'ParallelIndexDeltaLocalCcy'
    ParallelInflationDeltaLocalCcy = 'ParallelInflationDeltaLocalCcy'
    ParallelXccyDelta = 'ParallelXccyDelta'
    ParallelXccyDeltaLocalCcy = 'ParallelXccyDeltaLocalCcy'
    ParallelGamma = 'ParallelGamma'
    ParallelGammaLocalCcy = 'ParallelGammaLocalCcy'
    ParallelVega = 'ParallelVega'
    ParallelVegaLocalCcy = 'ParallelVegaLocalCcy'
    Points = 'Points'
    Premium_In_Cents = 'Premium In Cents'
    Premium = 'Premium'
    Probability_Of_Exercise = 'Probability Of Exercise'
    Resolved_Instrument_Values = 'Resolved Instrument Values'
    PNL = 'PNL'
    PnlExplain = 'PnlExplain'
    PnlExplainLocalCcy = 'PnlExplainLocalCcy'
    PnlPredict = 'PnlPredict'
    PV = 'PV'
    QuotedDelta = 'QuotedDelta'
    RFRFXRate = 'RFRFXRate'
    RFRFXSpreadRate = 'RFRFXSpreadRate'
    RFRFXSpreadRateExcludingSpikes = 'RFRFXSpreadRateExcludingSpikes'
    Spot = 'Spot'
    Spot_Rate = 'Spot Rate'
    Spread = 'Spread'
    Strike = 'Strike'
    StrikePts = 'StrikePts'
    Theta = 'Theta'
    USDOisDomesticRate = 'USDOisDomesticRate'
    Vanna = 'Vanna'
    Vega = 'Vega'
    VegaLocalCcy = 'VegaLocalCcy'
    Volga = 'Volga'
    Volatility = 'Volatility'
    XccyDelta = 'XccyDelta'    


class RiskMeasureUnit(EnumBase, Enum):    
    
    """The unit of change of underlying in the risk computation."""

    Percent = 'Percent'
    Dollar = 'Dollar'
    BPS = 'BPS'
    Pips = 'Pips'    


class RiskModelType(EnumBase, Enum):    
    
    """Marquee risk model type"""

    Factor = 'Factor'
    Macro = 'Macro'
    Thematic = 'Thematic'    


class ScenarioType(EnumBase, Enum):    
    
    """Type of Scenario"""

    Spot_Vol = 'Spot Vol'
    Greeks = 'Greeks'    


class SettlementType(EnumBase, Enum):    
    
    """Settlement Type"""

    Cash = 'Cash'
    Physical = 'Physical'    


class Side(EnumBase, Enum):    
    
    """Official side of an index"""

    Bid = 'Bid'
    Ask = 'Ask'
    Mid = 'Mid'    


class SortDirection(EnumBase, Enum):    
    
    """Enum with available sort directions"""

    asc = 'asc'
    desc = 'desc'
    default = 'default'    


class SortType(EnumBase, Enum):    
    
    """Enum listing supported sort types"""

    value = 'value'
    abs = 'abs'    


class Strategy(EnumBase, Enum):    
    
    """More specific descriptor of a fund's investment approach. Same view permissions
       as the asset"""

    Active_Extension = 'Active Extension'
    Active_Trading = 'Active Trading'
    Activist = 'Activist'
    Asset_Backed_Lending = 'Asset Backed Lending'
    Asset_based_Finance__OVER__Specialty_Finance = 'Asset-based Finance / Specialty Finance'
    Buyout = 'Buyout'
    Co_Invest__OVER__SPV = 'Co-Invest / SPV'
    Commodity = 'Commodity'
    Commodities = 'Commodities'
    Composite = 'Composite'
    Conservative = 'Conservative'
    Convert_Arb = 'Convert Arb'
    Convertible_Arbitrage = 'Convertible Arbitrage'
    Corporate_Direct_Lending = 'Corporate Direct Lending'
    Credit_Arbitrage = 'Credit Arbitrage'
    Cross_Capital_Structure = 'Cross-Capital-Structure'
    CTA__OVER__Managed_Futures = 'CTA / Managed Futures'
    Currency = 'Currency'
    Direct_Lending = 'Direct Lending'
    Discretionary = 'Discretionary'
    Discretionary_Thematic = 'Discretionary Thematic'
    Distressed = 'Distressed'
    Distressed__OVER__Special_Situations = 'Distressed / Special Situations'
    Distressed__OVER__Dislocation__OVER__Capital_Solutions = 'Distressed / Dislocation / Capital Solutions'
    Distressed_Securities = 'Distressed Securities'
    Distressed_OVER_Restructuring = 'Distressed/Restructuring'
    Diversified = 'Diversified'
    Equity_Capital_Markets = 'Equity Capital Markets'
    Equity_Hedge = 'Equity Hedge'
    Equity_Market_Neutral = 'Equity Market Neutral'
    Equity_Only = 'Equity Only'
    Event_Driven = 'Event-Driven'
    Fixed_Income_Arb = 'Fixed Income Arb'
    Fixed_Income_Asset_Backed = 'Fixed Income-Asset Backed'
    Fixed_Income_Corporate = 'Fixed Income-Corporate'
    Fixed_Income_Sovereign = 'Fixed Income-Sovereign'
    Fundamental_Growth = 'Fundamental Growth'
    Fundamental_Value = 'Fundamental Value'
    General = 'General'
    General_Multi_Strategy = 'General Multi-Strategy'
    Generalist = 'Generalist'
    Growth_Equity = 'Growth Equity'
    Hybrid__OVER__Illiquid = 'Hybrid / Illiquid'
    Infrastructure = 'Infrastructure'
    Long__OVER__Short = 'Long / Short'
    Macro = 'Macro'
    Market_Defensive = 'Market Defensive'
    Merger_Arb = 'Merger Arb'
    Merger_Arbitrage = 'Merger Arbitrage'
    Multi_Strategy = 'Multi-Strategy'
    Natural_Resources = 'Natural Resources'
    Quantitative_Directional = 'Quantitative Directional'
    Real_Estate = 'Real Estate'
    Real_Asset__OVER__Real_Estate_Lending = 'Real Asset / Real Estate Lending'
    Real_Estate__OVER__Real_Asset = 'Real Estate / Real Asset'
    Real_Estate__OVER__Real_Asset_Credit = 'Real Estate / Real Asset Credit'
    Relative_Value_Arbitrage = 'Relative Value Arbitrage'
    Risk_Premia = 'Risk Premia'
    Sector___Energy_OVER_Basic_Materials = 'Sector - Energy/Basic Materials'
    Sector___Healthcare = 'Sector - Healthcare'
    Sector___Technology = 'Sector - Technology'
    Sector___Technology_OVER_Healthcare = 'Sector - Technology/Healthcare'
    Sector_Specific = 'Sector-Specific'
    Short_Bias = 'Short Bias'
    Special_Situations = 'Special Situations'
    Specialty_Finance = 'Specialty Finance'
    Stat_Arb = 'Stat Arb'
    Statistical_Arbitrage = 'Statistical Arbitrage'
    Strategic = 'Strategic'
    Structured = 'Structured'
    Structured_Products = 'Structured Products'
    Systematic = 'Systematic'
    Systematic_Diversified = 'Systematic Diversified'
    Venture_Capital = 'Venture Capital'
    Vol_Arb__OVER__Options = 'Vol Arb / Options'
    Volatility = 'Volatility'
    Volatility_Target_10 = 'Volatility Target 10'
    Volatility_Target_12 = 'Volatility Target 12'
    Volatility_Target_15 = 'Volatility Target 15'
    Yield_Alternative = 'Yield Alternative'    


class StrikeMethodType(EnumBase, Enum):    
    
    Spread = 'Spread'
    Delta = 'Delta'
    Percentage_of_Price = 'Percentage of Price'
    Fixed = 'Fixed'    


class SwapClearingHouse(EnumBase, Enum):    
    
    """Swap Clearing House"""

    LCH = 'LCH'
    EUREX = 'EUREX'
    JSCC = 'JSCC'
    CME = 'CME'
    NONE = 'NONE'    


class SwapSettlement(EnumBase, Enum):    
    
    """Swap Settlement Type"""

    Phys_CLEARED = 'Phys.CLEARED'
    Physical = 'Physical'
    Cash_CollatCash = 'Cash.CollatCash'
    Cash_PYU = 'Cash.PYU'    


class SwapType(EnumBase, Enum):    
    
    Eq_CFD_Standard = 'Eq CFD Standard'
    Eq_Swap = 'Eq Swap'
    Eq_Swap_OET_Asymmetric = 'Eq Swap OET Asymmetric'
    Eq_Swap_OET_Simple = 'Eq Swap OET Simple'
    Eq_Swap_Term = 'Eq Swap Term'
    Eq_Synthetic_OET = 'Eq Synthetic OET'    


class TargetPaymentType(EnumBase, Enum):    
    
    Capped = 'Capped'
    Full = 'Full'
    _None = 'None'    


class TargetType(EnumBase, Enum):    
    
    """Target type for accural redemption forward"""

    Big_Figures = 'Big Figures'
    Amount = 'Amount'
    Num_Of_ITM_Fixes = 'Num Of ITM Fixes'    


class TouchNoTouch(EnumBase, Enum):    
    
    """Indicates Touch or NoTouch"""

    Touch = 'Touch'
    No_Touch = 'No Touch'    


class TradeAs(EnumBase, Enum):    
    
    """Option trade as (i.e. listed, otc, lookalike etc)"""

    Listed = 'Listed'
    Listed_Look_alike_OTC = 'Listed Look alike OTC'
    Flex = 'Flex'
    OTC = 'OTC'    


class TradeType(EnumBase, Enum):    
    
    """Direction"""

    Buy = 'Buy'
    Sell = 'Sell'    


class UnderlierType(EnumBase, Enum):    
    
    """Type of underlyer"""

    BBID = 'BBID'
    BID = 'BID'
    CUSIP = 'CUSIP'
    ISIN = 'ISIN'
    SEDOL = 'SEDOL'
    RIC = 'RIC'
    Ticker = 'Ticker'    


class UpDown(EnumBase, Enum):    
    
    Up = 'Up'
    Down = 'Down'    


class ValuationTime(EnumBase, Enum):    
    
    """The time of valuation, e.g. for an option"""

    MktClose = 'MktClose'
    MktOpen = 'MktOpen'
    SQ = 'SQ'
    MktPreOpen = 'MktPreOpen'
    MktPrevClose = 'MktPrevClose'
    Hedge_Unwind = 'Hedge Unwind'
    TWAP_PM = 'TWAP PM'    


class VarianceConvention(EnumBase, Enum):    
    
    """Specifies whether the variance is Annualized or Total"""

    Annualized = 'Annualized'
    Total = 'Total'    


class WeightingType(EnumBase, Enum):    
    
    """Weighting type that is used for the bond price"""

    Notional = 'Notional'
    Market_Value = 'Market Value'
    Dollar_Duration = 'Dollar Duration'    


class WipiFilterOperation(EnumBase, Enum):    
    
    """Enum listing supported operations for wipi filters."""

    eq = 'eq'
    ne = 'ne'
    gt = 'gt'
    lt = 'lt'
    gte = 'gte'
    lte = 'lte'
    last = 'last'    


class WipiFilterType(EnumBase, Enum):    
    
    """Enum listing supported wipi filter types."""

    AND = 'AND'
    OR = 'OR'    


class YesNo(EnumBase, Enum):    
    
    Yes = 'Yes'
    No = 'No'    


@gs_dataclass
class SingleMarket(Base):
    _discriminator = {'market_type': 'marketType'}


@gs_dataclass
class BaseMarket(SingleMarket):
    _discriminator = {'market_type': 'marketType'}


@gs_dataclass
class AssetIdPriceable(Priceable):
    asset_id: str | None = None
    name: str | None = name_field()


@gs_dataclass
class AssetScreenerCreditStandardAndPoorsRatingOptions(Base):
    min_: str | None = renamed('min')
    max_: str | None = renamed('max')
    name: str | None = name_field()


@gs_dataclass
class AssetScreenerRequestFilterDateLimits(Base):
    min_: Date | None = renamed('min')
    max_: Date | None = renamed('max')
    name: str | None = name_field()


@gs_dataclass
class AssetScreenerRequestFilterLimits(Base):
    min_: float | None = renamed('min')
    max_: float | None = renamed('max')
    name: str | None = name_field()


@gs_dataclass
class AssetScreenerRequestStringOptions(Base):
    options: tuple | None = None
    type_: str | None = renamed('type')
    name: str | None = name_field()


@gs_dataclass
class AssetValueParameters(Base):
    max_: float | None = renamed('max')
    min_: float | None = renamed('min')
    increment: float | None = None
    value: float | None = None
    name: str | None = name_field()


@gs_dataclass
class BasketPositionTradeOnMetadata(Base):
    pair_calculation: str | None = None
    quantity: float | None = None
    direction: str | None = None
    underlier_close_price: float | None = None
    underlier_quantity: float | None = None
    name: str | None = name_field()


@gs_dataclass
class BlendedBenchmarkAttribute(Base):
    benchmark_id: str | None = None
    weight: float | None = None
    name: str | None = name_field()


@gs_dataclass
class BloombergPublishParameters(Base):
    description: str | None = None
    description_without_url: str | None = None
    long_name: str | None = None
    close_precision: float | None = 2
    tick_precision: float | None = 4
    name: str | None = name_field()


@gs_dataclass
class CSLDate(Base):
    date_value: Date | None = None
    name: str | None = name_field()


@gs_dataclass
class CSLDouble(Base):
    double_value: float | None = None
    name: str | None = name_field()


@gs_dataclass
class CSLFXCross(Base):
    string_value: str | None = None
    name: str | None = name_field()


@gs_dataclass
class CSLIndex(Base):
    string_value: str | None = None
    name: str | None = name_field()


@gs_dataclass
class CSLSimpleSchedule(Base):
    fixing_date: Date | None = None
    settlement_date: Date | None = None
    name: str | None = name_field()


@gs_dataclass
class CSLStock(Base):
    string_value: str | None = None
    name: str | None = name_field()


@gs_dataclass
class CSLString(Base):
    string_value: str | None = None
    name: str | None = name_field()


@gs_dataclass
class CSLSymCaseNamedParam(Base):
    sym_case_value: str | None = None
    name: str | None = None


@gs_dataclass
class ColumnProperty(Base):
    column_name: str | None = None
    property_: str | None = renamed('property')
    name: str | None = name_field()


@gs_dataclass(order=True)
class CurrencyParameter(RiskMeasureParameter):
    value: str | None = None
    parameter_type: str | None = static('Currency')
    name: str | None = name_field()


@gs_dataclass
class CurveOverlay(Scenario):
    dates: tuple[Date | None, ...] | None = None
    discount_factors: tuple[float | None, ...] | None = None
    denominated: str | None = None
    csa_term: str | None = None
    tenor: str | None = None
    rate_option: str | None = None
    curve_type: str | None = None
    subtract_base: bool | None = None
    scenario_type: str | None = static('CurveOverlay')
    name: str | None = name_field()


DataRow = dict


@gs_dataclass
class DateRange(Base):
    end_date: Date | None = None
    start_date: Date | None = None
    name: str | None = name_field()


@gs_dataclass(order=True)
class DoubleParameter(RiskMeasureParameter):
    value: float | None = None
    parameter_type: str | None = static('Double')
    name: str | None = name_field()


@gs_dataclass
class EqBasketRebalanceDateOverride(Base):
    new_date: Date | None = None
    existing_date: Date | None = None
    name: str | None = name_field()


FieldMap = dict


@gs_dataclass
class ISelectNewUnit(Base):
    id_: str | None = renamed('id')
    new_units: float | None = None
    name: str | None = name_field()


@gs_dataclass
class ISelectNewWeight(Base):
    id_: str | None = renamed('id')
    new_weight: float | None = None
    name: str | None = name_field()


@gs_dataclass
class Identifier(Base):
    type_: str | None = renamed('type')
    value: str | None = None
    name: str | None = name_field()


@gs_dataclass
class LiquidityReportParameters(Base):
    title: str | None = None
    email: str | None = None
    trading_desk: str | None = None
    name: str | None = name_field()


@gs_dataclass(order=True)
class ListOfNumberParameter(RiskMeasureParameter):
    values: tuple[float | None, ...] | None = None
    parameter_type: str | None = static('ListOfNumber')
    name: str | None = name_field()


@gs_dataclass(order=True)
class ListOfStringParameter(RiskMeasureParameter):
    values: tuple[str | None, ...] | None = None
    parameter_type: str | None = static('ListOfString')
    name: str | None = name_field()


@gs_dataclass(order=True)
class MapParameter(RiskMeasureParameter):
    value: DictLike | None = None
    parameter_type: str | None = static('Map')
    name: str | None = name_field()


@gs_dataclass
class MarketDataCoordinate(Base):
    mkt_type: str | None = None
    mkt_asset: str | None = None
    mkt_class: str | None = None
    mkt_point: tuple[str | None, ...] | None = None
    mkt_quoting_style: str | None = None
    name: str | None = name_field()


@gs_dataclass
class MarketDataVolSlice(Base):
    date: Date | None = None
    strikes: tuple[float | None, ...] | None = None
    levels: tuple[float | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class MktMarkingOptions(Base):
    mode: str | None = None
    name: str | None = name_field()


@gs_dataclass
class Movers(Base):
    column_name: str | None = None
    top: float | None = None
    bottom: float | None = None
    name: str | None = name_field()


@gs_dataclass
class Op(Base):
    gte: Date | float | None = None
    lte: Date | float | None = None
    lt: Date | float | None = None
    gt: Date | float | None = None
    name: str | None = name_field()


@gs_dataclass
class OrderByBody(Base):
    column_name: str | None = None
    type_: str | None = renamed('type')
    name: str | None = name_field()


@gs_dataclass
class PCOBenchmarkOptions(Base):
    name: str | None = None
    target_ratio: str | None = None


@gs_dataclass
class PCOExposureAdjustments(Base):
    nav_adjustment: str | None = None
    net_subscription_redemption: str | None = None
    net_subscription_redemption_limits: tuple[str | None, ...] | None = None
    adjustment_vs_subscription_redemption: str | None = None
    adjustment_vs_subscription_redemption_limits: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class PCOMtMHistoricalData(Base):
    value: str | None = None
    timestamp: DateTime | None = None
    name: str | None = name_field()


@gs_dataclass
class PCONetSubscription(Base):
    confirmed: str | None = None
    estimated: str | None = None
    id_: str | None = renamed('id')
    name: str | None = name_field()


@gs_dataclass
class PCORollSplitData(Base):
    timestamp: DateTime | None = None
    value: str | None = None
    name: str | None = name_field()


@gs_dataclass
class PCOSettlementsData(Base):
    timestamp: DateTime | None = None
    settlement: str | None = None
    name: str | None = name_field()


@gs_dataclass
class PCOTargetDeviationData(Base):
    value: str | None = None
    timestamp: DateTime | None = None
    name: str | None = name_field()


@gs_dataclass
class PatternPropertiesDateTime(Base):
    start: str | None = None
    end: str | None = None
    name: str | None = name_field()


@gs_dataclass
class PerformanceStats(Base):
    alpha: float | None = None
    annualized_return: float | None = None
    annualized_volatility: float | None = None
    average_return: float | None = None
    average_value: float | None = None
    average_volume_last_month: float | None = None
    best_month: float | None = None
    best_month_date: Date | None = None
    beta: float | None = None
    close_price: float | None = None
    correlation: float | None = None
    cumulative_return: float | None = None
    current_value: float | None = None
    drawdown_over_return: float | None = None
    high: float | None = None
    high_eod: float | None = None
    last_change: float | None = None
    last_change_pct: float | None = None
    last_date: Date | None = None
    last_value: float | None = None
    low: float | None = None
    low_eod: float | None = None
    max_draw_down: float | None = None
    max_draw_down_duration: int | None = None
    open_price: float | None = None
    positive_months: float | None = None
    sharpe_ratio: float | None = None
    sortino_ratio: float | None = None
    worst_month: float | None = None
    worst_month_date: Date | None = None
    total_return: float | None = None
    volume: float | None = None
    name: str | None = name_field()


@gs_dataclass
class PositionTag(Base):
    name: str | None = None
    value: str | None = None


@gs_dataclass
class RefMarket(BaseMarket):
    market_ref: str | None = None
    market_type: str | None = static('RefMarket')
    name: str | None = name_field()


@gs_dataclass
class ReportSubscriptionParameters(Base):
    frequency: Any | None = None
    recipients: tuple[str | None, ...] | None = None
    pfr_report_id: str | None = None
    day_of_week: float | None = None
    day_of_month: float | None = None
    name: str | None = name_field()


@gs_dataclass
class SimpleParty(Base):
    party_type: str | None = None
    party_name: str | None = None
    party_book: str | None = None
    party_oe_id: str | None = renamed('partyOEId')
    party_oe_name: str | None = renamed('partyOEName')
    party_root_oe_id: str | None = renamed('partyRootOEId')
    party_root_oe_name: str | None = renamed('partyRootOEName')
    name: str | None = name_field()


@gs_dataclass(order=True)
class StringParameter(RiskMeasureParameter):
    value: str | None = None
    parameter_type: str | None = static('String')
    name: str | None = name_field()


@gs_dataclass
class SystematicHedgeThreshold(Base):
    factor: str | None = None
    condition: str | None = None
    value: float | None = None
    name: str | None = name_field()


@gs_dataclass
class TimeFilter(Base):
    start_hours: str | None = None
    end_hours: str | None = None
    time_zone: str | None = None
    name: str | None = name_field()


@gs_dataclass
class WeightedPosition(Base):
    asset_id: str | None = None
    weight: float | None = None
    name: str | None = name_field()


@gs_dataclass
class XRef(Base):
    ric: str | None = None
    rcic: str | None = None
    eid: str | None = None
    gsideid: str | None = None
    gsid: str | None = None
    gsid_equivalent: str | None = None
    cid: str | None = None
    bbid: str | None = None
    bcid: str | None = None
    delisted: str | None = None
    bbid_equivalent: str | None = None
    cusip: str | None = None
    gss: str | None = None
    isin: str | None = None
    jsn: str | None = None
    prime_id: str | None = None
    sedol: str | None = None
    ticker: str | None = None
    valoren: str | None = None
    wpk: str | None = None
    gsn: str | None = None
    sec_name: str | None = None
    cross: str | None = None
    simon_id: str | None = None
    em_id: str | None = None
    cm_id: str | None = None
    lms_id: str | None = None
    tdapi: str | None = None
    mdapi: str | None = None
    mdapi_class: str | None = None
    mic: str | None = None
    sf_id: str | None = None
    dollar_cross: str | None = None
    mq_symbol: str | None = None
    primary_country_ric: str | None = None
    pnode_id: str | None = None
    wi_id: str | None = None
    ps_id: str | None = None
    pl_id: str | None = None
    exchange_code: str | None = None
    plot_id: str | None = None
    cins: str | None = None
    bbgid: str | None = None
    display_id: str | None = None
    tsdb_shortname: str | None = None
    coin_metrics_id: str | None = None
    sec_master_id: str | None = None
    name: str | None = name_field()


@gs_dataclass
class AssetClassifications(Base):
    risk_country_name: str | None = None
    risk_country_code: str | None = None
    country_name: str | None = None
    country_code: str | None = None
    listing_country_name: str | None = None
    is_primary: bool | None = None
    is_country_primary: bool | None = None
    gics_sector: str | None = None
    gics_industry_group: str | None = None
    gics_industry: str | None = None
    gics_sub_industry: str | None = None
    naics_classification_code: str | None = None
    naics_industry_description: str | None = None
    bbg_industry_sector: str | None = None
    bbg_industry_group: str | None = None
    bbg_industry_sub_group: str | None = None
    rating_moodys: str | None = None
    rating_fitch: str | None = None
    rating_standard_and_poors: str | None = None
    rating_second_highest: str | None = None
    rating_linear: float | None = None
    commod_template: str | None = None
    security_subtype: str | None = None
    region: Region | None = None
    vendor: str | None = None
    underliers_asset_class: AssetClass | None = None
    digital_asset_market: str | None = None
    digital_asset_sector: str | None = None
    digital_asset_industry: str | None = None
    digital_asset_class: str | None = None
    digital_asset_subsector: str | None = None
    name: str | None = name_field()


@gs_dataclass
class AssetScreenerBbgRequestFilter(Base):
    country_of_risk: AssetScreenerRequestStringOptions | None = None
    payment_rank: AssetScreenerRequestStringOptions | None = None
    industry_sector: AssetScreenerRequestStringOptions | None = None
    industry_group: AssetScreenerRequestStringOptions | None = None
    industry_sub_group: AssetScreenerRequestStringOptions | None = None
    name: str | None = name_field()


@gs_dataclass
class AssetScreenerCarbonRequestFilter(Base):
    science_based_target: AssetScreenerRequestStringOptions | None = None
    net_zero_emissions_target: AssetScreenerRequestStringOptions | None = None
    emissions_intensity_enterprise_value: AssetScreenerRequestFilterLimits | None = None
    emissions_intensity_revenue: AssetScreenerRequestFilterLimits | None = None
    name: str | None = name_field()


@gs_dataclass
class AssetScreenerESGRequestFilter(Base):
    g_percentile: AssetScreenerRequestFilterLimits | None = None
    g_regional_percentile: AssetScreenerRequestFilterLimits | None = None
    es_percentile: AssetScreenerRequestFilterLimits | None = None
    es_disclosure_percentage: AssetScreenerRequestFilterLimits | None = None
    es_momentum_percentile: AssetScreenerRequestFilterLimits | None = None
    name: str | None = name_field()


@gs_dataclass
class AssetScreenerPbRequestFilter(Base):
    indicative_short_financing_label: AssetScreenerRequestStringOptions | None = None
    indicative_long_financing_label: AssetScreenerRequestStringOptions | None = None
    name: str | None = name_field()


@gs_dataclass
class BasketPositionTradeOn(Base):
    ticker: str | None = None
    marquee_id: str | None = None
    metadata: BasketPositionTradeOnMetadata | None = None
    name: str | None = name_field()


@gs_dataclass
class CSLCurrency(Base):
    string_value: Currency | None = None
    name: str | None = name_field()


@gs_dataclass
class CSLDateArray(Base):
    date_values: tuple[CSLDate | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class CSLDateArrayNamedParam(Base):
    date_values: tuple[CSLDate | None, ...] | None = None
    name: str | None = None


@gs_dataclass
class CSLDoubleArray(Base):
    double_values: tuple[CSLDouble | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class CSLFXCrossArray(Base):
    fx_cross_values: tuple[CSLFXCross | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class CSLIndexArray(Base):
    index_values: tuple[CSLIndex | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class CSLSimpleScheduleArray(Base):
    simple_schedule_values: tuple[CSLSimpleSchedule | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class CSLStockArray(Base):
    stock_values: tuple[CSLStock | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class CSLStringArray(Base):
    string_values: tuple[CSLString | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class CarryScenario(Scenario):
    date: DateOrTenor | None = None
    time_shift: int | None = None
    roll_to_fwds: bool | None = True
    holiday_calendar: PricingLocation | None = None
    scenario_type: str | None = static('CarryScenario')
    name: str | None = name_field()


@gs_dataclass
class CashReinvestmentTreatment(Base):
    regular_dividend_treatment: CashReinvestmentTreatmentType | None = None
    special_dividend_treatment: CashReinvestmentTreatmentType | None = None
    cash_acquisition_treatment: CashReinvestmentTreatmentType | None = None
    name: str | None = name_field()


@gs_dataclass
class CloseMarket(BaseMarket):
    date: Date | None = None
    location: PricingLocation | None = None
    market_type: str | None = static('CloseMarket')
    name: str | None = name_field()


@gs_dataclass
class ColumnFormat(Base):
    precision: float | None = None
    unit: AvailableUnitTypes | None = None
    human_readable: bool | None = None
    multiplier: float | None = None
    axis_key: str | None = None
    show_tooltip: bool | None = None
    low_color: str | None = None
    high_color: str | None = None
    mid_color: str | None = None
    low_value: float | None = None
    high_value: float | None = None
    mid_value: float | None = None
    hide_value: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class ColumnMappings(Base):
    column_name: str | None = None
    parameters: FieldMap | None = None
    color: str | None = None
    name: str | None = name_field()


@gs_dataclass
class ColumnOperation(Base):
    column_names: tuple[str | None, ...] | None = None
    function_name: str | None = None
    type_: str | None = renamed('type')
    parameters: FieldMap | None = None
    name: str | None = name_field()


@gs_dataclass
class CommodPrice(Base):
    unit: CommodUnit | None = None
    price: FloatOrStr | None = None
    currency: CurrencyName | None = None
    name: str | None = name_field()


@gs_dataclass
class EntitlementExclusions(Base):
    view: tuple[tuple[str | None, ...] | None, ...] | None = None
    edit: tuple[tuple[str | None, ...] | None, ...] | None = None
    admin: tuple[tuple[str | None, ...] | None, ...] | None = None
    rebalance: tuple[tuple[str | None, ...] | None, ...] | None = None
    execute: tuple[tuple[str | None, ...] | None, ...] | None = None
    trade: tuple[tuple[str | None, ...] | None, ...] | None = None
    upload: tuple[tuple[str | None, ...] | None, ...] | None = None
    query: tuple[tuple[str | None, ...] | None, ...] | None = None
    performance_details: tuple[tuple[str | None, ...] | None, ...] | None = None
    plot: tuple[tuple[str | None, ...] | None, ...] | None = None
    delete: tuple[tuple[str | None, ...] | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class Entitlements(Base):
    view: tuple[str | None, ...] | None = None
    edit: tuple[str | None, ...] | None = None
    admin: tuple[str | None, ...] | None = None
    rebalance: tuple[str | None, ...] | None = None
    execute: tuple[str | None, ...] | None = None
    trade: tuple[str | None, ...] | None = None
    upload: tuple[str | None, ...] | None = None
    query: tuple[str | None, ...] | None = None
    performance_details: tuple[str | None, ...] | None = None
    plot: tuple[str | None, ...] | None = None
    delete: tuple[str | None, ...] | None = None
    display: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class EqBasketBacktestParameters(Base):
    weighting_mechanism: str | None = None
    time_horizon: str | None = None
    frequency_interval: FrequencyInterval | None = None
    name: str | None = name_field()


@gs_dataclass
class EqBasketRebalanceCustomFrequencyRule(Base):
    frequency_interval: FrequencyInterval | None = None
    every: float | None = 1
    on: FloatOrStr | None = None
    name: str | None = name_field()


@gs_dataclass
class ExportParameters(Base):
    tokens: tuple[str | None, ...] | None = None
    data_set_id: str | None = None
    fields: tuple[str | None, ...] | None = None
    label: str | None = None
    start_date: str | None = None
    name: str | None = name_field()


FieldValueMap = dict


@gs_dataclass
class FilterRequest(Base):
    scroll: str | None = None
    scroll_id: str | None = None
    include_columns: tuple[str | None, ...] | None = None
    filters: tuple[DictLike | None, ...] | None = None
    order_by: OrderByBody | None = None
    limit: float | None = None
    name: str | None = name_field()


@gs_dataclass
class FilteredData(Base):
    total_results: float | None = None
    results: tuple[DataRow | None, ...] | None = None
    scroll: str | None = None
    scroll_id: str | None = None
    name: str | None = name_field()


@gs_dataclass(order=True)
class FiniteDifferenceParameter(RiskMeasureParameter):
    aggregation_level: AggregationLevel | None = None
    currency: str | None = None
    local_curve: bool | None = None
    bump_size: float | None = None
    finite_difference_method: FiniteDifferenceMethod | None = None
    scale_factor: float | None = None
    mkt_marking_options: MktMarkingOptions | None = None
    parameter_type: str | None = static('FiniteDifference')
    name: str | None = name_field()


@gs_dataclass
class Function(Base):
    measure: str | None = None
    frequency: str | None = None
    name: str | None = None
    start_date: str | None = None
    end_date: str | None = None
    start_time: str | None = None
    end_time: str | None = None
    should_use_search_until: bool | None = None
    fields: tuple[str | None, ...] | None = None
    parameters: FieldMap | None = None
    where: FieldMap | None = None
    vendor: str | None = None
    data_set_id: str | None = None


@gs_dataclass
class ISelectNewParameter(Base):
    early_unwind_after: float | None = None
    early_unwind_applicable: str | None = None
    expiry_date_rule: str | None = None
    option_target_expiry_parameter: AssetValueParameters | float | None = None
    option_early_unwind_days: float | None = None
    in_alpha: bool | int | None = None
    is_fsr_target_factor: bool | int | None = renamed('isFSRTargetFactor')
    fsr_max_ratio: float | None = None
    fsr_min_ratio: float | None = None
    module_enabled: bool | int | None = None
    trend_signal_0: bool | int | None = renamed('trendSignal_0')
    trend_signal_1: bool | int | None = renamed('trendSignal_1')
    trend_signal_2: bool | int | None = renamed('trendSignal_2')
    trend_signal_3: bool | int | None = renamed('trendSignal_3')
    module_name: str | None = None
    target_strike: float | None = None
    strike_method: StrikeMethodType | None = None
    option_expiry: OptionExpiryType | None = None
    bloomberg_id: str | None = None
    id_: str | None = renamed('id')
    stock_id: str | None = None
    asset_class: str | None = None
    future_id: str | None = None
    ric: str | None = None
    new_weight: float | None = None
    execution_participation_rate: float | None = None
    new_shares: float | None = None
    new_lots: float | None = None
    execution_start_time: DictLike | None = None
    execution_end_time: DictLike | None = None
    execution_style: str | None = None
    execution_timezone: str | None = None
    notional: AssetValueParameters | float | None = None
    unwind_pct: AssetValueParameters | float | None = None
    leverage: float | None = None
    quantity: float | None = None
    hedge_ratio: float | None = None
    option_type: OptionType | None = None
    option_strike_type: OptionStrikeType | None = None
    credit_option_type: CreditOptionType | None = None
    credit_option_strike_type: CreditOptionStrikeType | None = None
    strike_relative: AssetValueParameters | float | None = None
    trade_type: TradeType | None = None
    signal: float | None = None
    new_signal: float | None = None
    new_min_weight: float | None = None
    new_max_weight: float | None = None
    min_weight: float | None = None
    max_weight: float | None = None
    weight_smoothing_window: float | None = None
    election: str | None = None
    base_date: str | None = None
    commodity: str | None = None
    component_weight: float | None = None
    contract_nearby_number: float | None = None
    expiration_schedule: str | None = None
    fixing_type: str | None = None
    last_eligible_date: float | None = None
    num_roll_days: float | None = None
    roll_end: float | None = None
    roll_start: float | None = None
    roll_type: str | None = None
    valid_contract_expiry: str | None = None
    rtl: float | None = None
    current_weight: float | None = None
    chg_weight: float | None = None
    new_units: float | None = None
    country: str | None = None
    region: str | None = None
    adv: float | None = None
    tadv: float | None = None
    hadv: float | None = None
    market_cap: float | None = None
    market_classification: str | None = None
    new_signal_param_a: float | None = renamed('NewSignalParamA')
    new_signal_param_b: float | None = renamed('NewSignalParamB')
    signal_param_a: float | None = renamed('SignalParamA')
    signal_param_b: float | None = renamed('SignalParamB')
    inv_vol_cap: float | None = None
    newinv_vol_cap: float | None = None
    units_scaling_factor: float | None = None
    new_units_scaling_factor: float | None = None
    index: str | None = None
    index_units: float | None = None
    quantity_lot: float | None = None
    instrument: str | None = None
    name: str | None = name_field()


@gs_dataclass
class LiborFallbackScenario(Scenario):
    date: Date | None = None
    fallback_type: FallbackType | None = FallbackType.RFR
    discounting: bool | None = False
    cash_flows: bool | None = True
    scenario_type: str | None = static('LiborFallbackScenario')
    name: str | None = name_field()


@gs_dataclass
class LiveMarket(BaseMarket):
    location: PricingLocation | None = None
    market_type: str | None = static('LiveMarket')
    name: str | None = name_field()


@gs_dataclass
class MarketDataCoordinateValue(Base):
    coordinate: MarketDataCoordinate | None = None
    value: float | None = None
    name: str | None = name_field()


@gs_dataclass
class MarketDataPattern(Base):
    mkt_type: str | None = None
    mkt_asset: str | None = None
    mkt_class: str | None = None
    mkt_point: tuple[str | None, ...] | None = None
    mkt_quoting_style: str | None = None
    is_active: bool | None = None
    is_investment_grade: bool | None = None
    currency: Currency | None = None
    country_code: CountryCode | None = None
    gics_sector: str | None = None
    gics_industry_group: str | None = None
    gics_industry: str | None = None
    gics_sub_industry: str | None = None
    name: str | None = name_field()


@gs_dataclass
class MarketDataShock(Base):
    shock_type: MarketDataShockType | None = None
    value: float | None = None
    precision: float | None = None
    cap: float | None = None
    floor: float | None = None
    coordinate_cap: float | None = None
    coordinate_floor: float | None = None
    name: str | None = name_field()


@gs_dataclass
class PCOBenchmark(Base):
    selected: str | None = None
    options: tuple[PCOBenchmarkOptions | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class PCOCashBalance(Base):
    local_currency: Currency | None = None
    cash_balance_limits: tuple[str | None, ...] | None = None
    cash_reserve: str | None = None
    long_threshold: str | None = None
    short_threshold: str | None = None
    holding: str | None = None
    t0: str | None = None
    t1: str | None = None
    t2: str | None = None
    name: str | None = name_field()


@gs_dataclass
class PCOCurrencyWeight(Base):
    currency: Currency | None = None
    weight: str | None = None
    name: str | None = name_field()


@gs_dataclass
class PCOParameterValues(Base):
    currency: Currency | None = None
    value: FloatOrStr | None = None
    name: str | None = name_field()


@gs_dataclass
class PCOSettlements(Base):
    currency: Currency | None = None
    data: tuple[PCOSettlementsData | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class PCOShareClass(Base):
    total_net_assets: str | None = None
    estimated_switch: str | None = None
    estimated_net_subscription_effective_date: DateTime | None = None
    confirmed_net_subscription_effective_date: DateTime | None = None
    estimated_net_dividend: str | None = None
    confirmed_net_dividend: str | None = None
    net_subscriptions: tuple[PCONetSubscription | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class PCOTargetDeviation(Base):
    currency: Currency | None = None
    data: tuple[PCOTargetDeviationData | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class PCOUnrealisedMarkToMarket(Base):
    total: str | None = None
    next_settlement_date: DateTime | None = None
    next_settlement: str | None = None
    next_roll_date: DateTime | None = None
    roll_splits: tuple[PCORollSplitData | None, ...] | None = None
    historical_data: tuple[PCOMtMHistoricalData | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class PerformanceStatsRequest(Base):
    annualized_return: Op | None = None
    annualized_volatility: Op | None = None
    best_month: Op | None = None
    max_draw_down: Op | None = None
    max_draw_down_duration: Op | None = None
    positive_months: Op | None = None
    sharpe_ratio: Op | None = None
    sortino_ratio: Op | None = None
    worst_month: Op | None = None
    average_return: Op | None = None
    name: str | None = name_field()


@gs_dataclass
class PositionPriceInput(Base):
    asset_id: str | None = None
    quantity: float | None = None
    weight: float | None = None
    notional: float | None = None
    tags: tuple[PositionTag, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class PositionsRequest(Base):
    asset_id: str | None = None
    weight: float | None = None
    quantity: float | None = None
    notional: float | None = None
    tags: tuple[PositionTag, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class RiskRequestParameters(Base):
    csa_term: str | None = None
    raw_results: bool | None = False
    use_historical_diddles_only: bool | None = False
    market_behaviour: MarketBehaviour | None = MarketBehaviour.ContraintsBased
    name: str | None = name_field()


@gs_dataclass
class RollFwd(Scenario):
    date: DateOrTenor | None = None
    realise_fwd: bool | None = True
    holiday_calendar: PricingLocation | None = None
    scenario_type: str | None = static('RollFwd')
    name: str | None = name_field()


@gs_dataclass
class Sort(Base):
    column_name: str | None = None
    type_: SortType | None = renamed('type')
    direction: SortDirection | None = None
    name: str | None = name_field()


@gs_dataclass
class TimestampedMarket(BaseMarket):
    timestamp: DateTime | None = None
    location: PricingLocation | None = None
    base_date: Date | None = None
    market_type: str | None = static('TimestampedMarket')
    name: str | None = name_field()


@gs_dataclass
class WipiRequestFilter(Base):
    column: str | None = None
    operation: WipiFilterOperation | None = None
    value: FloatOrStr | None = None
    type_: WipiFilterType | None = renamed('type')
    name: str | None = name_field()


@gs_dataclass
class AssetScreenerCreditRequestFilters(Base):
    face_value: float | None = None
    direction: str | None = None
    liquidity_score: AssetScreenerRequestFilterLimits | None = None
    gs_charge_bps: AssetScreenerRequestFilterLimits | None = None
    gs_charge_dollars: AssetScreenerRequestFilterLimits | None = None
    duration: AssetScreenerRequestFilterLimits | None = None
    bbg_data: AssetScreenerBbgRequestFilter | None = None
    carbon_data: AssetScreenerCarbonRequestFilter | None = None
    esg_data: AssetScreenerESGRequestFilter | None = None
    issue_date: AssetScreenerRequestFilterDateLimits | None = None
    yield_: AssetScreenerRequestFilterLimits | None = renamed('yield')
    spread: AssetScreenerRequestFilterLimits | None = None
    z_spread: AssetScreenerRequestFilterLimits | None = None
    g_spread: AssetScreenerRequestFilterLimits | None = None
    mid_price: AssetScreenerRequestFilterLimits | None = None
    maturity: AssetScreenerRequestFilterLimits | None = None
    pb_data: AssetScreenerPbRequestFilter | None = None
    amount_outstanding: AssetScreenerRequestFilterLimits | None = None
    rating_standard_and_poors: AssetScreenerRequestStringOptions | None = None
    seniority: AssetScreenerRequestStringOptions | None = None
    ticker: AssetScreenerRequestStringOptions | None = None
    cusip: AssetScreenerRequestStringOptions | None = None
    isin: AssetScreenerRequestStringOptions | None = None
    currency: AssetScreenerRequestStringOptions | None = None
    gs_indicative_buy_price: AssetScreenerRequestFilterLimits | None = None
    gs_indicative_buy_quantity: AssetScreenerRequestFilterLimits | None = None
    gs_indicative_buy_spread: AssetScreenerRequestFilterLimits | None = None
    gs_indicative_buy_yield: AssetScreenerRequestFilterLimits | None = None
    gs_indicative_sell_price: AssetScreenerRequestFilterLimits | None = None
    gs_indicative_sell_quantity: AssetScreenerRequestFilterLimits | None = None
    gs_indicative_sell_spread: AssetScreenerRequestFilterLimits | None = None
    gs_indicative_sell_yield: AssetScreenerRequestFilterLimits | None = None
    region: AssetScreenerRequestStringOptions | None = None
    sector: AssetScreenerRequestStringOptions | None = None
    industry: AssetScreenerRequestStringOptions | None = None
    coupon_type: AssetScreenerRequestStringOptions | None = None
    private_placement_type: AssetScreenerRequestStringOptions | None = None
    universe: tuple | None = None
    name: str | None = name_field()


@gs_dataclass
class AssetStatsRequest(Base):
    last_updated_time: DateRange | None = None
    period: AssetStatsPeriod | None = None
    type_: AssetStatsType | None = renamed('type')
    stats: PerformanceStatsRequest | None = None
    name: str | None = name_field()


@gs_dataclass
class CSLCurrencyArray(Base):
    currency_values: tuple[CSLCurrency | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class CSLSchedule(Base):
    first_date: Date | None = None
    last_date: Date | None = None
    calendar_name: str | None = None
    period: str | None = None
    delay: str | None = None
    business_day_convention: str | None = None
    day_count_convention: str | None = None
    days_per_term: str | None = None
    delay_business_day_convention: str | None = None
    delay_calendar_name: str | None = None
    has_reset_date: bool | None = None
    term_formula: str | None = None
    extra_dates: tuple[CSLDateArrayNamedParam | None, ...] | None = None
    extra_dates_by_offset: tuple[CSLSymCaseNamedParam | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class ColumnDefinition(Base):
    render: ParameterRender | None = None
    name: str | None = None
    enable_cell_flashing: bool | None = None
    entity_property: str | None = None
    function: Function | None = None
    format_: ColumnFormat | None = renamed('format')
    width: float | None = None
    column_property: ColumnProperty | None = None
    column_operation: ColumnOperation | None = None
    expression: str | None = None
    expressions: tuple[str | None, ...] | None = None
    start_date: str | None = None
    end_date: str | None = None
    tooltip: str | None = None
    parent_column_name: str | None = None
    primary: bool | None = None
    pivots: tuple[str | None, ...] | None = None
    disable_cell_tooltips: bool | None = None


@gs_dataclass
class CurveScenario(Scenario):
    market_data_pattern: MarketDataPattern | None = None
    parallel_shift: float | None = None
    curve_shift: float | None = None
    pivot_point: float | None = None
    tenor_start: float | None = None
    tenor_end: float | None = None
    shock_type: MarketDataShockType | None = None
    scenario_type: str | None = static('CurveScenario')
    name: str | None = name_field()


@gs_dataclass
class EntityId(Base):
    id_: str | None = renamed('id')
    column_mappings: tuple[ColumnMappings | None, ...] | None = None
    color: str | None = None
    route_url: str | None = None
    name: str | None = name_field()


@gs_dataclass
class EqBasketRebalanceFrequency(Base):
    frequency_rule: EqBasketRebalanceCustomFrequencyRule | EqBasketRebalanceFrequencyRule | str | None = None
    holiday_calendar: EqBasketHolidayCalendar | None = None
    name: str | None = name_field()


@gs_dataclass
class FieldFilterMap(Base):
    issue_status_date: Date | tuple[Date, ...] | None = None
    internal_index_calc_region: str | tuple[str, ...] | None = None
    last_returns_start_date: Date | tuple[Date, ...] | None = None
    pl_id: str | tuple[str, ...] | None = None
    amount_outstanding: float | tuple[float, ...] | None = None
    asset_classifications_gics_sub_industry: str | tuple[str, ...] | None = None
    mdapi_class: str | tuple[str, ...] | None = None
    data_set_ids: tuple[str, ...] | tuple[tuple[str, ...], ...] | None = None
    call_first_date: Date | tuple[Date, ...] | None = None
    pb_client_id: str | tuple[str, ...] | None = None
    asset_parameters_start: str | tuple[str, ...] | None = None
    owner_id: str | tuple[str, ...] | None = None
    sec_db: str | tuple[str, ...] | None = renamed('secDB')
    economic_terms_hash: str | tuple[str, ...] | None = None
    objective: str | tuple[str, ...] | None = None
    simon_intl_asset_tags: str | tuple[str, ...] | None = None
    private_placement_type: str | tuple[str, ...] | None = None
    hedge_notional: float | tuple[float, ...] | None = None
    rank: float | tuple[float, ...] | None = None
    data_set_category: str | tuple[str, ...] | None = None
    pair_calculation: str | tuple[str, ...] | None = None
    asset_parameters_index_family: str | tuple[str, ...] | None = None
    created_by_id: str | tuple[str, ...] | None = None
    vehicle_type: str | tuple[str, ...] | None = None
    market_data_type: str | tuple[str, ...] | None = None
    asset_parameters_payer_day_count_fraction: str | tuple[str, ...] | None = None
    point_class: str | tuple[str, ...] | None = None
    asset_parameters_cap_floor: str | tuple[str, ...] | None = None
    asset_parameters_underlier_type: str | tuple[str, ...] | None = None
    asset_parameters_payer_currency: str | tuple[str, ...] | None = None
    minimum_increment: float | tuple[float, ...] | None = None
    settlement_date: Date | tuple[Date, ...] | None = None
    hedge_volatility: float | tuple[float, ...] | None = None
    version: float | tuple[float, ...] | None = None
    tags: str | tuple[str, ...] | None = None
    asset_classifications_gics_industry_group: str | tuple[str, ...] | None = None
    market_data_asset: str | tuple[str, ...] | None = None
    asset_classifications_is_primary: bool | tuple[bool, ...] | None = None
    styles: tuple[str, ...] | tuple[tuple[str, ...], ...] | None = None
    asset_parameters_total_quantity: float | tuple[float, ...] | None = None
    short_name: str | tuple[str, ...] | None = None
    asset_classifications_underliers_asset_class: str | tuple[str, ...] | None = None
    eid: str | tuple[str, ...] | None = None
    calculation_region: str | tuple[str, ...] | None = None
    jsn: str | tuple[str, ...] | None = None
    mkt_quoting_style: str | tuple[str, ...] | None = None
    mic: str | tuple[str, ...] | None = None
    hurdle_type: str | tuple[str, ...] | None = None
    ps_id: str | tuple[str, ...] | None = None
    final_close_date: Op | Date | tuple[Op | Date, ...] | None = None
    issue_status: str | tuple[str, ...] | None = None
    region_code: str | tuple[str, ...] | None = None
    dollar_cross: str | tuple[str, ...] | None = None
    portfolio_type: str | tuple[str, ...] | None = None
    vendor: MarketDataVendor | str | tuple[MarketDataVendor | str, ...] | None = None
    popularity: float | tuple[float, ...] | None = None
    currency: str | tuple[str, ...] | None = None
    term: str | tuple[str, ...] | None = None
    real_time_restriction_status: tuple[str, ...] | tuple[tuple[str, ...], ...] | None = None
    rating_fitch: str | tuple[str, ...] | None = None
    asset_parameters_clearing_house: str | tuple[str, ...] | None = None
    non_symbol_dimensions: str | tuple[str, ...] | None = None
    asset_parameters_option_style: str | tuple[str, ...] | None = None
    share_class_type: str | tuple[str, ...] | None = None
    asset_parameters_put_amount: FloatOrStr | tuple[FloatOrStr, ...] | None = None
    asset_parameters_underlier: str | tuple[str, ...] | None = None
    asset_parameters_floating_rate_designated_maturity: str | tuple[str, ...] | None = None
    next_rebalance_date: Op | Date | tuple[Date, ...] | None = None
    target_notional: float | tuple[float, ...] | None = None
    asset_parameters_tenor: str | tuple[str, ...] | None = None
    mkt_class: str | tuple[str, ...] | None = None
    asset_classifications_digital_asset_class: str | tuple[str, ...] | None = None
    delisted: str | tuple[str, ...] | None = None
    last_updated_since: DateTime | tuple[DateTime, ...] | None = None
    regional_focus: str | tuple[str, ...] | None = None
    asset_parameters_payer_designated_maturity: str | tuple[str, ...] | None = None
    tsdb_shortname: str | tuple[str, ...] | None = None
    seasonal_adjustment_short: str | tuple[str, ...] | None = None
    asset_parameters_exchange_currency: str | tuple[str, ...] | None = None
    asset_classifications_country_name: str | tuple[str, ...] | None = None
    management_fee: Op | float | tuple[Op | float, ...] | None = None
    asset_parameters_settlement_date: Op | Date | tuple[Date, ...] | None = None
    rating_moodys: str | tuple[str, ...] | None = None
    simon_id: str | tuple[str, ...] | None = None
    development_status: str | tuple[str, ...] | None = None
    cusip: str | tuple[str, ...] | None = None
    notes: str | tuple[str, ...] | None = None
    tags_to_exclude: str | tuple[str, ...] | None = None
    asset_parameters_floating_rate_option: str | tuple[str, ...] | None = None
    internal_index_calc_agent: bool | tuple[bool, ...] | None = None
    last_rebalance_date: Op | Date | tuple[Date, ...] | None = None
    rating_second_highest: str | tuple[str, ...] | None = None
    asset_classifications_country_code: str | tuple[str, ...] | None = None
    frequency: str | tuple[str, ...] | None = None
    option_type: str | tuple[str, ...] | None = None
    data_set_sub_category: str | tuple[str, ...] | None = None
    is_live: str | tuple[str, ...] | None = None
    is_legacy_pair_basket: bool | tuple[bool, ...] | None = None
    issuer_type: str | tuple[str, ...] | None = None
    plot_id: str | tuple[str, ...] | None = None
    asset_parameters_pricing_location: str | tuple[str, ...] | None = None
    asset_parameters_coupon: float | tuple[float, ...] | None = None
    asset_parameters_identifier: str | tuple[str, ...] | None = None
    asset_parameters_last_fixing_date: str | tuple[str, ...] | None = None
    data_product: str | tuple[str, ...] | None = None
    mq_symbol: str | tuple[str, ...] | None = None
    sectors: str | tuple[str, ...] | None = None
    asset_parameters_method_of_settlement: str | tuple[str, ...] | None = None
    redemption_notice_period: Op | float | tuple[Op | float, ...] | None = None
    multiplier: float | tuple[float, ...] | None = None
    asset_parameters_payer_rate_option: str | tuple[str, ...] | None = None
    market_data_point: tuple[str, ...] | tuple[tuple[str, ...], ...] | None = None
    external: bool | tuple[bool, ...] | None = None
    sts_fx_currency: str | tuple[str, ...] | None = None
    wpk: str | tuple[str, ...] | None = None
    hedge_annualized_volatility: float | tuple[float, ...] | None = None
    fix_order_routing_region: str | tuple[str, ...] | None = None
    name: str | tuple[str, ...] | None = None
    aum: Op | float | tuple[Op | float, ...] | None = None
    asset_parameters_expiration_date: Op | DateOrTenor | tuple[DateOrTenor, ...] | None = None
    exchange: str | tuple[str, ...] | None = None
    folder_name: str | tuple[str, ...] | None = None
    region: str | tuple[str, ...] | None = None
    cid: str | tuple[str, ...] | None = None
    onboarded: bool | tuple[bool, ...] | None = None
    live_date: Op | Date | tuple[Op | Date, ...] | None = None
    issue_price: float | tuple[float, ...] | None = None
    sink_factor: float | tuple[float, ...] | None = None
    underlying_data_set_id: str | tuple[str, ...] | None = None
    asset_classifications_gics_sector: str | tuple[str, ...] | None = None
    prime_id: str | tuple[str, ...] | None = None
    asset_parameters_payer_frequency: str | tuple[str, ...] | None = None
    asset_parameters_notional_amount_in_other_currency: float | tuple[float, ...] | None = None
    sts_asset_name: str | tuple[str, ...] | None = None
    asset_parameters_pair: str | tuple[str, ...] | None = None
    description: str | tuple[str, ...] | None = None
    asset_classifications_is_country_primary: bool | tuple[bool, ...] | None = None
    title: str | tuple[str, ...] | None = None
    net_exposure_classification: str | tuple[str, ...] | None = None
    asset_parameters_strike_price: FloatOrStr | tuple[FloatOrStr, ...] | None = None
    coupon_type: str | tuple[str, ...] | None = None
    last_updated_by_id: str | tuple[str, ...] | None = None
    asset_parameters_forward_price: FloatOrStr | tuple[FloatOrStr, ...] | None = None
    clone_parent_id: str | tuple[str, ...] | None = None
    company: str | tuple[str, ...] | None = None
    gate_type: str | tuple[str, ...] | None = None
    issue_date: Date | tuple[Date, ...] | None = None
    expiration_date: Date | tuple[Date, ...] | None = None
    coverage: str | tuple[str, ...] | None = None
    ticker: str | tuple[str, ...] | None = None
    asset_parameters_receiver_rate_option: str | tuple[str, ...] | None = None
    coin_metrics_id: str | tuple[str, ...] | None = None
    call_last_date: Date | tuple[Date, ...] | None = None
    sts_rates_country: str | tuple[str, ...] | None = None
    asset_parameters_payer_spread: str | tuple[str, ...] | None = None
    asset_parameters_premium_payment_date: Op | str | tuple[str, ...] | None = None
    latest_execution_time: DateTime | tuple[DateTime, ...] | None = None
    asset_parameters_forward_rate: float | tuple[float, ...] | None = None
    asset_classifications_digital_asset_industry: str | tuple[str, ...] | None = None
    asset_parameters_receiver_designated_maturity: str | tuple[str, ...] | None = None
    gate: float | tuple[float, ...] | None = None
    multi_tags: str | tuple[str, ...] | None = None
    gsn: str | tuple[str, ...] | None = None
    gss: str | tuple[str, ...] | None = None
    rating_linear: float | tuple[float, ...] | None = None
    asset_class: str | tuple[str, ...] | None = None
    asset_classifications_vendor: str | tuple[str, ...] | None = None
    cm_id: str | tuple[str, ...] | None = None
    asset_parameters_index: str | tuple[str, ...] | None = None
    type_: AssetType | RiskModelType | tuple[AssetType | RiskModelType, ...] | None = renamed('type')
    gsideid: str | tuple[str, ...] | None = None
    ric: str | tuple[str, ...] | None = None
    mdapi: str | tuple[str, ...] | None = None
    issuer: str | tuple[str, ...] | None = None
    position_source_id: str | tuple[str, ...] | None = None
    measures: str | tuple[str, ...] | None = None
    asset_parameters_floating_rate_day_count_fraction: str | tuple[str, ...] | None = None
    first_close_date: Op | Date | tuple[Op | Date, ...] | None = None
    asset_parameters_notional_amount: float | tuple[float, ...] | None = None
    strategy_aum: Op | float | tuple[Op | float, ...] | None = None
    action: str | tuple[str, ...] | None = None
    id_: str | tuple[str, ...] | None = renamed('id')
    asset_parameters_call_amount: FloatOrStr | tuple[FloatOrStr, ...] | None = None
    asset_parameters_seniority: str | tuple[str, ...] | None = None
    redemption_date: Date | tuple[Date, ...] | None = None
    identifier: str | tuple[str, ...] | None = None
    sec_name: str | tuple[str, ...] | None = None
    index_create_source: str | tuple[str, ...] | None = None
    sub_region: str | tuple[str, ...] | None = None
    asset_parameters_index2_tenor: str | tuple[str, ...] | None = None
    asset_parameters_receiver_day_count_fraction: str | tuple[str, ...] | None = None
    asset_parameters_notional_currency: str | tuple[str, ...] | None = None
    sedol: str | tuple[str, ...] | None = None
    mkt_asset: str | tuple[str, ...] | None = None
    open_to_sma: bool | tuple[bool, ...] | None = renamed('openToSMA')
    rating_standard_and_poors: str | tuple[str, ...] | None = None
    asset_types: tuple[AssetType, ...] | tuple[tuple[AssetType, ...], ...] | None = None
    bcid: str | tuple[str, ...] | None = None
    asset_parameters_credit_index_series: str | tuple[str, ...] | None = None
    vintage: float | tuple[float, ...] | None = None
    gsid: str | tuple[str, ...] | None = None
    asset_classifications_digital_asset_subsector: str | tuple[str, ...] | None = None
    tdapi: str | tuple[str, ...] | None = None
    last_updated_message: str | tuple[str, ...] | None = None
    trading_restriction: bool | tuple[bool, ...] | None = None
    rcic: str | tuple[str, ...] | None = None
    name_raw: str | tuple[str, ...] | None = None
    status: str | tuple[str, ...] | None = None
    asset_parameters_pay_or_receive: str | tuple[str, ...] | None = None
    domains_data: str | tuple[str, ...] | None = None
    client_name: str | tuple[str, ...] | None = None
    asset_parameters_index_series: float | tuple[float, ...] | None = None
    asset_classifications_gics_industry: str | tuple[str, ...] | None = None
    on_behalf_of: str | tuple[str, ...] | None = None
    increment: str | tuple[str, ...] | None = None
    accrued_interest_standard: float | tuple[float, ...] | None = None
    enabled: str | tuple[str, ...] | None = None
    sectors_raw: str | tuple[str, ...] | None = None
    sts_commodity: str | tuple[str, ...] | None = None
    sts_commodity_sector: str | tuple[str, ...] | None = None
    open_to_portable_alpha: bool | tuple[bool, ...] | None = None
    asset_parameters_receiver_frequency: str | tuple[str, ...] | None = None
    position_source_name: str | tuple[str, ...] | None = None
    gsid_equivalent: str | tuple[str, ...] | None = None
    categories: str | tuple[str, ...] | None = None
    symbol_dimensions: str | tuple[str, ...] | None = None
    ext_mkt_asset: str | tuple[str, ...] | None = None
    asset_parameters_fixed_rate_frequency: str | tuple[str, ...] | None = None
    coupon: float | tuple[float, ...] | None = None
    compliance_restricted_status: str | tuple[str, ...] | None = None
    side_pocket: str | tuple[str, ...] | None = None
    quoting_style: str | tuple[str, ...] | None = None
    is_entity: bool | tuple[bool, ...] | None = None
    scenario_group_id: str | tuple[str, ...] | None = None
    asset_parameters_trade_as: str | tuple[str, ...] | None = None
    redemption_period: str | tuple[str, ...] | None = None
    sts_credit_market: str | tuple[str, ...] | None = None
    asset_parameters_issuer_type: str | tuple[str, ...] | None = None
    bbid: str | tuple[str, ...] | None = None
    asset_classifications_risk_country_code: str | tuple[str, ...] | None = None
    asset_classifications_digital_asset_sector: str | tuple[str, ...] | None = None
    sts_em_dm: str | tuple[str, ...] | None = None
    asset_parameters_receiver_currency: str | tuple[str, ...] | None = None
    issue_size: float | tuple[float, ...] | None = None
    returns_enabled: bool | tuple[bool, ...] | None = None
    asset_parameters_settlement: str | tuple[str, ...] | None = None
    seniority: str | tuple[str, ...] | None = None
    primary_country_ric: str | tuple[str, ...] | None = None
    asset_parameters_expiration_time: Op | str | tuple[str, ...] | None = None
    is_pair_basket: bool | tuple[bool, ...] | None = None
    asset_parameters_index_version: float | tuple[float, ...] | None = None
    asset_classifications_digital_asset_market: str | tuple[str, ...] | None = None
    asset_parameters_commodity_reference_price: str | tuple[str, ...] | None = None
    default_backcast: bool | tuple[bool, ...] | None = None
    asset_parameters_number_of_shares: float | tuple[float, ...] | None = None
    use_machine_learning: bool | tuple[bool, ...] | None = None
    performance_fee: Op | float | tuple[Op | float, ...] | None = None
    report_type: str | tuple[str, ...] | None = None
    lockup: Op | float | tuple[Op | float, ...] | None = None
    lockup_type: str | tuple[str, ...] | None = None
    underlying_asset_ids: str | tuple[str, ...] | None = None
    encoded_stats: str | tuple[str, ...] | None = None
    asset_parameters_fee_currency: str | tuple[str, ...] | None = None
    pnode_id: str | tuple[str, ...] | None = None
    backtest_type: str | tuple[str, ...] | None = None
    asset_parameters_issuer: str | tuple[str, ...] | None = None
    exchange_code: str | tuple[str, ...] | None = None
    asset_parameters_strike: FloatOrStr | tuple[FloatOrStr, ...] | None = None
    oe_id: str | tuple[str, ...] | None = None
    asset_parameters_termination_date: DateOrTenor | tuple[DateOrTenor, ...] | None = None
    resource: str | tuple[str, ...] | None = None
    bbid_equivalent: str | tuple[str, ...] | None = None
    asset_parameters_receiver_spread: str | tuple[str, ...] | None = None
    valoren: str | tuple[str, ...] | None = None
    asset_parameters_effective_date: str | tuple[str, ...] | None = None
    hurdle: Op | float | tuple[Op | float, ...] | None = None
    asset_parameters_fixed_rate_day_count_fraction: str | tuple[str, ...] | None = None
    asset_parameters_number_of_options: float | tuple[float, ...] | None = None
    auto_tags: str | tuple[str, ...] | None = None
    short_description: str | tuple[str, ...] | None = None
    ext_mkt_class: str | tuple[str, ...] | None = None
    mkt_point1: str | tuple[str, ...] | None = None
    portfolio_managers: str | tuple[str, ...] | None = None
    asset_parameters_commodity_sector: str | tuple[str, ...] | None = None
    hedge_tracking_error: float | tuple[float, ...] | None = None
    supra_strategy: str | tuple[str, ...] | None = None
    asset_parameters_coupon_type: str | tuple[str, ...] | None = None
    asset_parameters_put_currency: str | tuple[str, ...] | None = None
    term_status: str | tuple[str, ...] | None = None
    market_cap_category: str | tuple[str, ...] | None = None
    wi_id: str | tuple[str, ...] | None = None
    asset_parameters_call_currency: str | tuple[str, ...] | None = None
    mkt_point3: str | tuple[str, ...] | None = None
    display_id: str | tuple[str, ...] | None = None
    mkt_point2: str | tuple[str, ...] | None = None
    strike_price: float | tuple[float, ...] | None = None
    mkt_point4: str | tuple[str, ...] | None = None
    risk_packages: tuple[str, ...] | tuple[tuple[str, ...], ...] | None = None
    units: str | tuple[str, ...] | None = None
    em_id: str | tuple[str, ...] | None = None
    sts_credit_region: str | tuple[str, ...] | None = None
    ext_mkt_point3: str | tuple[str, ...] | None = None
    asset_classifications_risk_country_name: str | tuple[str, ...] | None = None
    asset_parameters_vendor: str | tuple[str, ...] | None = None
    asset_parameters_index1_tenor: str | tuple[str, ...] | None = None
    mkt_type: str | tuple[str, ...] | None = None
    alias: str | tuple[str, ...] | None = None
    is_public: bool | tuple[bool, ...] | None = None
    ext_mkt_point1: str | tuple[str, ...] | None = None
    product_type: str | tuple[str, ...] | None = None
    ext_mkt_point2: str | tuple[str, ...] | None = None
    sub_region_code: str | tuple[str, ...] | None = None
    last_returns_end_date: Date | tuple[Date, ...] | None = None
    asset_parameters_fixed_rate: FloatOrStr | tuple[FloatOrStr, ...] | None = None
    asset_parameters_option_type: OptionType | str | tuple[OptionType | str, ...] | None = None
    tsdb_synced_symbol: bool | tuple[bool, ...] | None = None
    position_source_type: str | tuple[str, ...] | None = None
    asset_parameters_multiplier: float | tuple[float, ...] | None = None
    cross: str | tuple[str, ...] | None = None
    lms_id: str | tuple[str, ...] | None = None
    flagship: bool | tuple[bool, ...] | None = None
    minimum_denomination: float | tuple[float, ...] | None = None
    in_code: bool | tuple[bool, ...] | None = None
    asset_parameters_strike_price_relative: FloatOrStr | tuple[FloatOrStr, ...] | None = None
    sts_rates_maturity: str | tuple[str, ...] | None = None
    sts_include_sstk_analytics: bool | tuple[bool, ...] | None = None
    position_source: str | tuple[str, ...] | None = None
    listed: bool | tuple[bool, ...] | None = None
    non_owner_id: str | tuple[str, ...] | None = None
    latest_end_date: Date | tuple[Date, ...] | None = None
    shock_style: str | tuple[str, ...] | None = None
    g10_currency: bool | tuple[bool, ...] | None = None
    strategy: str | tuple[str, ...] | None = None
    vintage_name: str | tuple[str, ...] | None = None
    methodology: str | tuple[str, ...] | None = None
    isin: str | tuple[str, ...] | None = None
    asset_parameters_strike_type: str | tuple[str, ...] | None = None


@gs_dataclass
class IndexCurveShift(Scenario):
    market_data_pattern: MarketDataPattern | None = None
    freeze_pattern: MarketDataPattern | None = None
    annualised_parallel_shift: float | None = None
    annualised_slope_shift: float | None = None
    cutoff: float | None = None
    floor: float | None = None
    tenor: str | None = None
    rate_option: str | None = None
    bucket_shift: float | None = None
    bucket_start: Date | None = None
    bucket_end: Date | None = None
    ir_delta_shocks: HashableMap[str, float] | None = None
    denominated: str | None = None
    scenario_type: str | None = static('IndexCurveShift')
    name: str | None = name_field()


@gs_dataclass
class MarketDataPatternAndShock(Base):
    pattern: MarketDataPattern | None = None
    shock: MarketDataShock | None = None
    name: str | None = name_field()


@gs_dataclass
class MarketDataVolShockScenario(Scenario):
    pattern: MarketDataPattern | None = None
    shock_type: MarketDataShockType | None = None
    vol_levels: tuple[MarketDataVolSlice | None, ...] | None = None
    ref_spot: float | None = None
    scenario_type: str | None = static('MarketDataVolShockScenario')
    name: str | None = name_field()


@gs_dataclass
class PCOExposureLeg(Base):
    local_to_base_rate: str | None = None
    local_nav_limits: tuple[str | None, ...] | None = None
    base_nav_limits: tuple[str | None, ...] | None = None
    all_approved_hedge_ratio: str | None = None
    show_all_approved_hedge_ratio: bool | None = None
    hedge_ratio: str | None = None
    exposure_ratio: str | None = None
    benchmark_ratio: str | None = None
    local_currency: Currency | None = None
    target_ratio: str | None = None
    benchmark: PCOBenchmark | None = None
    long_rebalance_threshold: str | None = None
    short_rebalance_threshold: str | None = None
    base_nav: str | None = None
    local_nav: str | None = None
    base_fx_forward: str | None = None
    local_fx_forward: str | None = None
    auto_roll: bool | None = None
    exposure_currencies: tuple[Currency | None, ...] | None = None
    roll_date: DateTime | None = None
    name: str | None = name_field()


@gs_dataclass
class PCOSecurityWeight(Base):
    security_type: str | None = None
    currency_weights: tuple[PCOCurrencyWeight | None, ...] | None = None
    settlement_currency: Currency | None = None
    name: str | None = name_field()


@gs_dataclass
class User(Base):
    company: str | None = None
    id_: str | None = renamed('id')
    country: str | None = None
    city: str | None = None
    region: str | None = None
    email: str | None = None
    name: str | None = None
    internal: bool | None = None
    system_user: bool | None = None
    app_user: bool | None = None
    analytics_id: str | None = None
    eaa_company: str | None = None
    root_oe_id: str | None = renamed('rootOEId')
    oe_id: str | None = None
    drg_id: str | None = None
    root_oe_name: str | None = renamed('rootOEName')
    oe_name: str | None = None
    oe_alias: int | None = None
    coverage: tuple[DictLike | None, ...] | None = None
    internal_email: str | None = None
    kerberos: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    internal_id: str | None = renamed('internalID')
    mi_fidii_trade_idea_declined: str | None = renamed('miFIDIITradeIdeaDeclined')
    department_code: str | None = None
    department_name: str | None = None
    division_name: str | None = None
    business_unit: str | None = None
    title: str | None = None
    pmd: bool | None = None
    login: str | None = None
    tokens: tuple[str | None, ...] | None = None
    roles: tuple[str | None, ...] | None = None
    groups: tuple[str | None, ...] | None = None
    created_by_id: str | None = None
    created_time: DateTime | None = None
    last_updated_by_id: str | None = None
    last_updated_time: DateTime | None = None
    entitlements: Entitlements | None = None
    app_managers: tuple[str | None, ...] | None = None
    contact_sources: tuple[str | None, ...] | None = None


@gs_dataclass
class AssetParameters(Base):
    basket_type: str | None = None
    style: str | None = None
    index_calculation_type: str | None = None
    index_return_type: str | None = None
    index_divisor: float | None = None
    currency: Currency | None = None
    quote_currency: Currency | None = None
    index_initial_price: float | None = None
    initial_pricing_date: Date | None = None
    expiration_date: Date | None = None
    expiration_location: str | None = None
    number_of_shares: float | None = None
    option_style: str | None = None
    option_type: OptionType | None = None
    settlement_date: Date | None = None
    settlement_type: str | None = None
    strike_price: FloatOrStr | None = None
    put_currency: Currency | None = None
    put_amount: float | None = None
    automatic_exercise: bool | None = None
    call_amount: float | None = None
    call_currency: Currency | None = None
    exercise_time: str | None = None
    multiplier: float | None = None
    premium_payment_date: Date | None = None
    premium: float | None = None
    premium_currency: Currency | None = None
    callable_: bool | None = renamed('callable')
    puttable: bool | None = None
    perpetual: bool | None = None
    seniority: str | None = None
    coupon_type: str | None = None
    index: str | None = None
    index_term: str | None = None
    index_margin: float | None = None
    coupon: float | None = None
    issue_date: Date | None = None
    issuer: str | None = None
    issuer_country_code: str | None = None
    issuer_type: str | None = None
    issue_size: float | None = None
    commodity_sector: CommoditySector | None = None
    pricing_location: PricingLocation | None = None
    contract_months: tuple[str | None, ...] | None = None
    g10_currency: bool | None = None
    portfolio_id: str | None = None
    hedge_id: str | None = None
    ultimate_ticker: str | None = None
    strategy: str | None = None
    exchange_currency: Currency | None = None
    region: str | None = None
    delivery_point: str | None = None
    pricing_index: str | None = None
    common_code: str | None = None
    issuer_id: str | None = None
    contract_month: str | None = None
    bloomberg_collateral_classification: str | None = None
    bloomberg_publish_parameters: BloombergPublishParameters | None = None
    load_type: str | None = None
    contract_unit: str | None = None
    index_approval_ids: tuple[str | None, ...] | None = None
    is_pair_basket: bool | None = None
    is_legacy_pair_basket: bool | None = None
    fixed_rate_day_count_fraction: DayCountFraction | None = None
    floating_rate_day_count_fraction: DayCountFraction | None = None
    forward_price: float | None = None
    pair_calculation: str | None = None
    pay_day_count_fraction: DayCountFraction | None = None
    receive_day_count_fraction: DayCountFraction | None = None
    pay_frequency: str | None = None
    receive_frequency: str | None = None
    resettable_leg: PayReceive | None = None
    inflation_lag: str | None = None
    fx_index: str | None = None
    index_notes: str | None = None
    index_not_trading_reasons: IndexNotTradingReasons | None = None
    trade_as: str | None = None
    clone_parent_id: str | None = None
    on_behalf_of: str | None = None
    index_calculation_agent: str | None = None
    product_type: ProductType | None = None
    vendor: str | None = None
    call_first_date: Date | None = None
    call_last_date: Date | None = None
    amount_outstanding: float | None = None
    covered_bond: bool | None = None
    issue_status: str | None = None
    issue_status_date: Date | None = None
    issue_price: float | None = None
    sinkable: bool | None = None
    sink_factor: float | None = None
    accrued_interest_standard: float | None = None
    redemption_date: Date | None = None
    redemption_price: float | None = None
    redemption_amount: float | None = None
    redemption_percent: float | None = None
    private_placement_type: str | None = None
    minimum_piece: float | None = None
    minimum_increment: float | None = None
    next_coupon_payment: Date | None = None
    minimum_denomination: float | None = None
    default_backcast: bool | None = None
    index_precision: float | None = None
    official_side: Side | None = None
    valuation_source: BasketValuationSource | None = None
    close_time: DateTime | None = None
    credit_index_series: str | None = None
    reference_entity: str | None = None
    restructuring_type: str | None = None
    underlying_type: str | None = None
    underlier: str | None = None
    next_rebalance_date: Date | None = None
    last_rebalance_date: Date | None = None
    last_rebalance_approval_id: str | None = None
    target_notional: float | None = None
    rebalance_frequency: EqBasketRebalanceFrequency | None = None
    historical_methodology: EqBasketHistoryMethodology | None = None
    cash_reinvestment_treatment: CashReinvestmentTreatment | None = None
    benchmark: str | None = None
    attribution_dataset_id: str | None = static('STSATTR')
    name: str | None = name_field()


@gs_dataclass
class CSLScheduleArray(Base):
    schedule_values: tuple[CSLSchedule | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class EqBasketRebalanceCalendar(Base):
    frequency_rule: EqBasketRebalanceFrequency | None = None
    date_override: EqBasketRebalanceDateOverride | None = None
    name: str | None = name_field()


@gs_dataclass
class MarketDataShockBasedScenario(Scenario):
    shocks: tuple[MarketDataPatternAndShock | None, ...] | None = None
    scenario_type: str | None = static('MarketDataShockBasedScenario')
    name: str | None = name_field()


@gs_dataclass
class OverlayMarket(SingleMarket):
    base_market: Polymorphic[BaseMarket] | None = None
    market_data: tuple[MarketDataCoordinateValue | None, ...] | None = None
    market_model_data: str | None = None
    market_type: str | None = static('OverlayMarket')
    name: str | None = name_field()


@gs_dataclass
class PCOExposure(Base):
    last_data_updated_date_time: DateTime | None = None
    nav_includes_fx_hedges: bool | None = None
    use_fx_rate_on_base_fx_forward: bool | None = None
    last_generate_orders_date_time: DateTime | None = None
    legs: tuple[PCOExposureLeg | None, ...] | None = None
    adjustments: PCOExposureAdjustments | None = None
    ratio_mode: str | None = None
    hedge_calc_currency: PCOCurrencyType | None = None
    name: str | None = name_field()


@gs_dataclass
class PCOSecurity(Base):
    weights: PCOSecurityWeight | None = None
    base_currency_exposure_limits: tuple[str | None, ...] | None = None
    hedge_ratio: str | None = None
    local_currency: Currency | None = None
    base_currency: Currency | None = None
    base_currency_exposure: str | None = None
    local_currency_exposure: str | None = None
    security_name: str | None = None
    name: str | None = name_field()


@gs_dataclass
class RiskMeasure(Base):
    asset_class: AssetClass | None = None
    measure_type: RiskMeasureType | None = None
    unit: RiskMeasureUnit | None = None
    parameters: Polymorphic[RiskMeasureParameter] | None = None
    value: FloatOrStr | None = None
    name: str | None = name_field()


@gs_dataclass
class RowGroup(Base):
    name: str | None = None
    entity_ids: tuple[EntityId | None, ...] | None = None
    movers: Movers | None = None
    sort: Sort | None = None
    export: ExportParameters | None = None


@gs_dataclass
class DataSetFieldMap(Base):
    data_set_id: str | None = None
    field_: str | None = renamed('field')
    results_field: str | None = None
    risk_measure: RiskMeasure | None = None
    name: str | None = name_field()


@gs_dataclass
class EntityQuery(Base):
    format_: Format | None = renamed('format')
    where: FieldFilterMap | None = None
    as_of_time: DateTime | None = None
    last_updated_since: DateTime | None = None
    date: Date | None = None
    time: DateTime | None = None
    delay: int | None = None
    order_by: tuple[DictLike | str, ...] | None = None
    scroll: str | None = None
    scroll_id: str | None = None
    fields: tuple[DictLike | str, ...] | None = None
    limit: int | None = None
    offset: int | None = None
    vendor: str | None = None
    name: str | None = name_field()


@gs_dataclass
class MeasureScenario(Scenario):
    risk_measure: RiskMeasure | None = None
    value: float | None = None
    scenario_type: str | None = static('MeasureScenario')
    name: str | None = name_field()


@gs_dataclass
class MonitorParameters(Base):
    column_definitions: tuple[ColumnDefinition | None, ...] | None = None
    row_groups: tuple[RowGroup | None, ...] | None = None
    export: ExportParameters | None = None
    ignore_business_day_logic: bool | None = None
    horizontal_scroll: bool | None = None
    mid_value_average: bool | None = None
    aggregate_queries: bool | None = None
    row_heatmap: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class PCOSecurityBreakdown(Base):
    breakdown_currency_type: PCOCurrencyType | None = None
    last_security_breakdown_update_time: DateTime | None = None
    securities: tuple[PCOSecurity | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class Position(Base):
    asset_id: str | None = None
    quantity: float | None = None
    weight: float | None = None
    notional: float | None = None
    party_to: SimpleParty | None = None
    party_from: SimpleParty | None = None
    trade_on: BasketPositionTradeOn | None = None
    external_ids: tuple[DictLike | None, ...] | None = None
    margin_ids: tuple[DictLike | None, ...] | None = None
    tags: tuple[PositionTag | None, ...] | None = None
    instrument: Polymorphic[InstrumentBase] | None = None
    description: str | None = None
    error: str | None = None
    name: str | None = name_field()


@gs_dataclass
class RelativeMarket(Base):
    from_market: Polymorphic[SingleMarket] | None = None
    to_market: Polymorphic[SingleMarket] | None = None
    market_type: str | None = static('RelativeMarket')
    name: str | None = name_field()


@gs_dataclass
class CompositeScenario(Scenario):
    scenarios: tuple[Polymorphic[Scenario] | None, ...] | None = None
    scenario_type: str | None = static('CompositeScenario')
    name: str | None = name_field()


@gs_dataclass
class MultiScenario(Scenario):
    scenarios: tuple[Polymorphic[Scenario] | None, ...] | None = None
    scenario_type: str | None = static('MultiScenario')
    name: str | None = name_field()


@gs_dataclass
class PositionSetRequest(Base):
    date: Date | None = None
    positions: tuple[PositionsRequest, ...] | None = None
    target_notional: float | None = None
    name: str | None = name_field()


@gs_dataclass
class PricingDateAndMarketDataAsOf(Base):
    pricing_date: Date | None = None
    market_data_as_of: DateOrDateTime | None = None
    market: AnyMarket | None = None
    name: str | None = name_field()


@gs_dataclass
class LiquidityRequest(Base):
    notional: float | None = None
    positions: tuple[Position | None, ...] | tuple[WeightedPosition | None, ...] | None = None
    risk_model: str | None = None
    date: Date | None = None
    currency: Currency | None = None
    participation_rate: float | None = None
    execution_horizon: float | None = None
    execution_start_time: DateTime | None = None
    execution_end_time: DateTime | None = None
    benchmark_id: str | None = None
    measures: tuple[LiquidityMeasure | None, ...] | None = None
    time_series_benchmark_ids: tuple[str | None, ...] | None = None
    time_series_start_date: Date | None = None
    time_series_end_date: Date | None = None
    format_: Format | None = renamed('format')
    report_parameters: LiquidityReportParameters | None = None
    explode_positions: bool | None = False
    name: str | None = None


@gs_dataclass
class PositionSet(Base):
    positions: tuple[Position | None, ...] | None = None
    position_date: Date | None = None
    id_: str | None = renamed('id')
    last_update_time: DateTime | None = None
    type_: str | None = renamed('type')
    divisor: float | None = None
    weighting_strategy: PositionSetWeightingStrategy | None = None
    last_updated_time: DateTime | None = None
    name: str | None = name_field()


@gs_dataclass
class RiskPosition(Base):
    instrument: Polymorphic[Priceable] | None = None
    instrument_name: str | None = None
    quantity: float | None = None
    name: str | None = name_field()


@gs_dataclass
class RiskRequest(Base):
    positions: tuple[RiskPosition | None, ...] | None = None
    measures: tuple[RiskMeasure | None, ...] | None = None
    pricing_and_market_data_as_of: tuple[PricingDateAndMarketDataAsOf | None, ...] | None = None
    pricing_location: PricingLocation | None = None
    wait_for_results: bool | None = False
    scenario: MarketDataScenario | None = None
    parameters: RiskRequestParameters | None = None
    request_visible_to_gs: bool | None = False
    use_cache: bool | None = False
    priority: int | None = None
    name: str | None = name_field()


@gs_dataclass
class ReportParameters(Base):
    approval_id: str | None = None
    asset_class: AssetClass | None = None
    transaction_cost_model: str | None = None
    trading_cost: float | None = None
    servicing_cost_long: float | None = None
    servicing_cost_short: float | None = None
    region: str | None = None
    risk_model: str | None = None
    benchmark: str | None = None
    blended_benchmark: tuple[BlendedBenchmarkAttribute | None, ...] | None = None
    tags: tuple[PositionTag | None, ...] | None = None
    aggregate_by_tag_name: str | None = None
    fx_hedged: bool | None = None
    include_risk_free_attribution: bool | None = None
    rebalance_calendar: EqBasketRebalanceCalendar | None = None
    cash_reinvestment_treatment: CashReinvestmentTreatment | None = None
    historical_methodology: EqBasketHistoryMethodology | None = None
    backtest_parameters: EqBasketBacktestParameters | None = None
    bloomberg_publish_parameters: BloombergPublishParameters | None = None
    publish_to_bloomberg: bool | None = None
    publish_to_reuters: bool | None = None
    publish_to_factset: bool | None = None
    is_silent_update: bool | None = None
    include_price_history: bool | None = None
    index_update: bool | None = None
    index_rebalance: bool | None = None
    export_rebalance: bool | None = None
    index_source_id: str | None = None
    basket_action: BasketAction | None = None
    api_domain: bool | None = None
    initial_price: float | None = None
    stock_level_exposures: bool | None = None
    explode_positions: bool | None = None
    scenario_id: str | None = None
    scenario_ids: tuple[str | None, ...] | None = None
    scenario_group_id: str | None = None
    scenario_type: ScenarioType | None = None
    market_model_id: str | None = None
    risk_measures: tuple[RiskMeasure | None, ...] | None = None
    initial_pricing_date: Date | None = None
    backcast: bool | None = None
    risk_request: RiskRequest | None = None
    subscription_parameters: ReportSubscriptionParameters | None = None
    thresholds: tuple[SystematicHedgeThreshold | None, ...] | None = None
    frequency: str | None = None
    multi_hedge_id: str | None = None
    participation_rate: float | None = None
    approve_rebalance: bool | None = None
    auto_approved_rebalance: bool | None = None
    use_risk_request_batch_mode: bool | None = None
    limited_access_assets: tuple[str | None, ...] | None = None
    corporate_action_restricted_assets: tuple[str | None, ...] | None = None
    backcast_dates: tuple[Date | None, ...] | None = None
    base_currency: Currency | None = None
    local_currency: Currency | None = None
    fund_calendar: str | None = None
    calculation_currency: PCOCurrencyType | None = None
    hedge_settlement_interval: tuple[PCOParameterValues | None, ...] | None = None
    hedge_settlement_day: tuple[PCOParameterValues | None, ...] | None = None
    roll_horizon: tuple[PCOParameterValues | None, ...] | None = None
    roll_split_days: int | None = None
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
    fixing_descriptions: tuple[str | None, ...] | None = None
    pco_origin: PCOOrigin | None = None
    pco_action_type: PCOActionType | None = None
    security_breakdown: PCOSecurityBreakdown | None = None
    version: str | None = None
    roll_currency: tuple[PCOParameterValues | None, ...] | None = None
    user_modified_fields: tuple[str | None, ...] | None = None
    use_live_market: bool | None = None
    basket_ready_for_trade: bool | None = None
    allow_in_position_rebalance: bool | None = None
    weighting_strategy: PositionSetWeightingStrategy | None = None
    on_behalf_of: str | None = None
    dependency_report_ids: tuple[str | None, ...] | None = None
    publicly_visible: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class Report(Base):
    position_source_id: str | None = None
    position_source_type: PositionSourceType | None = None
    type_: ReportType | None = renamed('type')
    parameters: ReportParameters | None = None
    calculation_time: float | None = None
    data_set_id: str | None = None
    asset_id: str | None = None
    created_by_id: str | None = None
    created_time: DateTime | None = None
    entitlements: Entitlements | None = None
    earliest_start_date: Date | None = None
    entitlement_exclusions: EntitlementExclusions | None = None
    id_: str | None = renamed('id')
    last_updated_by_id: str | None = None
    last_updated_time: DateTime | None = None
    measures: tuple[ReportMeasures | None, ...] | None = None
    name: str | None = None
    owner_id: str | None = None
    status: ReportStatus | None = None
    latest_execution_time: DateTime | None = None
    latest_end_date: Date | None = None
    percentage_complete: float | None = None


@gs_dataclass
class ReportScheduleRequest(Base):
    parameters: ReportParameters | None = None
    end_date: Date | None = None
    start_date: Date | None = None
    time: DateTime | None = None
    use_close_date: Date | None = None
    priority: ReportJobPriority | None = None
    name: str | None = name_field()
