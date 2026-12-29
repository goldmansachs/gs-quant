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
from gs_quant.json_convertors import DateTime


class ComponentType(EnumBase, Enum):    
    
    """Enum listing supported component types."""

    article = 'article'
    assetPlot = 'assetPlot'
    chart = 'chart'
    barChart = 'barChart'
    commentary = 'commentary'
    commentaryPromo = 'commentaryPromo'
    container = 'container'
    datagrid = 'datagrid'
    dataviz = 'dataviz'
    empty = 'empty'
    legend = 'legend'
    market = 'market'
    monitor = 'monitor'
    plot = 'plot'
    promo = 'promo'
    rates = 'rates'
    relatedLinks = 'relatedLinks'
    research = 'research'
    screener = 'screener'
    selector = 'selector'
    separator = 'separator'
    stackedBarChart = 'stackedBarChart'
    treemap = 'treemap'
    video = 'video'
    webinar = 'webinar'
    marketviewWidget = 'marketviewWidget'
    marketviewDashboard = 'marketviewDashboard'
    signalDevops = 'signalDevops'    


class WorkspaceType(EnumBase, Enum):    
    
    """Enum listing support workspace types."""

    cashboard = 'cashboard'
    multiplot = 'multiplot'
    study = 'study'
    genui = 'genui'    


@gs_dataclass
class ComponentSelection(Base):
    selector_id: str | None = None
    tag: str | None = None
    name: str | None = name_field()


@gs_dataclass
class ContainerComponentParameters(Base):
    component_id: str | None = None
    name: str | None = name_field()


@gs_dataclass
class LegendItem(Base):
    color: str | None = None
    icon: str | None = None
    name: str | None = None
    tooltip: str | None = None


@gs_dataclass
class MarketComponentParameters(Base):
    height: float | None = None
    name: str | None = name_field()


@gs_dataclass
class MarketviewDashboardParameters(Base):
    id_: str | None = renamed('id')
    size: str | None = None
    name: str | None = name_field()


@gs_dataclass
class MarketviewWidgetParameters(Base):
    id_: str | None = renamed('id')
    configuration_id: str | None = None
    height: str | None = None
    width: str | None = None
    name: str | None = name_field()


NotificationTokenBody = dict


@gs_dataclass
class PromoComponentParameters(Base):
    height: float | None = None
    transparent: bool | None = None
    body: str | None = None
    size: str | None = None
    hide_border: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class SeparatorComponentParameters(Base):
    height: float | None = None
    name: str | None = None
    size: str | None = None
    show_more_url: str | None = None


@gs_dataclass
class SignalDevopsComponentParameters(Base):
    height: float | None = None
    pivot_endpoint: str | None = None
    replay_endpoint_template: str | None = None
    history_endpoint_template: str | None = None
    refresh_interval_seconds: float | None = None
    default_columns: tuple[str | None, ...] | None = None
    rag_field: str | None = None
    enable_replay: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class VideoComponentParameters(Base):
    replay_url: str | None = None
    date: str | None = None
    description: str | None = None
    height: float | None = None
    title: str | None = None
    transparent: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class WebinarProvider(Base):
    url: str | None = None
    name: str | None = name_field()


@gs_dataclass
class WebinarSpeaker(Base):
    name: str | None = None
    title: str | None = None
    author_url: str | None = None


@gs_dataclass
class WorkspaceDate(Base):
    days: float | None = None
    text: str | None = None
    name: str | None = name_field()


@gs_dataclass
class WorkspaceTab(Base):
    id_: str | None = renamed('id')
    name: str | None = None


@gs_dataclass
class ArticleComponentParameters(Base):
    height: float | None = None
    tooltip: str | None = None
    commentary_channels: tuple[str | None, ...] | None = None
    commentary_to_desktop_link: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class AssetPlotComponentParameters(Base):
    height: float | None = None
    tooltip: str | None = None
    name: str | None = name_field()


@gs_dataclass
class BarChartComponentParameters(Base):
    height: float | None = None
    tooltip: str | None = None
    hide_legend: bool | None = None
    chart_name: str | None = None
    name: str | None = name_field()


@gs_dataclass
class ChartComponentParameters(Base):
    height: float | None = None
    ids: tuple[str | None, ...] | None = None
    tooltip: str | None = None
    hide_legend: bool | None = None
    chart_name: str | None = None
    name: str | None = name_field()


@gs_dataclass
class CommentaryComponentParameters(Base):
    height: float | None = None
    tooltip: str | None = None
    commentary_channels: tuple[str | None, ...] | None = None
    commentary_to_desktop_link: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class CommentaryPromoComponentParameters(Base):
    height: float | None = None
    tooltip: str | None = None
    commentary_channels: tuple[str | None, ...] | None = None
    transparent: bool | None = None
    body: str | None = None
    name: str | None = name_field()


@gs_dataclass
class DataGridComponentParameters(Base):
    height: float | None = None
    tooltip: str | None = None
    name: str | None = name_field()


GenuiComponentParameters = dict


@gs_dataclass
class LegendComponentParameters(Base):
    height: float | None = None
    items: tuple[LegendItem | None, ...] | None = None
    position: str | None = None
    transparent: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class NotificationTokens(Base):
    tokens: NotificationTokenBody | None = None
    name: str | None = name_field()


@gs_dataclass
class PlotComponentParameters(Base):
    height: float | None = None
    tooltip: str | None = None
    hide_legend: bool | None = None
    plot_frequency_mode: str | None = None
    name: str | None = name_field()


@gs_dataclass
class ResearchComponentParameters(Base):
    height: float | None = None
    tooltip: str | None = None
    commentary_channels: tuple[str | None, ...] | None = None
    commentary_to_desktop_link: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class ScreenerComponentParameters(Base):
    height: float | None = None
    tooltip: str | None = None
    name: str | None = name_field()


@gs_dataclass
class SelectorComponentOption(Base):
    id_: str | None = renamed('id')
    name: str | None = None
    tags: tuple[str | None, ...] | None = None


@gs_dataclass
class TreemapComponentParameters(Base):
    height: float | None = None
    tooltip: str | None = None
    name: str | None = name_field()


@gs_dataclass
class WebinarComponentParameters(Base):
    date: str | None = None
    date_text: str | None = None
    description: str | None = None
    provider: WebinarProvider | None = None
    replay_url: str | None = None
    title: str | None = None
    height: float | None = None
    hosts: tuple[WebinarSpeaker | None, ...] | None = None
    password: str | None = None
    series: str | None = None
    speakers: tuple[WebinarSpeaker | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class RelatedLink(Base):
    type_: str | None = renamed('type')
    name: str | None = None
    link: str | None = None
    description: str | None = None
    notification_properties: NotificationTokens | None = None


@gs_dataclass
class SelectorComponentParameters(Base):
    height: float | None = None
    container_ids: tuple[str | None, ...] | None = None
    default_option_index: float | None = None
    options: tuple[SelectorComponentOption | None, ...] | None = None
    title: str | None = None
    tooltip: str | None = None
    width: float | None = None
    parent_selector_id: str | None = None
    name: str | None = name_field()


@gs_dataclass
class RelatedLinksComponentParameters(Base):
    height: float | None = None
    links: tuple[RelatedLink | None, ...] | None = None
    title: str | None = None
    name: str | None = name_field()


@gs_dataclass
class WorkspaceCallToAction(Base):
    actions: tuple[RelatedLink | None, ...] | None = None
    text: str | None = None
    name: str | None = name_field()


@gs_dataclass
class InlineMonitorDefinition(Base):
    type_: EntitiesSupported | None = renamed('type')
    parameters: MonitorParameters | None = None
    polling_time: float | None = None
    name: str | None = name_field()


@gs_dataclass
class MonitorComponentParameters(Base):
    height: float | None = None
    tooltip: str | None = None
    monitor_definition: InlineMonitorDefinition | None = None
    name: str | None = name_field()


@gs_dataclass
class WorkspaceComponent(Base):
    id_: str | None = renamed('id')
    type_: ComponentType | str | None = renamed('type')
    hide: bool | None = None
    tags: tuple[str | None, ...] | None = None
    selections: tuple[ComponentSelection | None, ...] | None = None
    container_ids: tuple[str | None, ...] | None = None
    parameters: ArticleComponentParameters | AssetPlotComponentParameters | BarChartComponentParameters | ChartComponentParameters | CommentaryComponentParameters | CommentaryPromoComponentParameters | ContainerComponentParameters | DataGridComponentParameters | LegendComponentParameters | MarketComponentParameters | MarketviewDashboardParameters | MarketviewWidgetParameters | MonitorComponentParameters | PlotComponentParameters | PromoComponentParameters | RelatedLinksComponentParameters | ResearchComponentParameters | ScreenerComponentParameters | SelectorComponentParameters | SeparatorComponentParameters | SignalDevopsComponentParameters | TreemapComponentParameters | VideoComponentParameters | WebinarComponentParameters | None = None
    name: str | None = name_field()


@gs_dataclass
class WorkspaceParameters(Base):
    layout: str | None = None
    components: tuple[WorkspaceComponent | None, ...] | None = None
    call_to_action: WorkspaceCallToAction | None = None
    can_share: bool | None = None
    date: WorkspaceDate | None = None
    disclaimer: str | None = None
    maintainers: tuple[str | None, ...] | None = None
    parent_collection_id: str | None = None
    tabs: tuple[WorkspaceTab | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class Workspace(Base):
    parameters: WorkspaceParameters | None = None
    id_: str | None = renamed('id')
    alias: str | None = None
    name: str | None = None
    type_: WorkspaceType | None = renamed('type')
    tags: tuple[str | None, ...] | None = None
    created_time: DateTime | None = None
    last_updated_time: DateTime | None = None
    created_by_id: str | None = None
    last_updated_by_id: str | None = None
    owner_id: str | None = None
    entitlements: Entitlements | None = None
    folder_name: str | None = None
    description: str | None = None
    children_aliases: tuple[str | None, ...] | None = None
    conversation_id: str | None = None
