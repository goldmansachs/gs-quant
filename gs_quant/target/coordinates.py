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


class MDAPIQueryField(EnumBase, Enum):    
    
    ask = 'ask'
    bid = 'bid'
    mid = 'mid'
    expectedDataQuality = 'expectedDataQuality'
    actualDataQuality = 'actualDataQuality'    


@gs_dataclass
class MDAPIDataQuery(Base):
    market_data_coordinates: tuple[MarketDataCoordinate, ...] | None = None
    format_: Format | None = renamed('format')
    pricing_location: PricingLocation | None = None
    selector_function: str | None = None
    samples: int | None = None
    interval: str | None = None
    vendor: MarketDataVendor | None = None
    start_time: DateTime | None = None
    end_time: DateTime | None = None
    start_date: Date | None = None
    end_date: Date | None = None
    real_time: bool | None = True
    fields: tuple[MDAPIQueryField, ...] | None = None
    time_filter: TimeFilter | None = None
    name: str | None = name_field()


@gs_dataclass
class MDAPIDataQueryResponse(Base):
    data: tuple[FieldValueMap | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class MDAPIDataBatchResponse(Base):
    request_id: str | None = None
    responses: tuple[MDAPIDataQueryResponse | None, ...] | None = None
    name: str | None = name_field()
