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
class GroupWithMembersCount(Base):
    members_count: int | None = None
    name: str | None = name_field()


@gs_dataclass
class UpdateGroupMembershipRequest(Base):
    user_ids: tuple[str, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class UserCoverage(Base):
    name: str | None = None
    email: str | None = None
    app: str | None = None
    phone: str | None = None
    guid: str | None = None


@gs_dataclass
class UserTag(Base):
    name: str | None = None
    added_on: DateTime | None = None
    added_by_id: str | None = None
    removed: bool | None = None
    removed_on: DateTime | None = None
    removed_by_id: str | None = None
    removal_reason: str | None = None
    category: str | None = None


@gs_dataclass
class GroupResponse(Base):
    results: tuple[GroupWithMembersCount | None, ...] | None = None
    total_results: int | None = None
    scroll_id: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class CreateGroupRequest(Base):
    id_: str | None = renamed('id')
    name: str | None = None
    description: str | None = None
    entitlements: Entitlements | None = None
    oe_id: str | None = None
    owner_id: str | None = None
    tags: tuple[str, ...] | None = None


@gs_dataclass
class UpdateGroupRequest(Base):
    name: str | None = None
    description: str | None = None
    entitlements: Entitlements | None = None
    oe_id: str | None = None
    owner_id: str | None = None
    tags: tuple[str, ...] | None = None


@gs_dataclass
class Group(Base):
    id_: str | None = renamed('id')
    name: str | None = None
    description: str | None = None
    created_by_id: str | None = None
    last_updated_by_id: str | None = None
    entitlements: Entitlements | None = None
    owner_id: str | None = None
    oe_id: str | None = None
    tags: tuple[str | None, ...] | None = None
