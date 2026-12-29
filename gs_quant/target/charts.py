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
from gs_quant.json_convertors import Date, DateTime, FloatOrStr


class ChartAnnotationFontStyle(EnumBase, Enum):    
    
    """Style of the font."""

    italic = 'italic'
    normal = 'normal'    


class ChartAnnotationFontWeight(EnumBase, Enum):    
    
    """Weight of the font."""

    bold = 'bold'
    normal = 'normal'    


class ChartAnnotationLineType(EnumBase, Enum):    
    
    """Type of the line."""

    dashed = 'dashed'
    solid = 'solid'    


class ChartAnnotationRangeLabelType(EnumBase, Enum):    
    
    """Type of the range label."""

    withPct = 'withPct'
    withoutPct = 'withoutPct'    


class ChartAnnotationTextAlign(EnumBase, Enum):    
    
    """Alignment of the text."""

    center = 'center'
    left = 'left'
    right = 'right'    


class ChartAnnotationTextDecoration(EnumBase, Enum):    
    
    """Decoration of the text."""

    none = 'none'
    underline = 'underline'
    strike_through = 'strike-through'    


class ChartAnnotationType(EnumBase, Enum):    
    
    """Type of the annotation."""

    arrow = 'arrow'
    circle = 'circle'
    line = 'line'
    oval = 'oval'
    range = 'range'
    rect = 'rect'
    text = 'text'    


class ChartFill(EnumBase, Enum):    
    
    """Chart Fill Type"""

    _None = 'None'
    Solid = 'Solid'
    Gradient = 'Gradient'    


class ChartLineDrawType(EnumBase, Enum):    
    
    """Line Draw Type"""

    Area = 'Area'
    Bars = 'Bars'
    Candlesticks = 'Candlesticks'
    Lines = 'Lines'
    _None = 'None'
    StepAfter = 'StepAfter'
    StepBefore = 'StepBefore'
    StepLinear = 'StepLinear'
    Volumes = 'Volumes'    


class ChartLineType(EnumBase, Enum):    
    
    """Line Type"""

    Bubble = 'Bubble'
    Solid = 'Solid'
    Knotted = 'Knotted'
    Dashed = 'Dashed'
    OHLC = 'OHLC'    


class ChartRegressionStrokeType(EnumBase, Enum):    
    
    """Chart Regression Stroke Type"""

    Line = 'Line'
    Dash = 'Dash'    


class ChartRegressionType(EnumBase, Enum):    
    
    """Chart Regression Type"""

    Linear = 'Linear'
    Exponential = 'Exponential'
    PlotData = 'PlotData'    


class ChartType(EnumBase, Enum):    
    
    """Chart Type"""

    bar = 'bar'
    line = 'line'
    scatter = 'scatter'    


@gs_dataclass
class ChartDisplaySettings(Base):
    scatter_fill: bool | None = None
    bar_chart_type: str | None = None
    bar_padding: float | None = None
    name: str | None = name_field()


@gs_dataclass
class ChartLabelSettings(Base):
    hide_last_value_labels: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class ChartProperties(Base):
    x: str | None = None
    x_label: str | None = None
    y: str | None = None
    y_label: str | None = None
    color: str | None = None
    shape: str | None = None
    name: str | None = name_field()


@gs_dataclass
class ChartShare(Base):
    guids: tuple[str, ...] | None = None
    version: int | None = None
    name: str | None = name_field()


@gs_dataclass
class ChartTime(Base):
    start: str | None = None
    end: str | None = None
    relative_start: str | None = None
    relative_end: str | None = None
    timezone: str | None = None
    name: str | None = name_field()


@gs_dataclass
class ParameterField(Base):
    field_: str | None = renamed('field')
    values: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class XAxisSettings(Base):
    auto_fit_range_to_data: bool | None = None
    label: str | None = None
    show_grid_lines: bool | None = None
    ignore_nil_date: bool | None = None
    x_axis_date_format: str | None = None
    decimal_precision: int | None = None
    label_format: str | None = None
    name: str | None = name_field()


@gs_dataclass
class YAxisSettings(Base):
    decimal_precision: int | None = None
    id_: str | None = renamed('id')
    label: str | None = None
    label_format: str | None = None
    max_: float | None = renamed('max')
    min_: float | None = renamed('min')
    show_grid_lines: bool | None = None
    hide: bool | None = None
    invert_axis: bool | None = None
    show_label: bool | None = None
    is_enable_gradient_coloring: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class ChartAnnotation(Base):
    id_: str | None = renamed('id')
    type_: ChartAnnotationType | None = renamed('type')
    chart_type: ChartType | None = None
    start_time: DateTime | None = None
    end_time: DateTime | None = None
    start_value: str | None = None
    end_value: str | None = None
    color: str | None = None
    is_proportional: bool | None = False
    fill_color: str | None = None
    font_size: float | None = None
    font_style: ChartAnnotationFontStyle | None = None
    font_weight: ChartAnnotationFontWeight | None = None
    label: str | None = None
    line_height: float | None = None
    line_type: ChartAnnotationLineType | None = None
    line_width: float | None = None
    radius: float | None = None
    range_label_type: ChartAnnotationRangeLabelType | None = None
    text_align: ChartAnnotationTextAlign | None = None
    text_decoration: ChartAnnotationTextDecoration | None = None
    text_width: float | None = None
    text_height: float | None = None
    y_axis_index: float | None = None
    name: str | None = name_field()


@gs_dataclass
class ChartExpression(Base):
    axis: str | None = None
    color: str | None = None
    delete_gap: bool | None = None
    delete_weekends: bool | None = None
    digits: float | None = None
    disable: bool | None = None
    fill: ChartFill | None = None
    has_x_grid: bool | None = None
    has_y_grid: bool | None = None
    show_statistics: bool | None = None
    hide: bool | None = None
    label: str | None = None
    line_type: ChartLineType | None = None
    line_draw_type: ChartLineDrawType | None = None
    line_transparency: float | None = None
    line_width: float | None = None
    x_label: str | None = None
    y_label: str | None = None
    default_gradient: bool | None = None
    hide_last_value_label: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class ChartRegression(Base):
    type_: ChartRegressionType | None = renamed('type')
    line_data_index: int | None = None
    is_visible: bool | None = None
    show_statistical_info: bool | None = None
    stroke_color: str | None = None
    stroke_type: ChartRegressionStrokeType | None = None
    stroke_width: float | None = None
    name: str | None = name_field()


@gs_dataclass
class ConstructorParameter(Base):
    type_: str | None = renamed('type')
    values: tuple[ParameterField | None, ...] | None = None
    options: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class TemplateVariable(Base):
    name: str | None = None
    display_name: str | None = None
    constructor_type: str | None = None
    parameters: ConstructorParameter | None = None
    default_value: FloatOrStr | None = None
    hide: bool | None = False
    tooltip: str | None = None


@gs_dataclass
class Chart(Base):
    name: str | None = None
    id_: str | None = renamed('id')
    owner_id: str | None = None
    created_by_id: str | None = None
    created_time: DateTime | None = None
    last_updated_by_id: str | None = None
    last_updated_time: DateTime | None = None
    entitlements: Entitlements | None = None
    entitlement_exclusions: EntitlementExclusions | None = None
    title: str | None = None
    subtitle: str | None = None
    rank: int | None = None
    folder_name: str | None = None
    description: str | None = None
    description_history: tuple[str | None, ...] | None = None
    expressions: tuple[ChartExpression | None, ...] | None = None
    chart_type: ChartType | None = None
    chart_properties: tuple[ChartProperties | None, ...] | None = None
    regression_properties: tuple[ChartRegression | None, ...] | None = None
    real_time: bool | None = None
    conversation_id: str | None = None
    show_controls_toolbar: bool | None = None
    interval: str | None = None
    relative_start_date: str | None = None
    relative_end_date: str | None = None
    start_date: Date | None = None
    end_date: Date | None = None
    start_time: DateTime | None = None
    end_time: DateTime | None = None
    tags: tuple[str | None, ...] | None = None
    auto_tags: tuple[str | None, ...] | None = None
    show_statistics: bool | None = None
    copy_from_id: str | None = None
    style_id: str | None = None
    version: int | None = None
    draft_view_id: str | None = None
    label_settings: ChartLabelSettings | None = None
    time_settings: ChartTime | None = None
    x_axis_settings: XAxisSettings | None = None
    display_settings: ChartDisplaySettings | None = None
    y_axes_settings: tuple[YAxisSettings | None, ...] | None = None
    y_axes_settings_bar: tuple[YAxisSettings | None, ...] | None = None
    annotations: tuple[ChartAnnotation | None, ...] | None = None
    template_variables: DictLike | None = None
    parameters: dict | None = None
    controls: tuple[dict | bool | float | str | None, ...] | None = None
    ai: str | None = None
    ai_user_prompt: str | None = None
