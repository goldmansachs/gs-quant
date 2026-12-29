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
from gs_quant.base import Base, gs_dataclass, name_field, renamed, static
from gs_quant.json_convertors import Date


@gs_dataclass
class ByAssetPnlResult(Base):
    asset_id: str | None = None
    name: str | None = None
    bbid: str | None = None
    sector: str | None = None
    industry: str | None = None
    country: str | None = None
    direction: str | None = None
    exposure: float | None = None
    estimated_pnl: float | None = None
    estimated_performance: float | None = None


@gs_dataclass
class ErroredScenario(Base):
    id_: str | None = renamed('id')
    error_message: str | None = None
    name: str | None = name_field()


@gs_dataclass
class SummaryResult(Base):
    estimated_pnl: float | None = None
    estimated_performance: float | None = None
    stressed_market_value: float | None = None
    name: str | None = name_field()


@gs_dataclass
class PnlResult(Base):
    name: str | None = None
    estimated_pnl: float | None = None
    factor_exposure: float | None = None
    exposure: float | None = None
    factor_shock: float | None = None
    by_asset: ByAssetPnlResult | None = None


@gs_dataclass
class ScenarioResponse(Base):
    summary: SummaryResult | None = None
    factor_pnl: PnlResult | None = None
    by_sector_aggregations: PnlResult | None = None
    by_region_aggregations: PnlResult | None = None
    by_direction_aggregations: PnlResult | None = None
    by_asset: ByAssetPnlResult | None = None
    name: str | None = name_field()


@gs_dataclass
class ScenarioCalculationResponse(Base):
    scenarios: tuple[str | None, ...] | None = None
    errored_scenarios: tuple[ErroredScenario | None, ...] | None = None
    results: tuple[ScenarioResponse | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class ScenarioCalculationAPIRequest(Base):
    scenario_ids: tuple[str, ...] | None = None
    measures: tuple | None = None
    date: Date | None = None
    risk_model: str | None = None
    entity_id: str | None = None
    position_set: PositionSetRequest | None = None
    report_id: str | None = None
    type_: str | None = static('Factor Scenario', alias='type')
    name: str | None = name_field()
