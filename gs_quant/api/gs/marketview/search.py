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

from typing import Iterable, Optional, Union

from gs_quant.api.gs.marketview.types import MarketviewSearchType
from gs_quant.session import GsSession

API = '/marketview/search'


class GsMarketviewSearchApi:
    @classmethod
    def search(
        cls,
        query: str,
        types: Optional[Iterable[Union[MarketviewSearchType, str]]] = None,
        limit: int = 10,
        offset: int = 0,
        combine_search_results: bool = True,
        use_new_schema: bool = False,
        validate_widgets: bool = True,
        use_secondary_llm: bool = False,
        use_ml_ranker: bool = False,
    ) -> dict:
        params: dict = {
            'query': query,
            'limit': limit,
            'offset': offset,
            'combineSearchResults': str(combine_search_results).lower(),
            'useNewSchema': str(use_new_schema).lower(),
            'validateWidgets': str(validate_widgets).lower(),
            'useSecondaryLLM': str(use_secondary_llm).lower(),
            'useMlRanker': str(use_ml_ranker).lower(),
        }
        if types:
            params['types'] = [t.value if isinstance(t, MarketviewSearchType) else t for t in types]
        return GsSession.current.sync.get(API, payload=params)
