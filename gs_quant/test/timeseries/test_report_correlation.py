"""
Copyright 2026 Xamit Kadirbekov and Daniyal Kadirbekov.
Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

  http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
"""

import math
import statistics
from unittest.mock import MagicMock

import pandas as pd
import pytest

from gs_quant.data import DataContext
from gs_quant.timeseries import measures_reports as mr


@pytest.mark.parametrize('window', [8, '8d'])
@pytest.mark.parametrize('scenario', ['external_flows', 'orthogonal_returns', 'custom_fixed_aum', 'no_flows'])
def test_report_correlation_uses_pnl_returns_not_aum_changes(monkeypatch, scenario, window):
    market = [0.01, 0.02, 0.01, 0.02, -0.01, -0.02, -0.01, -0.02]
    strategy = [0.01, -0.01, -0.01, 0.01, 0.01, -0.01, -0.01, 0.01] if scenario == 'orthogonal_returns' else market
    capital_changes = [-r for r in market] if scenario == 'external_flows' else market
    if scenario == 'custom_fixed_aum':
        capital_changes = [0.0] * len(market)
    dates = pd.bdate_range('2026-01-05', periods=len(market) + 1)
    capital, benchmark_prices = [1_000_000.0], [100.0]
    for capital_change, market_return in zip(capital_changes, market):
        capital.append(capital[-1] * (1 + capital_change))
        benchmark_prices.append(benchmark_prices[-1] * (1 + market_return))
    pnl = [0.0] + [capital[i] * r for i, r in enumerate(strategy)]
    report = MagicMock()
    report.get_aum.return_value = dict(zip(dates.strftime('%Y-%m-%d'), capital))
    report.get_pnl.return_value = pd.DataFrame({'date': dates.strftime('%Y-%m-%d'), 'pnl': pnl})
    asset = MagicMock()
    asset.get_data_coordinate.return_value.get_series.return_value = pd.Series(benchmark_prices, index=dates)
    monkeypatch.setattr(mr.PerformanceReport, 'get', lambda *a, **kw: report)
    monkeypatch.setattr(mr.SecurityMaster, 'get_asset', lambda *a, **kw: asset)

    # Independent Pearson definition applied to actual strategy returns.
    mean_s, mean_m = statistics.mean(strategy), statistics.mean(market)
    reference = sum((s - mean_s) * (m - mean_m) for s, m in zip(strategy, market)) / math.sqrt(
        sum((s - mean_s) ** 2 for s in strategy) * sum((m - mean_m) ** 2 for m in market)
    )
    with DataContext(dates[0].date(), dates[-1].date()):
        recovered_returns = mr._get_daily_pnl('report').iloc[1:]
        assert recovered_returns.to_list() == pytest.approx(strategy)
        correlation = mr.portfolio_correlation('report', 'benchmark', window).iloc[-1]
        r_squared = mr.r_squared('report', 'benchmark', window).iloc[-1]
    assert correlation == pytest.approx(reference, abs=1e-12)
    assert r_squared == pytest.approx(reference**2, abs=1e-12)
