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
from gs_quant.base import Base, DictLike, EnumBase, gs_dataclass, name_field, renamed
from gs_quant.json_convertors import DateTime, FloatOrStr


class ParameterPeriod(EnumBase, Enum):    
    
    """Enum listing supported parameter periods"""

    _1d = '1d'
    _1w = '1w'
    _1m = '1m'
    _3m = '3m'
    _6m = '6m'
    _1y = '1y'
    _2y = '2y'
    _5y = '5y'
    _10y = '10y'
    _30y = '30y'
    mtd = 'mtd'
    ytd = 'ytd'    


class RateIds(EnumBase, Enum):    
    
    """Enum listing supported rate ids"""

    USD = 'USD'
    EUR = 'EUR'
    JPY = 'JPY'
    GBP = 'GBP'
    CAD = 'CAD'
    AUD = 'AUD'    


@gs_dataclass
class Historical(Base):
    value: FloatOrStr | None = None
    name: str | None = name_field()


@gs_dataclass
class MonitorResponseData(Base):
    id_: str | None = renamed('id')
    result: DictLike | None = None
    name: str | None = name_field()


@gs_dataclass
class RateRow(Base):
    period: ParameterPeriod | None = None
    last: float | None = None
    change: float | None = None
    std: float | None = None
    slope: float | None = None
    historical: Historical | None = None
    percentage_change: float | None = None
    name: str | None = name_field()


@gs_dataclass
class RatesResponseData(Base):
    name: RateIds | None = None
    id_: str | None = renamed('id')
    rows: tuple[RateRow | None, ...] | None = None
    libor_id: str | None = renamed('libor_id')


@gs_dataclass
class Monitor(Base):
    name: str | None = None
    type_: EntitiesSupported | None = renamed('type')
    id_: str | None = renamed('id')
    parameters: MonitorParameters | None = None
    created_time: DateTime | None = None
    last_updated_time: DateTime | None = None
    created_by_id: str | None = None
    last_updated_by_id: str | None = None
    owner_id: str | None = None
    entitlements: Entitlements | None = None
    folder_name: str | None = None
    polling_time: float | None = None
    tags: tuple[str | None, ...] | None = None
    show_staleness_indicator: bool | None = None
    staleness_threshold: float | None = None
