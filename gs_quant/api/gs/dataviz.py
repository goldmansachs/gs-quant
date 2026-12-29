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

VISUALIZATIONS = '/data/visualizations'
COMPONENTS = '/data/components'


class GsDataVizApi:
    @classmethod
    def get_visualization(cls, visualization_id: str) -> dict:
        return GsSession.current.sync.get(f'{VISUALIZATIONS}/{visualization_id}')

    @classmethod
    def get_visualization_picture(cls, visualization_id: str) -> dict:
        return GsSession.current.sync.get(f'{VISUALIZATIONS}/{visualization_id}/picture')

    @classmethod
    def render_visualization(cls, visualization_id: str, render: dict) -> dict:
        return GsSession.current.sync.post(f'{VISUALIZATIONS}/{visualization_id}/render', render)

    @classmethod
    def get_component(cls, component_id: str) -> dict:
        return GsSession.current.sync.get(f'{COMPONENTS}/{component_id}')

    @classmethod
    def render_component(cls, component_id: str, render: dict = None) -> dict:
        return GsSession.current.sync.post(f'{COMPONENTS}/{component_id}/render', render or {})
