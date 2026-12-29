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
from gs_quant.base import Base, DictLike, EnumBase, gs_dataclass, name_field, renamed, static
from gs_quant.json_convertors import Date, DateTime


class DataSetType(EnumBase, Enum):    
    
    """Type of the dataset"""

    Alloy = 'Alloy'
    Snowflake = 'Snowflake'
    PDL = 'PDL'
    LHSnowflake = 'LHSnowflake'
    NativeSnowflake = 'NativeSnowflake'
    VendorSnowflake = 'VendorSnowflake'    


class DelayExclusionType(EnumBase, Enum):    
    
    """Type of the delay exclusion"""

    LAST_DAY_OF_THE_MONTH = 'LAST_DAY_OF_THE_MONTH'    


class DevelopmentStatus(EnumBase, Enum):    
    
    """The status of development of this dataset. Controls rate limit on query/upload."""

    Development = 'Development'
    Production = 'Production'    


class FieldFormat(EnumBase, Enum):    
    
    """Format to apply on field validation. Currently supports a subset of built-in
       formats (from JSON schema specification)."""

    date = 'date'
    date_time = 'date-time'    


class MarketDataMeasure(EnumBase, Enum):    
    
    Last = 'Last'
    Curve = 'Curve'
    Close_Change = 'Close Change'
    Previous_Close = 'Previous Close'    


class MeasureEntityType(EnumBase, Enum):    
    
    """Entity type associated with a measure."""

    ASSET = 'ASSET'
    SEC_MASTER_ASSET = 'SEC_MASTER_ASSET'
    BACKTEST = 'BACKTEST'
    KPI = 'KPI'
    COUNTRY = 'COUNTRY'
    SUBDIVISION = 'SUBDIVISION'
    REPORT = 'REPORT'
    HEDGE = 'HEDGE'
    PORTFOLIO = 'PORTFOLIO'
    RISK_MODEL = 'RISK_MODEL'    


@gs_dataclass
class AdvancedFilter(Base):
    column: str | None = None
    operator: str | None = None
    value: float | None = None
    values: tuple[str | None, ...] | None = None
    format_: str | None = renamed('format')
    name: str | None = name_field()


@gs_dataclass
class AlloyService(Base):
    base_url: str | None = None
    name: str | None = name_field()


@gs_dataclass
class ColumnEnumPair(Base):
    column: str | None = None
    enum_key: str | None = None
    name: str | None = name_field()


@gs_dataclass
class DataSetCondition(Base):
    column: str | None = None
    operator: str | None = None
    value: float | None = None
    values: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class DataSetDefaults(Base):
    start_seconds: float | None = None
    end_seconds: float | None = None
    delay_seconds: float | None = None
    name: str | None = name_field()


@gs_dataclass
class DataSetFieldEntityAttributes(Base):
    in_code: bool | None = None
    is_entity: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class DataSetFieldEntityClassifications(Base):
    groups: tuple[str | None, ...] | None = None
    data_set_id: str | None = None
    name: str | None = name_field()


@gs_dataclass
class DataSetFieldEntityNumberParameters(Base):
    maximum: int | None = None
    minimum: int | None = None
    name: str | None = name_field()


@gs_dataclass
class DataSetTrial(Base):
    bundle: str | None = None
    type_: str | None = static('display', alias='type')
    name: str | None = name_field()


@gs_dataclass
class EntityMetadata(Base):
    created_by_id: str | None = None
    created_time: DateTime | None = None
    last_updated_by_id: str | None = None
    last_updated_time: DateTime | None = None
    name: str | None = name_field()


@gs_dataclass
class ErrorInfo(Base):
    status_code: int | None = None
    reason_phrase: str | None = None
    title: str | None = None
    messages: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class FieldLinkSelector(Base):
    field_selector: str | None = None
    description: str | None = None
    display_name: str | None = None
    name: str | None = name_field()


@gs_dataclass
class MDAPI(Base):
    type_: str | None = renamed('type')
    quoting_styles: tuple[DictLike | None, ...] | None = None
    class_: str | None = renamed('class')
    name: str | None = name_field()


@gs_dataclass
class MarketDataField(Base):
    name: str | None = None
    mapping: str | None = None


@gs_dataclass
class MarketDataFilteredField(Base):
    field_: str | None = renamed('field')
    default_value: str | None = None
    default_numerical_value: float | None = None
    default_boolean_value: bool | None = None
    numerical_values: tuple[float | None, ...] | None = None
    values: tuple[str | None, ...] | None = None
    multi_measure: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class MeasureBacktest(Base):
    pass


@gs_dataclass
class MeasureKpi(Base):
    pass


@gs_dataclass
class MidPrice(Base):
    bid_column: str | None = None
    ask_column: str | None = None
    mid_column: str | None = None
    name: str | None = name_field()


@gs_dataclass
class ParserEntity(Base):
    only_normalized_fields: bool | None = None
    quotes: bool | None = None
    trades: bool | None = None
    only_mqtick_fields: bool | None = None
    include_trd_flg_proc: bool | None = None
    keep_raw_fields: tuple[str | None, ...] | None = None
    include_mmt: bool | None = None
    include_currency: bool | None = None
    separate_quote_exchange_codes: bool | None = None
    trade_ids: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class QueryProcessor(Base):
    processor_name: str | None = None
    manual_processor_name: str | None = None
    params: str | None = None
    name: str | None = name_field()


@gs_dataclass
class RemapFieldPair(Base):
    field_: str | None = renamed('field')
    remap_to: str | None = None
    name: str | None = name_field()


@gs_dataclass
class ResponseInfo(Base):
    request_id: str | None = None
    messages: tuple[str | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class SnowflakeConfig(Base):
    db: str | None = None
    drg_id: str | None = None
    id_column: str | None = renamed('IdColumn')
    date_time_column: str | None = None
    name: str | None = name_field()


@gs_dataclass
class StoredEntity(Base):
    stored_processor_name: str | None = None
    name: str | None = name_field()


@gs_dataclass
class SymbolFilterLink(Base):
    entity_field: str | None = None
    entity_type: str | None = static('MktCoordinate')
    name: str | None = name_field()


@gs_dataclass
class AlloyConfig(Base):
    data_service: AlloyService | None = None
    coverage_service: AlloyService | None = None
    name: str | None = name_field()


@gs_dataclass
class DataFilter(Base):
    field_: str | None = renamed('field')
    values: tuple[str | None, ...] | None = None
    column: str | None = None
    where: DataSetCondition | None = None
    name: str | None = name_field()


@gs_dataclass
class DataSetCoverageProperties(Base):
    prefixes: tuple[str | None, ...] | None = None
    prefix_type: str | None = None
    asset_classes: tuple[AssetClass | None, ...] | None = None
    asset_types: tuple[AssetType | None, ...] | None = None
    entity_types: tuple[MeasureEntityType | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class DataSetDelay(Base):
    until_seconds: float | None = None
    at_time_zone: str | None = None
    when: tuple[DelayExclusionType | None, ...] | None = None
    history_up_to_seconds: float | None = None
    history_up_to_time: DateTime | None = None
    history_up_to_months: float | None = None
    name: str | None = name_field()


@gs_dataclass
class DataSetFieldEntityStringParameters(Base):
    enum: tuple[str | None, ...] | None = None
    format_: FieldFormat | None = renamed('format')
    pattern: str | None = r'^[\w ]{1,256}$'
    max_length: int | None = None
    min_length: int | None = None
    name: str | None = name_field()


@gs_dataclass
class DataSetTransforms(Base):
    redact_columns: tuple[str | None, ...] | None = None
    round_columns: tuple[str | None, ...] | None = None
    remap_fields: tuple[RemapFieldPair | None, ...] | None = None
    name: str | None = name_field()


FieldFilterMapDataQuery = dict


@gs_dataclass
class FieldLink(Base):
    entity_identifier: str | None = None
    prefix: str | None = None
    additional_entity_fields: tuple[FieldLinkSelector | None, ...] | None = None
    entity_type: str | None = static('Asset')
    name: str | None = name_field()


@gs_dataclass
class MarketDataMapping(Base):
    asset_class: AssetClass | None = None
    query_type: str | None = None
    description: str | None = None
    scale: float | None = None
    frequency: MarketDataFrequency | None = None
    measures: tuple[MarketDataMeasure | None, ...] | None = None
    data_set: str | None = None
    vendor: MarketDataVendor | None = None
    fields: tuple[MarketDataField | None, ...] | None = None
    rank: float | None = None
    filtered_fields: tuple[MarketDataFilteredField | None, ...] | None = None
    asset_types: tuple[str | None, ...] | None = None
    entity_type: MeasureEntityType | None = None
    backtest_entity: MeasureBacktest | None = None
    kpi_entity: MeasureKpi | None = None
    multi_measure: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class ProcessorEntity(Base):
    filters: tuple[str | None, ...] | None = None
    parsers: tuple[ParserEntity | None, ...] | None = None
    deduplicate: tuple[str | None, ...] | None = None
    enum_type: tuple[str | None, ...] | None = None
    enums: tuple[ColumnEnumPair | None, ...] | None = None
    fill_fwd: str | None = None
    stored: tuple[StoredEntity | None, ...] | None = None
    additional_processors: tuple[QueryProcessor | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class SymbolFilterDimension(Base):
    field_: str | None = renamed('field')
    field_description: str | None = None
    symbol_filter_link: SymbolFilterLink | None = None
    name: str | None = name_field()


@gs_dataclass
class ComplexFilter(Base):
    operator: str | None = None
    simple_filters: tuple[DataFilter | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class DataGroup(Base):
    context: FieldValueMap | None = None
    data: tuple[FieldValueMap | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class DataQuery(Base):
    id_: str | None = renamed('id')
    data_set_id: str | None = None
    format_: Format | None = renamed('format')
    where: FieldFilterMapDataQuery | None = None
    vendor: MarketDataVendor | None = None
    start_date: Date | None = None
    end_date: Date | None = None
    start_time: DateTime | None = None
    page: int | None = None
    page_size: int | None = None
    end_time: DateTime | None = None
    relative_start_date: str | None = None
    relative_end_date: str | None = None
    adjust_as_of: DateTime | None = None
    as_of_time: DateTime | None = None
    id_as_of_date: Date | None = None
    use_temporal_x_ref: bool | None = False
    restrict_secondary_identifier: bool | None = False
    since: DateTime | None = None
    dates: tuple[Date, ...] | None = None
    times: tuple[DateTime, ...] | None = None
    delay: int | None = None
    intervals: int | None = None
    samples: int | None = None
    limit: int | None = None
    polling_interval: int | None = None
    group_by: tuple[str, ...] | None = None
    grouped: bool | None = None
    fields: tuple[DictLike | str, ...] | None = None
    restrict_fields: bool | None = False
    entity_filter: FieldFilterMapDataQuery | None = None
    interval: str | None = None
    distinct_consecutive: bool | None = False
    time_filter: TimeFilter | None = None
    use_field_alias: bool | None = False
    remap_schema_to_alias: bool | None = False
    show_linked_dimensions: bool | None = True
    use_project_processor: bool | None = False
    snapshot: bool | None = False
    search_until: DateTime | None = None
    markout: tuple[float, ...] | None = None
    offset_to_exchange_open: str | None = None
    offset_to_exchange_close: str | None = None
    multi_trading_session: bool | None = None
    multi_session: bool | None = None
    quote_consolidation: bool | None = None
    consolidation: bool | None = None
    primary: bool | None = None
    time_index: str | None = None
    empty_intervals: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class DataSetFieldEntity(Base):
    name: str | None = None
    description: str | None = None
    type_: str | None = renamed('type')
    id_: str | None = renamed('id')
    classifications: DataSetFieldEntityClassifications | None = None
    unique: bool | None = False
    field_java_type: str | None = None
    parameters: DataSetFieldEntityNumberParameters | DataSetFieldEntityStringParameters | None = None
    entitlements: Entitlements | None = None
    metadata: EntityMetadata | None = None
    attributes: DataSetFieldEntityAttributes | None = None


@gs_dataclass
class DataSetParameters(Base):
    frequency: str | None = None
    category: str | None = None
    sub_category: str | None = None
    methodology: str | None = None
    coverage: str | None = None
    coverages: tuple[AssetType | None, ...] | None = None
    notes: str | None = None
    history: str | None = None
    sample_start: DateTime | None = None
    sample_end: DateTime | None = None
    published_date: DateTime | None = None
    history_date: DateTime | None = None
    asset_class: AssetClass | None = None
    owner_ids: tuple[str | None, ...] | None = None
    support_ids: tuple[str | None, ...] | None = None
    support_distribution_list: tuple[str | None, ...] | None = None
    apply_market_data_entitlements: bool | None = None
    upload_data_policy: str | None = None
    logical_db: str | None = None
    snowflake_db: str | None = None
    symbol_strategy: str | None = None
    sub_symbol_strategy: str | None = None
    trials: tuple[DataSetTrial | None, ...] | None = None
    underlying_data_set_id: str | None = None
    immutable: bool | None = None
    include_in_catalog: bool | None = False
    coverage_enabled: bool | None = True
    use_created_time_for_upload: bool | None = None
    apply_entity_entitlements: bool | None = None
    development_status: DevelopmentStatus | None = None
    internal_owned: bool | None = None
    cr_limit_read: int | None = None
    cr_limit_write: int | None = None
    alloy_config: AlloyConfig | None = None
    external_distribution: bool | None = None
    snowflake_config: SnowflakeConfig | None = None
    name: str | None = name_field()


@gs_dataclass
class DataSetTransformation(Base):
    transforms: DataSetTransforms | None = None
    condition: DataSetCondition | None = None
    name: str | None = name_field()


@gs_dataclass
class DeleteCoverageQuery(Base):
    where: FieldFilterMapDataQuery | None = None
    delete_all: bool | None = False
    name: str | None = name_field()


@gs_dataclass
class FieldColumnPair(Base):
    field_: str | None = renamed('field')
    column: str | None = None
    field_description: str | None = None
    link: FieldLink | None = None
    aliases: tuple[str | None, ...] | None = None
    display_alias: str | None = None
    resolvable: bool | None = None
    name: str | None = name_field()


@gs_dataclass
class HistoryFilter(Base):
    absolute_start: DateTime | None = None
    absolute_end: DateTime | None = None
    relative_start_seconds: float | None = None
    relative_end_seconds: float | None = None
    delay: DataSetDelay | tuple[DataSetDelay | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class DataQueryResponse(Base):
    type_: str | None = renamed('type')
    request_id: str | None = None
    error_message: str | None = None
    id_: str | None = renamed('id')
    total_pages: int | None = None
    data_set_id: str | None = None
    entity_type: MeasureEntityType | None = None
    delay: int | None = None
    data: tuple[FieldValueMap | None, ...] | None = None
    groups: tuple[DataGroup | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class DataSetCatalogEntry(Base):
    id_: str | None = renamed('id')
    name: str | None = None
    vendor: str | None = None
    fields: DictLike | None = None
    description: str | None = None
    short_description: str | None = None
    data_product: str | None = None
    terms: str | None = None
    internal_only: bool | None = None
    actions: tuple[str | None, ...] | None = None
    default_start_seconds: float | None = None
    identifier_mapper_name: str | None = None
    identifier_updater_name: str | None = None
    default_delay_minutes: float | None = None
    apply_market_data_entitlements: bool | None = None
    sample: tuple[FieldValueMap | None, ...] | None = None
    parameters: DataSetParameters | None = None
    tags: tuple[str | None, ...] | None = None
    created_time: str | None = None
    last_updated_time: str | None = None
    start_date: Date | None = None
    mdapi: MDAPI | None = None


@gs_dataclass
class DataSetDimensions(Base):
    time_field: str | None = None
    symbol_dimensions: tuple[str | None, ...] | None = None
    transaction_time_field: str | None = None
    symbol_dimension_properties: tuple[FieldColumnPair | None, ...] | None = None
    non_symbol_dimensions: tuple[FieldColumnPair | None, ...] | None = None
    symbol_dimension_link: FieldLink | None = None
    linked_dimensions: tuple[FieldLinkSelector | None, ...] | None = None
    symbol_filter_dimensions: tuple[SymbolFilterDimension | None, ...] | None = None
    key_dimensions: tuple[str | None, ...] | None = None
    measures: tuple[FieldColumnPair | None, ...] | None = None
    entity_dimension: str | None = None
    name: str | None = name_field()


@gs_dataclass
class DataSetFieldEntityBulkRequest(Base):
    fields: tuple[DataSetFieldEntity, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class EntityFilter(Base):
    operator: str | None = None
    simple_filters: tuple[DataFilter | None, ...] | None = None
    complex_filters: tuple[ComplexFilter | None, ...] | None = None
    name: str | None = name_field()


@gs_dataclass
class DataSetFilters(Base):
    entity_filter: EntityFilter | None = None
    row_filters: tuple[DataFilter | None, ...] | None = None
    advanced_filters: tuple[AdvancedFilter | None, ...] | None = None
    history_filter: HistoryFilter | None = None
    time_filter: TimeFilter | None = None
    name: str | None = name_field()


@gs_dataclass
class DataSetEntity(Base):
    id_: str | None = renamed('id')
    name: str | None = None
    organization_id: str | None = None
    description: str | None = None
    short_description: str | None = None
    mappings: tuple[MarketDataMapping | None, ...] | None = None
    vendor: MarketDataVendor | None = None
    mdapi: MDAPI | None = None
    data_product: str | None = None
    entitlements: Entitlements | None = None
    query_processors: ProcessorEntity | None = None
    parameters: DataSetParameters | None = None
    dimensions: DataSetDimensions | None = None
    coverage_properties: DataSetCoverageProperties | None = None
    defaults: DataSetDefaults | None = None
    filters: DataSetFilters | None = None
    transformations: tuple[DataSetTransformation | None, ...] | None = None
    created_by_id: str | None = None
    created_time: DateTime | None = None
    last_updated_by_id: str | None = None
    last_updated_time: DateTime | None = None
    tags: tuple[str | None, ...] | None = None
    type_: DataSetType | None = renamed('type')
