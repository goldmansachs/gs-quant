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
from gs_quant.json_convertors import DateTime


@gs_dataclass
class ScreenerColumn(Base):
    column_name: str | None = None
    entity_parameter: str | None = None
    expression: str | None = None
    name: str | None = name_field()


@gs_dataclass
class ScreenerRow(Base):
    entity_id: str | None = None
    entity_type: str | None = None
    universe: bool | None = None
    expand: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class ScreenerData(Base):
    rows: tuple[DataRow, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class ScreenerParameters(Base):
    rows: tuple[ScreenerRow | None, ...] | None = None
    columns: tuple[ScreenerColumn | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class Screener(Base):
    name: str | None = None
    parameters: ScreenerParameters | None = None
    id_: str | None = renamed('id')
    created_time: DateTime | None = None
    last_updated_time: DateTime | None = None
    created_by_id: str | None = None
    last_updated_by_id: str | None = None
    owner_id: str | None = None
    description: str | None = None
    cron_schedule: str | None = None
