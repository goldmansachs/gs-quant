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

from gs_quant.session import GsSession

API = '/marketview/preferences'


class GsMarketviewPreferencesApi:
    @classmethod
    def get_preferences(cls, expand: bool = False) -> dict:
        return GsSession.current.sync.get(f'{API}?expand={str(expand).lower()}')

    @classmethod
    def get_preferences_by_type(cls, preference_type: str) -> list[str]:
        return GsSession.current.sync.get(f'{API}/{preference_type}')
