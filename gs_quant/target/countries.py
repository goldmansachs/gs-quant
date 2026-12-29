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
class CountryXref(Base):
    alpha2: str | None = None
    alpha3: str | None = None
    country_code: str | None = None
    bbid: str | None = None
    name: str | None = name_field()


@gs_dataclass
class Country(Base):
    name: str | None = None
    id_: str | None = renamed('id')
    xref: CountryXref | None = None
    region: str | None = None
    sub_region: str | None = None
    region_code: str | None = None
    sub_region_code: str | None = None
    active: bool | None = None
    created_time: DateTime | None = None
    last_updated_time: DateTime | None = None
    created_by_id: str | None = None
    last_updated_by_id: str | None = None
    owner_id: str | None = None
    entitlements: Entitlements | None = None
    tags: tuple[str | None, ...] | None = None


@gs_dataclass
class Subdivision(Base):
    name: str | None = None
    id_: str | None = renamed('id')
    country_id: str | None = None
    created_time: DateTime | None = None
    last_updated_time: DateTime | None = None
    created_by_id: str | None = None
    last_updated_by_id: str | None = None
    owner_id: str | None = None
    entitlements: Entitlements | None = None
