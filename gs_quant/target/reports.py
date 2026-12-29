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


class ReportGenerateTemplateId(EnumBase, Enum):    
    
    """The Report Template ID to generate the report from."""

    analytics_factor_attribution_pdf = 'analytics-factor-attribution-pdf'
    analytics_factor_risk_pdf = 'analytics-factor-risk-pdf'    


@gs_dataclass
class AumTimeseriesDataPoint(Base):
    date: Date | None = None
    aum: float | None = None
    name: str | None = name_field()


@gs_dataclass
class AumTimeseries(Base):
    data: tuple[AumTimeseriesDataPoint | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class ParametersOverrides(Base):
    csa_term: str | None = None
    pricing_location: PricingLocation | None = None
    name: str | None = name_field()


@gs_dataclass
class ReportGenerateRequest(Base):
    end_date: Date | None = None
    report_id: str | None = None
    start_date: Date | None = None
    template_id: ReportGenerateTemplateId | None = None
    name: str | None = name_field()


@gs_dataclass
class ReportRescheduleRequest(Base):
    report_ids: tuple[str, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class ReportWithParametersOverrides(Base):
    report_id: str | None = None
    parameters: ParametersOverrides | None = None
    name: str | None = name_field()


@gs_dataclass
class ReportToggleEntityRequest(Base):
    type_: str | None = renamed('type')
    id_: str | None = renamed('id')
    user: User | None = None
    is_delete: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class ReportBatchScheduleRequest(Base):
    reports: tuple[str, ...] | None = None
    reports_with_parameters_overrides: tuple[ReportWithParametersOverrides, ...] | None = None
    time: DateTime | None = None
    end_date: Date | None = None
    use_close_date: Date | None = None
    start_date: Date | None = None
    parameters: ReportParameters | None = None
    priority: ReportJobPriority | None = None
    name: str | None = name_field()


@gs_dataclass
class ReportJob(Base):
    start_date: Date | None = None
    end_date: Date | None = None
    time: DateTime | None = None
    use_close_date: Date | None = None
    elapsed_time: float | None = None
    percentage_complete: float | None = None
    execution_time: DateTime | None = None
    id_: str | None = renamed('id')
    measures: tuple[ReportMeasures, ...] | None = None
    parameters: ReportParameters | None = None
    parent_id: str | None = None
    position_source_id: str | None = None
    position_source_type: PositionSourceType | None = None
    report_id: str | None = None
    report_type: ReportType | None = None
    status: ReportStatus | None = None
    owner_id: str | None = None
    created_by_id: str | None = None
    created_time: DateTime | None = None
    last_updated_time: DateTime | None = None
    report_ids: tuple[str, ...] | None = None
    priority: ReportJobPriority | None = None
    name: str | None = name_field()
