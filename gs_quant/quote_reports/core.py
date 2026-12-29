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

from typing import Any, Iterable

from gs_quant.base import CustomComments, QuoteReport
from gs_quant.workflow import HedgeTypes


def quote_report_from_dict(quote_report_dict: dict[str, Any] | QuoteReport | None):
    return QuoteReport.from_dict(quote_report_dict) if quote_report_dict is not None else None


def quote_reports_from_dicts(quote_report_dicts: Iterable[dict[str, Any]] | None):
    return [quote_report_from_dict(d) for d in quote_report_dicts] if quote_report_dicts is not None else None


def custom_comment_from_dict(in_dict: dict[str, Any] | CustomComments | None):
    return CustomComments.from_dict(in_dict) if in_dict is not None else None


def custom_comments_from_dicts(in_dicts: Iterable[dict[str, Any]] | None):
    return [custom_comment_from_dict(d) for d in in_dicts] if in_dicts is not None else None


def hedge_type_from_dict(hedge_type_dict: dict[str, Any] | HedgeTypes | None):
    return HedgeTypes.from_dict(hedge_type_dict) if hedge_type_dict is not None else None


def hedge_type_from_dicts(in_dicts: Iterable[dict[str, Any]] | None):
    return [hedge_type_from_dict(d) for d in in_dicts] if in_dicts is not None else None
