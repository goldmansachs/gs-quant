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

import datetime as dt

import pytest

from gs_quant.api.gs.dataviz import GsDataVizApi
from gs_quant.api.gs.plots import GsPlotApi
from gs_quant.session import Environment, GsSession


@pytest.fixture
def session(mocker):
    mocker.patch.object(
        GsSession.__class__, 'default_value', return_value=GsSession.get(Environment.QA, 'client_id', 'secret')
    )
    for method in ('get', 'post'):
        mocker.patch.object(GsSession.current.sync, method, return_value={})
    return GsSession.current.sync


def test_plot_runner_sends_controls(session):
    controls = [{'id': 'asset', 'type': 'Asset', 'value': 'MA1'}, {'id': 'tenor', 'type': 'Enum', 'value': '3m'}]
    GsPlotApi.plot_runner(
        ['asset.spot()'], dt.date(2026, 1, 1), dt.date(2026, 6, 30), statistics=True, controls=controls
    )
    session.post.assert_called_once_with(
        '/plots/runner',
        {
            'expressions': ['asset.spot()'],
            'statistics': True,
            'realTime': False,
            'interval': '1D',
            'startDate': dt.date(2026, 1, 1),
            'endDate': dt.date(2026, 6, 30),
            'controls': controls,
        },
    )


def test_plot_runner_without_controls_sends_none(session):
    GsPlotApi.plot_runner(['SPX.spot()'], dt.date(2026, 1, 1), dt.date(2026, 6, 30))
    assert 'controls' not in session.post.call_args.args[1]


def test_get_chart_results(session):
    GsPlotApi.get_chart_results('CH1')
    session.get.assert_called_once_with('/plots/runner/CH1')


def test_get_functions(session):
    GsPlotApi.get_functions()
    session.get.assert_called_once_with('/plots/functions')


def test_get_availability_of_dataset(session):
    GsPlotApi.get_availability('FXSPOT_STANDARD', availability_type='dataset')
    session.get.assert_called_once_with('/plots/availability/FXSPOT_STANDARD', payload={'type': 'dataset'})


def test_get_quickstart_collections(session):
    GsPlotApi.get_collections(sub_type='quickstart', expand=True)
    session.get.assert_called_once_with(
        '/collections', payload={'expand': 'true', 'limit': 100, 'subType': 'quickstart'}
    )


def test_get_entities_by_id(session):
    GsPlotApi.get_entities(['MA1', 'MA2'])
    session.get.assert_called_once_with('/plots/entities', payload={'ids': ['MA1', 'MA2']})


def test_get_entities_of_types_posts_ids(session):
    GsPlotApi.get_entities(['MA1'], entity_types=['Asset', 'Control_Group'])
    session.post.assert_called_once_with('/plots/entities', {'ids': ['MA1'], 'types': ['Asset', 'Control_Group']})


def test_search_entities_queries_each_type(session):
    GsPlotApi.search_entities('EURUSD', entity_types=['asset', 'country'], limit=5, fields=['id', 'name'])
    query = {'q': 'EURUSD', 'limit': 5, 'fields': ['id', 'name']}
    session.post.assert_called_once_with('/plots/entities', {'asset': query, 'country': query})


def test_search_haver_repeats_terms_to_fill_every_slot(session):
    GsPlotApi.search_haver(['Unemployment', 'Rate'], dt.date(2020, 1, 1))
    session.get.assert_called_once_with(
        '/plots/haversearch',
        payload={
            'qs1': 'Unemployment',
            'qs2': 'Rate',
            'qs3': 'Unemployment',
            'qs4': 'Rate',
            'qs5': 'Unemployment',
            'startDate': '2020-01-01',
        },
    )


@pytest.mark.parametrize('terms', [[], ['a', 'b', 'c', 'd', 'e', 'f']])
def test_search_haver_rejects_term_counts_outside_the_slots(session, terms):
    with pytest.raises(ValueError):
        GsPlotApi.search_haver(terms, '2020-01-01')


def test_search_market_coordinates(session):
    GsPlotApi.search_market_coordinates('IR_USD_SWAP')
    session.get.assert_called_once_with('/plots/coordinates', payload={'q': 'IR_USD_SWAP'})


def test_visualization_endpoints(session):
    GsDataVizApi.get_visualization('DV1')
    GsDataVizApi.get_visualization_picture('DV1')
    GsDataVizApi.render_visualization('DV1', {'component': {}})
    assert [c.args for c in session.get.call_args_list] == [
        ('/data/visualizations/DV1',),
        ('/data/visualizations/DV1/picture',),
    ]
    session.post.assert_called_once_with('/data/visualizations/DV1/render', {'component': {}})


def test_component_endpoints(session):
    GsDataVizApi.get_component('DC1')
    GsDataVizApi.render_component('DC1')
    session.get.assert_called_once_with('/data/components/DC1')
    session.post.assert_called_once_with('/data/components/DC1/render', {})
