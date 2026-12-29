"""
Copyright 2026 Goldman Sachs.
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

from typing import Optional

from gs_quant.session import GsSession

API = '/marketview/constituents'


class GsMarketviewConstituentsApi:
    @classmethod
    def get_constituents(
        cls,
        group_ids: Optional[list[str]] = None,
        constituent_ids: Optional[list[str]] = None,
        query: Optional[str] = None,
        limit: Optional[int] = None,
        offset: int = 0,
    ) -> dict:
        params: dict = {'offset': offset}
        if group_ids:
            params['groupIds'] = group_ids
        if constituent_ids:
            params['constituentIds'] = constituent_ids
        if query:
            params['query'] = query
        if limit is not None:
            params['limit'] = limit
        return GsSession.current.sync.get(API, payload=params)

    @classmethod
    def get_constituent(cls, constituent_id: str) -> dict:
        return GsSession.current.sync.get(f'{API}/{constituent_id}')
