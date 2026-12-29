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
from gs_quant.base import (
    Base,
    CustomComments,
    EnumBase,
    MarketDataScenario,
    Polymorphic,
    QuoteReport,
    gs_dataclass,
    name_field,
    renamed,
    static,
)
from gs_quant.json_convertors import Date, DateTime


class Encoding(EnumBase, Enum):    
    
    HTML = 'HTML'
    URL = 'URL'
    Unicode = 'Unicode'
    Base64 = 'Base64'
    Hex = 'Hex'
    ASCII = 'ASCII'    


class HedgeModel(EnumBase, Enum):    
    
    Smile = 'Smile'
    BlackScholes = 'BlackScholes'    


class ImgType(EnumBase, Enum):    
    
    APNG = 'APNG'
    AVIF = 'AVIF'
    GIF = 'GIF'
    JPEG = 'JPEG'
    PNG = 'PNG'
    SVG = 'SVG'
    WEBP = 'WEBP'    


class MarketRefOverrideType(EnumBase, Enum):    
    
    """Market Ref Override Type Spot or Fwd"""

    Spot = 'Spot'
    Fwd = 'Fwd'    


class OverlayType(EnumBase, Enum):    
    
    """Type"""

    Payout = 'Payout'
    Price = 'Price'
    MtM = 'MtM'
    Delta = 'Delta'
    Vega = 'Vega'
    Theta = 'Theta'
    RelativeCheapness = 'RelativeCheapness'
    ProbabilityDistribution = 'ProbabilityDistribution'
    RealisedProbability = 'RealisedProbability'
    MacroEvents = 'MacroEvents'
    MicroEvents = 'MicroEvents'
    EarlyExercise = 'EarlyExercise'
    Gamma = 'Gamma'
    Volatility = 'Volatility'
    VolatilityDistribution = 'VolatilityDistribution'
    CentralBankProjectedRates = 'CentralBankProjectedRates'
    _None = 'None'    


class PriceFormat(EnumBase, Enum):    
    
    """display unit for price"""

    Absolute = 'Absolute'
    Relative = 'Relative'
    Cents = 'Cents'
    Bps = 'Bps'
    Percentage = 'Percentage'    


class RelativeExpiryType(EnumBase, Enum):    
    
    Relative = 'Relative'
    Fixed = 'Fixed'    


class RelativeStrikeType(EnumBase, Enum):    
    
    Relative_Delta = 'Relative Delta'
    Relative_Spot = 'Relative Spot'
    Relative_Fwd = 'Relative Fwd'
    Fixed = 'Fixed'    


@gs_dataclass
class HedgeTypes(Base):
    _discriminator = {'type_': 'type'}


@gs_dataclass
class CustomDeltaHedge(HedgeTypes):
    amount: float | None = None
    type_: str | None = static('CustomDeltaHedge', alias='type')
    name: str | None = name_field()


GenericResponse = dict


@gs_dataclass
class HyperLinkImageComments(CustomComments):
    url: str | None = None
    comment_type: str | None = static('hyperLinkImageComments')
    name: str | None = name_field()


@gs_dataclass
class SalesPremiumAdjustment(Base):
    value: float | None = None
    unit: str | None = None
    name: str | None = name_field()


@gs_dataclass
class SolvingTarget(Base):
    constraint: float | None = None
    name: str | None = name_field()


@gs_dataclass
class WorkflowEntitlement(Base):
    type_: str | None = renamed('type')
    value: str | None = None
    name: str | None = name_field()


@gs_dataclass
class BinaryImageComments(CustomComments):
    data: str | None = None
    img_type: ImgType | None = None
    encoding: Encoding | None = None
    comment_type: str | None = static('binaryImageComments')
    name: str | None = name_field()


@gs_dataclass
class ChartingParameters(Base):
    spot_style: str | None = None
    overlay: OverlayType | None = None
    underlay: OverlayType | None = None
    description: str | None = None
    name: str | None = name_field()


@gs_dataclass
class DeltaHedge(HedgeTypes):
    model: HedgeModel | None = None
    type_: str | None = static('DeltaHedge', alias='type')
    name: str | None = name_field()


@gs_dataclass
class MarketRefOverride(Base):
    asset: str | None = None
    value: float | None = None
    mkt_ref_override_type: MarketRefOverrideType | None = None
    ref_date: Date | None = None
    name: str | None = name_field()


@gs_dataclass
class OverlayParameters(Base):
    overlay_type: OverlayType | None = None
    name: str | None = name_field()


@gs_dataclass
class SolvingInfo(Base):
    target: SolvingTarget | None = None
    name: str | None = name_field()


@gs_dataclass
class StrategyDescription(Base):
    strategy_type: str | None = None
    long_short: LongShort | None = LongShort.Long
    assets: tuple[str | None, ...] | None = None
    asset_classes: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class WorkflowEntitlements(Base):
    version: int | None = None
    readers: tuple[WorkflowEntitlement | None, ...] | None = None
    writers: tuple[WorkflowEntitlement | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class MarketDataParameters(Base):
    max_history: Date | None = None
    timestamp: DateTime | None = None
    spot_ref: float | None = None
    mkt_ref_override: tuple[MarketRefOverride | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class VisualStructuringReport(QuoteReport):
    position_set_id: str | None = None
    quick_entry_text: str | None = None
    as_of_date: Date | None = None
    market_data_parameters: MarketDataParameters | None = None
    overlay_parameters: OverlayParameters | None = None
    solving_info: SolvingInfo | None = None
    charting_parameters: ChartingParameters | None = None
    comments: tuple[Polymorphic[CustomComments] | None, ...] | None = None
    strategy_description: StrategyDescription | None = None
    asset_class: str | None = None
    hedge_instruction: Polymorphic[HedgeTypes] | None = None
    sales_premium_adjustment: SalesPremiumAdjustment | None = None
    price_format: PriceFormat | None = None
    strike_and_barrier_type: RelativeStrikeType | None = None
    expiry_type: RelativeExpiryType | None = None
    report_type: str | None = static('VisualStructuringReport')
    name: str | None = name_field()


@gs_dataclass
class SaveQuoteRequest(Base):
    positions: tuple[PositionSet, ...] | None = None
    measures: tuple[RiskMeasure, ...] | None = None
    pricing_and_market_data_as_of: tuple[PricingDateAndMarketDataAsOf, ...] | None = None
    pricing_location: PricingLocation | None = None
    scenario: MarketDataScenario | None = None
    parameters: RiskRequestParameters | None = None
    reports: tuple[Polymorphic[QuoteReport], ...] | None = None
    shared_users: tuple[str, ...] | None = None
    comments: str | None = None
    description: str | None = None
    original_workflow_id: str | None = None
    is_sharing_parent: bool | None = None
    entitlements: WorkflowEntitlements | None = None
    name: str | None = name_field()


@gs_dataclass
class WorkflowPosition(Base):
    id_: str | None = renamed('id')
    position_sets: tuple[PositionSet | None, ...] | None = None
    reports: tuple[Polymorphic[QuoteReport] | None, ...] | None = None
    comments: str | None = None
    original_workflow_id: str | None = None
    description: str | None = None
    entitlements: WorkflowEntitlements | None = None
    creator: str | None = None
    originating_system: str | None = None
    is_read_only: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class WorkflowPositionsResponse(Base):
    results: tuple[WorkflowPosition | None, ...] | None = None
    name: str | None = name_field()
