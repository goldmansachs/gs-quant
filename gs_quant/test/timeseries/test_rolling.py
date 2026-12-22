"""
Copyright 2022 Goldman Sachs.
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

import datetime as dt
import time

import numpy as np
import pandas as pd
import pytest

from gs_quant.timeseries.helper import rolling_apply, rolling_offset
from gs_quant.timeseries.statistics import rolling_std


class Timer:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        self.start = time.perf_counter()

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f'{self.name} ran in {(time.perf_counter() - self.start) * 1000:.2f}ms')


@pytest.mark.parametrize(
    "frequency,count,unit",
    [('D', 22, 'days'), ('D', 4, 'weeks'), ('D', 3, 'months'), ('D', 1, 'years'), ('s', 12, 'hours')],
)
def test_rolling_date_offset(frequency, count, unit):
    length = 1000
    rng = np.random.default_rng()
    values = [rng.random() if rng.random() > 0.1 else np.nan for _ in range(length)]
    s = pd.Series(values, index=pd.date_range(end=dt.datetime.now(), freq=frequency, periods=length))
    offset = pd.DateOffset(**{unit: count})

    print(f'\nseries frequency: {frequency}, offset: {count}{unit}')
    with Timer('simple rolling'):
        expected = pd.Series(
            [np.nanmean(s.loc[(s.index > idx - offset) & (s.index <= idx)]) for idx in s.index], index=s.index
        )

    with Timer('rolling with method name'):
        a1 = rolling_offset(s, offset, np.nanmean, 'mean')
    pd.testing.assert_series_equal(expected, a1, obj="Pandas mean")

    with Timer('rolling without method name'):
        a2 = rolling_offset(s, offset, np.nanmean)
    pd.testing.assert_series_equal(expected, a2, obj="generic mean")


def _calendar_window_series():
    rng = np.random.default_rng(0)
    values = rng.normal(100, 5, 300)
    values[rng.random(300) < 0.1] = np.nan
    values[100:150] = np.nan
    days = pd.date_range('2024-01-01', periods=300)
    with_inf = values.copy()
    with_inf[200] = np.inf
    return {
        'daily': pd.Series(values, index=days),
        'date objects': pd.Series(values, index=days.date),
        'repeated dates': pd.Series(values, index=days[:150].repeat(2)),
        'intraday over month end': pd.Series(values, index=pd.date_range('2024-02-20', periods=300, freq='5h')),
        'infinite value': pd.Series(with_inf, index=days),
        'unsorted': pd.Series(values, index=days[::-1]),
        'empty': pd.Series(dtype=float, index=pd.DatetimeIndex([])),
    }


@pytest.mark.filterwarnings('ignore::RuntimeWarning')
@pytest.mark.parametrize('case', _calendar_window_series())
@pytest.mark.parametrize('unit,count', [('weeks', 2), ('months', 1), ('years', 1)])
def test_calendar_window_matches_rolling_apply(case, unit, count):
    s = _calendar_window_series()[case]
    offset = pd.DateOffset(**{unit: count})
    functions = {
        'min': np.nanmin,
        'max': np.nanmax,
        'mean': np.nanmean,
        'median': np.nanmedian,
        'sum': np.nansum,
        'prod': np.nanprod,
        'var': lambda a: np.nanvar(a, ddof=1),
    }
    for name, function in functions.items():
        expected = rolling_apply(s, offset, function)
        pd.testing.assert_series_equal(rolling_offset(s, offset, function, name), expected, obj=name)


@pytest.mark.filterwarnings('ignore::RuntimeWarning')
@pytest.mark.parametrize('case', ['daily', 'date objects'])
def test_calendar_window_std(case):
    s = _calendar_window_series()[case]
    offset = pd.DateOffset(months=1)
    expected = rolling_apply(s, offset, lambda a: np.nanstd(a, ddof=1))
    pd.testing.assert_series_equal(rolling_std(s, offset), expected)


if __name__ == "__main__":
    pytest.main(args=["test_rolling.py", "-s"])
