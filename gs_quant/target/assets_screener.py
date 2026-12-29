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

from gs_quant.common import *
from gs_quant.base import Base, gs_dataclass, name_field, renamed


@gs_dataclass
class AssetScreenerCreditResponseItem(Base):
    asset_id: str | None = None
    name: str | None = None
    entitlements: Entitlements | None = None
    entitlement_exclusions: EntitlementExclusions | None = None
    cusip: str | None = None
    isin: str | None = None
    bbid: str | None = None
    currency: Currency | None = None
    region: Region | None = None
    industry: str | None = None
    seniority: str | None = None
    ticker: str | None = None
    rating_standard_and_poors: str | None = None
    gs_liquidity_score: float | None = None
    amount_outstanding: float | None = None
    maturity: float | None = None
    bval_mid_price: float | None = None
    yield_to_convention: float | None = None
    modified_duration: float | None = None
    spread_to_benchmark: float | None = None
    g_spread: float | None = None
    z_spread: float | None = None
    charge_in_dollars: str | None = None
    charge_in_bps: str | None = None
    gs_indicative_benchmark_isin: str | None = None
    gs_indicative_buy_price: float | None = None
    gs_indicative_buy_quantity: float | None = None
    gs_indicative_buy_spread: float | None = None
    gs_indicative_buy_yield: float | None = None
    gs_indicative_pricing_convention: str | None = None
    gs_indicative_sell_price: float | None = None
    gs_indicative_sell_quantity: float | None = None
    gs_indicative_sell_spread: float | None = None
    gs_indicative_sell_yield: float | None = None
    science_based_target: str | None = None
    net_zero_emissions_target: str | None = None
    emissions_intensity_enterprise_value: float | None = None
    emissions_intensity_revenue: float | None = None
    g_percentile: float | None = None
    g_regional_percentile: float | None = None
    es_percentile: float | None = None
    es_disclosure_percentage: float | None = None
    es_momentum_percentile: float | None = None
    direction: str | None = None
    face_value: float | None = None
    indicative_short_financing_label: str | None = None
    indicative_long_financing_label: str | None = None
    country_of_risk: str | None = None
    payment_rank: str | None = None
    industry_sector: str | None = None
    industry_group: str | None = None
    industry_sub_group: str | None = None


@gs_dataclass
class AssetScreenerCreditResponse(Base):
    total_results: int | None = None
    results: tuple[AssetScreenerCreditResponseItem | None, ...] | None = None
    scroll_id: str | None = None
    name: str | None = name_field()


@gs_dataclass
class AssetScreenerRequest(Base):
    asset_class: AssetClass | None = None
    type_: AssetType | None = renamed('type')
    scroll: str | None = None
    scroll_id: str | None = None
    limit: int | None = None
    offset: int | None = None
    filters: AssetScreenerCreditRequestFilters | None = None
    name: str | None = name_field()
