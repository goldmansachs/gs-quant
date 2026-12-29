"""
Copyright 2026 Goldman Sachs.
Licensed under the Apache License, Version 2.0 (the 'License');
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

  http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing,
software distributed under the License is distributed on an
'AS IS' BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
KIND, either express or implied.  See the License for the
specific language governing permissions and limitations
under the License.
"""

import pytest

from gs_quant.api.gs.marketview.constituents import GsMarketviewConstituentsApi
from gs_quant.api.gs.marketview.dashboards import GsMarketviewDashboardsApi
from gs_quant.api.gs.marketview.preferences import GsMarketviewPreferencesApi
from gs_quant.api.gs.marketview.search import GsMarketviewSearchApi
from gs_quant.api.gs.marketview.types import (
    DashboardSection,
    DashboardSectionUpdate,
    MarketviewSearchType,
    WidgetConfigurationCreateRequest,
)
from gs_quant.api.gs.marketview.widgets import GsMarketviewWidgetsApi
from gs_quant.session import Environment, GsSession


@pytest.fixture
def session(mocker):
    mocker.patch.object(
        GsSession.__class__, 'default_value', return_value=GsSession.get(Environment.QA, 'client_id', 'secret')
    )
    for method in ('get', 'post', 'put'):
        mocker.patch.object(GsSession.current.sync, method, return_value={})
    return GsSession.current.sync


def test_get_dashboards_sends_filters_as_snake_case(session):
    GsMarketviewDashboardsApi.get_dashboards(
        query='fx carry', view_as='edit', dashboard_type=['Thematic'], author=['guid1'], size=10, page=2
    )
    session.get.assert_called_once_with(
        '/marketview/dashboards?size=10&page=2&order_by=>lastUpdatedTime'
        '&query=fx carry&view_as=edit&type=Thematic&author=guid1'
    )


def test_get_dashboards_by_ids_ignores_other_filters(session):
    GsMarketviewDashboardsApi.get_dashboards(
        ids=['MD1', 'MD2'], query='fx', view_as='edit', dashboard_type=['Thematic'], author=['guid1']
    )
    session.get.assert_called_once_with(
        '/marketview/dashboards?size=100&page=1&order_by=>lastUpdatedTime&ids=MD1&ids=MD2'
    )


def test_update_section_with_partial_update_leaves_children_alone(session):
    GsMarketviewDashboardsApi.update_section('MD1', 'S1', DashboardSectionUpdate(rank=2))
    session.put.assert_called_once_with('/marketview/dashboards/MD1/sections/S1', {'rank': 2})


def test_update_section_with_full_section_replaces_children(session):
    GsMarketviewDashboardsApi.update_section('MD1', 'S1', DashboardSection(title='Rates', children=['C1'], id='S1'))
    session.put.assert_called_once_with(
        '/marketview/dashboards/MD1/sections/S1', {'id': 'S1', 'title': 'Rates', 'children': ['C1']}
    )


def test_update_sections_accepts_partial_updates(session):
    GsMarketviewDashboardsApi.update_sections(
        'MD1', [DashboardSectionUpdate(id='S1', children=['C2', 'C1']), DashboardSectionUpdate(id='S2', rank=1)]
    )
    session.put.assert_called_once_with(
        '/marketview/dashboards/MD1/sections', [{'id': 'S1', 'children': ['C2', 'C1']}, {'id': 'S2', 'rank': 1}]
    )


def test_get_widgets_in_entity_context(session):
    GsMarketviewWidgetsApi.get_widgets(context='MA123', query='vol', include_filters=True, limit=5)
    session.get.assert_called_once_with(
        '/marketview/widgets?limit=5&offset=0&metadata=false&context=MA123&includeFilters=true&query=vol'
    )


def test_get_widget_in_entity_context(session):
    GsMarketviewWidgetsApi.get_widget('MW1', merge_params=True, context='MA123')
    session.get.assert_called_once_with('/marketview/widgets/MW1?mergeParams=true&context=MA123')


def test_get_widget_metadata(session):
    parameters = [{'parameterId': 'asset', 'value': 'SPX'}]
    GsMarketviewWidgetsApi.get_widget_metadata('MW1', parameters)
    session.post.assert_called_once_with('/marketview/widgets/MW1/metadata', {'parameters': parameters})


def test_get_configuration(session):
    GsMarketviewWidgetsApi.get_configuration('WC1')
    session.get.assert_called_once_with('/marketview/widgets/configurations/WC1')


def test_get_configurations(session):
    GsMarketviewWidgetsApi.get_configurations(['WC1', 'WC2'])
    session.get.assert_called_once_with('/marketview/widgets/configurations', payload={'id': ['WC1', 'WC2']})


def test_create_configuration(session):
    request = WidgetConfigurationCreateRequest(
        widget_id='MW1', parameters=[{'parameterId': 'asset', 'value': 'SPX'}], underlying_chart_id='CH1'
    )
    GsMarketviewWidgetsApi.create_configuration(request)
    session.post.assert_called_once_with(
        '/marketview/widgets/configurations',
        {'widgetId': 'MW1', 'parameters': [{'parameterId': 'asset', 'value': 'SPX'}], 'underlyingChartId': 'CH1'},
    )


def test_search_accepts_enum_and_string_types(session):
    GsMarketviewSearchApi.search('fx carry', types=[MarketviewSearchType.WIDGET, 'Dashboard'], limit=3)
    session.get.assert_called_once_with(
        '/marketview/search',
        payload={
            'query': 'fx carry',
            'limit': 3,
            'offset': 0,
            'combineSearchResults': 'true',
            'useNewSchema': 'false',
            'validateWidgets': 'true',
            'useSecondaryLLM': 'false',
            'useMlRanker': 'false',
            'types': ['Widget', 'Dashboard'],
        },
    )


def test_get_preferences(session):
    GsMarketviewPreferencesApi.get_preferences(expand=True)
    session.get.assert_called_once_with('/marketview/preferences?expand=true')


def test_get_constituents_of_groups(session):
    GsMarketviewConstituentsApi.get_constituents(group_ids=['CG1', 'CG2'], query='apple', limit=20)
    session.get.assert_called_once_with(
        '/marketview/constituents', payload={'offset': 0, 'groupIds': ['CG1', 'CG2'], 'query': 'apple', 'limit': 20}
    )
