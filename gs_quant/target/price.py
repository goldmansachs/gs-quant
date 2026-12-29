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
from gs_quant.json_convertors import Date


class BasketPricingEngine(EnumBase, Enum):    
    
    """Pricing engine or baskets"""

    Solactive = 'Solactive'
    Midas = 'Midas'    


class PriceMeasure(EnumBase, Enum):    
    
    """Optional measures to include in the pricing response. Spot, FX, and Notional are
       always returned. If empty or not supplied, all measures are returned
       (backward compatible)."""

    Spot = 'Spot'
    FX = 'FX'
    Notional = 'Notional'
    Borrow_Cost = 'Borrow Cost'
    Market_Cap = 'Market Cap'
    ADV = 'ADV'
    MDV = 'MDV'    


@gs_dataclass
class PositionPriceResponse(Base):
    asset_id: str | None = None
    quantity: float | None = None
    reference_weight: float | None = None
    weight: float | None = None
    fx_spot: float | None = None
    spot: float | None = None
    multiplier: float | None = None
    notional: float | None = None
    market_cap: float | None = None
    borrow_cost: float | None = None
    hard_to_borrow: bool | None = None
    composite5_day_adv: float | None = None
    composite10_day_adv: float | None = None
    composite22_day_adv: float | None = None
    adv5_day_pct: float | None = None
    adv10_day_pct: float | None = None
    adv22_day_pct: float | None = None
    median_daily_volume22_day: float | None = None
    tags: tuple[PositionTag | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class PriceParameters(Base):
    currency: Currency | None = None
    asset_data_set_id: str | None = None
    divisor: float | None = None
    fractional_shares: bool | None = False
    price_regardless_of_assets_missing_prices: bool | None = False
    frequency: MarketDataFrequency | None = None
    fx_data_set_id: str | None = None
    initial_price: float | None = None
    target_notional: float | None = None
    pricing_date: Date | None = None
    fallback_date: str | None = None
    vendor: MarketDataVendor | None = None
    use_unadjusted_close_price: bool | None = False
    use_exchange_currency: bool | None = False
    weighting_strategy: PositionSetWeightingStrategy | None = None
    notional_type: str | None = None
    measures: tuple[PriceMeasure, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class PositionSetPriceInput(Base):
    positions: tuple[PositionPriceInput, ...] | None = None
    parameters: PriceParameters | None = None
    name: str | None = name_field()


@gs_dataclass
class PositionSetPriceResponse(Base):
    positions: tuple[PositionPriceResponse | None, ...] | None = None
    divisor: float | None = None
    initial_price: float | None = None
    target_notional: float | None = None
    actual_notional: float | None = None
    long_notional: float | None = None
    short_notional: float | None = None
    gross_notional: float | None = None
    net_notional: float | None = None
    type_: str | None = renamed('type')
    error_message: str | None = None
    asset_ids_missing_prices: tuple[str | None, ...] | None = None
    asset_ids_missing_fx_fixings: tuple[str | None, ...] | None = None
    asset_ids_missing_market_caps: tuple[str | None, ...] | None = None
    unsupported_currencies: tuple[Currency | None, ...] | None = None
    asset_ids_missing_multiplier: tuple[str | None, ...] | None = None
    pricing_engine: BasketPricingEngine | None = None
    pricing_date: Date | None = None
    name: str | None = name_field()
