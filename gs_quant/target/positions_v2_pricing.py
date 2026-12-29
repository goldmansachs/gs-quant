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
from gs_quant.base import Base, gs_dataclass, name_field


@gs_dataclass
class PositionsPricingParameters(Base):
    currency: str | None = None
    weighting_strategy: str | None = None
    carryover_positions_for_missing_dates: bool | None = False
    should_reweight: bool | None = False
    allow_fractional_shares: bool | None = True
    use_spot_price: bool | None = False
    name: str | None = name_field()


@gs_dataclass
class PositionsPricingRequest(Base):
    parameters: PositionsPricingParameters | None = None
    position_sets: tuple[PositionSetRequest, ...] | None = None
    name: str | None = name_field()
