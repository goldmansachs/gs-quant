"""
Copyright 2018 Goldman Sachs.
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
Portions copyright Anton Tuzov. Licensed under Apache 2.0 license
"""

import datetime as dt
from unittest import mock

import numpy as np
import pandas as pd
import pytest
from pandas.testing import assert_series_equal

from gs_quant.data import DataContext, Dataset
from gs_quant.datetime import DayCountConvention, GsCalendar
from gs_quant.datetime.relative_date import RelativeDate
from gs_quant.errors import MqTypeError, MqValueError
from gs_quant.test.api.test_risk import set_session
from gs_quant.timeseries import (
    AggregateFunction,
    AggregatePeriod,
    Extrapolate,
    Interpolate,
    SpliceAdjust,
    SpliceAnchor,
    align,
    align_calendar,
    append,
    bucketize,
    constant,
    date_range,
    day,
    day_count,
    day_count_fractions,
    day_countdown,
    exclude_range,
    in_range,
    interpolate,
    line,
    line_slope,
    month,
    prepend,
    quarter,
    replace_range,
    splice,
    union,
    value,
    weekday,
    year,
)


def test_basic():
    assert type(RelativeDate('0d').apply_rule()) is dt.date


def test_align():
    dates1 = [
        dt.date(2019, 1, 1),
        dt.date(2019, 1, 2),
        dt.date(2019, 1, 3),
        dt.date(2019, 1, 4),
        dt.date(2019, 1, 5),
    ]

    dates2 = [
        dt.date(2019, 1, 2),
        dt.date(2019, 1, 4),
        dt.date(2019, 1, 6),
    ]

    x = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0], index=dates1)
    y = pd.Series([20.0, 40.0, 60.0], index=dates2)

    expectedl = pd.Series([2.0, 4.0], index=[dt.date(2019, 1, 2), dt.date(2019, 1, 4)])
    expectedr = pd.Series([20.0, 40.0], index=[dt.date(2019, 1, 2), dt.date(2019, 1, 4)])

    result = align(x, y, Interpolate.INTERSECT)
    assert_series_equal(result[0], expectedl, obj="Align intersect left")
    assert_series_equal(result[1], expectedr, obj="Align intersect left")

    result = align(y, x, Interpolate.INTERSECT)
    assert_series_equal(result[0], expectedr, obj="Align intersect right")
    assert_series_equal(result[1], expectedl, obj="Align intersect right")

    union_dates = [
        dt.date(2019, 1, 1),
        dt.date(2019, 1, 2),
        dt.date(2019, 1, 3),
        dt.date(2019, 1, 4),
        dt.date(2019, 1, 5),
        dt.date(2019, 1, 6),
    ]

    expected1 = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0, np.nan], index=union_dates)
    expected2 = pd.Series([np.nan, 20.0, np.nan, 40.0, np.nan, 60.0], index=union_dates)

    result = align(x, y, Interpolate.NAN)
    assert_series_equal(result[0], expected1, obj="Align NaN left")
    assert_series_equal(result[1], expected2, obj="Align NaN left")

    result = align(y, x, Interpolate.NAN)
    assert_series_equal(result[0], expected2, obj="Align NaN right")
    assert_series_equal(result[1], expected1, obj="Align NaN right")

    expected1 = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0, 0.0], index=union_dates)
    expected2 = pd.Series([0.0, 20.0, 0.0, 40.0, 0.0, 60.0], index=union_dates)

    result = align(x, y, Interpolate.ZERO)
    assert_series_equal(result[0], expected1, obj="Align zero left")
    assert_series_equal(result[1], expected2, obj="Align zero left")

    result = align(y, x, Interpolate.ZERO)
    assert_series_equal(result[0], expected2, obj="Align zero right")
    assert_series_equal(result[1], expected1, obj="Align zero right")

    expected1 = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0, 5.0], index=union_dates)
    expected2 = pd.Series([20.0, 20.0, 20.0, 40.0, 40.0, 60.0], index=union_dates)

    result = align(x, y, Interpolate.STEP)
    assert_series_equal(result[0], expected1, obj="Align step left")
    assert_series_equal(result[1], expected2, obj="Align step left")

    result = align(y, x, Interpolate.STEP)
    assert_series_equal(result[0], expected2, obj="Align step left")
    assert_series_equal(result[1], expected1, obj="Align step left")

    xp = x.copy()
    yp = y.copy()
    xp.index = pd.to_datetime(xp.index)
    yp.index = pd.to_datetime(yp.index)
    up = pd.to_datetime(union_dates)

    expected1 = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0, np.nan], index=up)
    expected2 = pd.Series([np.nan, 20.0, 30.0, 40.0, 50.0, 60.0], index=up)

    result = align(xp, yp, Interpolate.TIME)
    assert_series_equal(result[0], expected1, obj="Align time left")
    assert_series_equal(result[1], expected2, obj="Align time left")

    result = align(yp, xp, Interpolate.TIME)
    assert_series_equal(result[0], expected2, obj="Align time right")
    assert_series_equal(result[1], expected1, obj="Align time right")

    a = pd.Series([0, 100, 110], index=pd.DatetimeIndex(['2019-07-01', '2019-07-08', '2019-07-10']))
    b = pd.Series([20, 60, 70], index=pd.DatetimeIndex(['2019-07-02', '2019-07-10', '2019-07-11']))
    result = align(a, b, Interpolate.TIME)

    u_index = a.index.union(b.index)
    assert_series_equal(result[0], pd.Series([0, 100 / 7, 100, 110, np.nan], index=u_index))
    assert_series_equal(result[1], pd.Series([np.nan, 20, 50, 60, 70], index=u_index))

    result = align(x, 3)
    assert_series_equal(result[0], x, obj="Align scalar left")
    assert_series_equal(result[1], pd.Series(3, index=dates1), obj="Align scalar left")

    result = align(3, x)
    assert_series_equal(result[0], pd.Series(3, index=dates1), obj="Align scalar left")
    assert_series_equal(result[1], x, obj="Align scalar right")

    result = align(1, 2)
    assert result[0] == 1
    assert result[1] == 2

    with pytest.raises(MqValueError):
        align(x, x, "None")


def test_interpolate():
    dates = [
        dt.date(2019, 1, 2),
        dt.date(2019, 1, 3),
        dt.date(2019, 1, 5),
        dt.date(2019, 1, 7),
    ]

    x = pd.Series([2.0, 3.0, 5.0, 7.0], index=dates)

    result = interpolate(x, dates)
    assert_series_equal(result, x, obj="Interpolate series by dates")

    result = interpolate(x, x)
    assert_series_equal(result, x, obj="Interpolate series by series dates")

    result = interpolate(x)
    assert_series_equal(result, x, obj="Interpolate series default")

    select_dates = [
        dt.date(2019, 1, 2),
        dt.date(2019, 1, 3),
        dt.date(2019, 1, 7),
    ]

    result = interpolate(x, select_dates)
    expected = pd.Series([2.0, 3.0, 7.0], index=select_dates)
    assert_series_equal(result, expected, obj="Interpolate subset of dates")

    select_dates = [
        dt.date(2019, 1, 1),
        dt.date(2019, 1, 2),
        dt.date(2019, 1, 4),
        dt.date(2019, 1, 5),
        dt.date(2019, 1, 6),
        dt.date(2019, 1, 7),
        dt.date(2019, 1, 8),
    ]

    intersect_dates = [
        dt.date(2019, 1, 2),
        dt.date(2019, 1, 5),
        dt.date(2019, 1, 7),
    ]

    result = interpolate(x, select_dates, Interpolate.INTERSECT)
    expected = pd.Series([2.0, 5.0, 7.0], index=intersect_dates)
    assert_series_equal(result, expected, obj="Interpolate intersect")

    result = interpolate(x, select_dates, Interpolate.NAN)
    expected = pd.Series([np.nan, 2.0, np.nan, 5.0, np.nan, 7.0, np.nan], index=select_dates)
    assert_series_equal(result, expected, obj="Interpolate nan")

    result = interpolate(x, select_dates, Interpolate.ZERO)
    expected = pd.Series([0.0, 2.0, 0.0, 5.0, 0.0, 7.0, 0.0], index=select_dates)
    assert_series_equal(result, expected, obj="Interpolate zero")

    date_series = pd.Series(range(len(select_dates)), index=select_dates)
    result = interpolate(x, date_series, Interpolate.ZERO)
    assert_series_equal(result, expected, obj="Interpolate zero with date series")

    result = interpolate(x, select_dates, Interpolate.STEP)
    expected = pd.Series([2.0, 2.0, 2.0, 5.0, 5.0, 7.0, 7.0], index=select_dates)
    assert_series_equal(result, expected, obj="Interpolate step dates")

    result = interpolate(x, pd.Series(np.nan, select_dates), Interpolate.STEP)
    expected = pd.Series([2.0, 2.0, 2.0, 5.0, 5.0, 7.0, 7.0], index=select_dates)
    assert_series_equal(result, expected, obj="Interpolate step series")

    xnan = pd.Series([np.nan, 3.0, 5.0, 7.0], index=dates)

    result = interpolate(xnan, select_dates, Interpolate.STEP)
    expected = pd.Series([np.nan, np.nan, np.nan, 5.0, 5.0, 7.0, 7.0], index=select_dates)
    assert_series_equal(result, expected, obj="Interpolate flat nan start")

    x = pd.Series([2.0, 3.0, 5.0, 7.0], index=pd.DatetimeIndex(dates))
    result = interpolate(x, select_dates, Interpolate.STEP)
    expected = pd.Series([2.0, 2.0, 2.0, 5.0, 5.0, 7.0, 7.0], index=pd.DatetimeIndex(select_dates))
    assert_series_equal(result, expected, obj="Interpolate step dates to series with timestamps")

    with pytest.raises(MqValueError, match="Unknown intersection type: None"):
        interpolate(x, x, "None")

    with pytest.raises(MqValueError, match="Cannot perform step interpolation on an empty series"):
        interpolate(pd.Series(dtype=float), select_dates, Interpolate.STEP)


def test_value():
    dates = [
        dt.date(2019, 1, 2),
        dt.date(2019, 1, 3),
        dt.date(2019, 1, 5),
        dt.date(2019, 1, 7),
    ]

    x = pd.Series([2.0, 3.0, 5.0, 7.0], index=dates)

    result = value(x, dt.date(2019, 1, 3))
    assert result == 3.0

    result = value(x, dt.date(2019, 1, 5))
    assert result == 5.0

    result = value(x, dt.date(2019, 1, 4))
    assert result == 3.0

    result = value(x, dt.date(2019, 1, 4), Interpolate.INTERSECT)
    assert result is None

    result = value(x, dt.date(2019, 1, 4), Interpolate.STEP)
    assert result == 3.0

    result = value(x, dt.date(2019, 1, 4), Interpolate.ZERO)
    assert result == 0.0

    result = value(x, dt.date(2019, 1, 4), Interpolate.NAN)
    assert np.isnan(result)


def test_day():
    dates = [
        dt.date(2019, 1, 1),
        dt.date(2019, 1, 2),
        dt.date(2019, 1, 3),
        dt.date(2019, 1, 4),
    ]

    x = pd.Series([1.0, 2.0, 3.0, 4.0], index=dates)

    result = day(x)
    expected = pd.Series([1, 2, 3, 4], index=dates)
    assert_series_equal(result, expected, obj="Day")


def test_weekday():
    dates = [
        dt.date(2019, 1, 7),
        dt.date(2019, 1, 8),
        dt.date(2019, 1, 9),
        dt.date(2019, 1, 10),
        dt.date(2019, 1, 11),
        dt.date(2019, 1, 12),
        dt.date(2019, 1, 13),
    ]

    x = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0], index=dates)

    result = weekday(x)
    expected = pd.Series([0, 1, 2, 3, 4, 5, 6], index=dates)
    assert_series_equal(result, expected, obj="Weekday")


def test_month():
    dates = [
        dt.date(2019, 1, 1),
        dt.date(2019, 2, 1),
        dt.date(2019, 3, 1),
        dt.date(2019, 4, 1),
    ]

    x = pd.Series([1.0, 2.0, 3.0, 4.0], index=dates)

    result = month(x)
    expected = pd.Series([1, 2, 3, 4], index=dates)
    assert_series_equal(result, expected, obj="Month")


def test_year():
    dates = [
        dt.date(2019, 1, 1),
        dt.date(2020, 1, 2),
        dt.date(2021, 1, 3),
        dt.date(2022, 1, 4),
    ]

    x = pd.Series([1.0, 2.0, 3.0, 4.0], index=dates)

    result = year(x)
    expected = pd.Series([2019, 2020, 2021, 2022], index=dates)
    assert_series_equal(result, expected, obj="Year")


def test_quarter():
    dates = [
        dt.date(2019, 1, 1),
        dt.date(2019, 4, 1),
        dt.date(2019, 7, 1),
        dt.date(2019, 10, 1),
    ]

    x = pd.Series([1.0, 2.0, 3.0, 4.0], index=dates)

    result = quarter(x)
    expected = pd.Series([1, 2, 3, 4], index=dates)
    assert_series_equal(result, expected, obj="Quarter")


def test_day_count_fractions():
    dates = [
        dt.date(2019, 1, 1),
        dt.date(2019, 1, 2),
        dt.date(2019, 1, 3),
        dt.date(2019, 1, 4),
        dt.date(2019, 1, 5),
        dt.date(2019, 1, 6),
    ]

    x = pd.Series(dtype=float)
    assert_series_equal(x, day_count_fractions(x))

    x = pd.Series([100.0, 101, 103.02, 100.9596, 100.9596, 102.978792], index=dates)

    result = day_count_fractions(x, DayCountConvention.ACTUAL_360)
    result2 = day_count_fractions(x.index, DayCountConvention.ACTUAL_360)
    dcf = 1 / 360
    expected = pd.Series([np.nan, dcf, dcf, dcf, dcf, dcf], index=dates)
    assert_series_equal(result, expected, obj="ACT/360")
    assert_series_equal(result2, expected, obj="ACT/360")

    result = day_count_fractions(x, DayCountConvention.ACTUAL_365F)
    dcf = 1 / 365
    expected = pd.Series([np.nan, dcf, dcf, dcf, dcf, dcf], index=dates)
    assert_series_equal(result, expected, obj="ACT/365")


def test_date_range():
    dates = [
        dt.date(2019, 1, 1),
        dt.date(2019, 1, 2),
        dt.date(2019, 1, 3),
        dt.date(2019, 1, 4),
        dt.date(2019, 1, 5),
        dt.date(2019, 1, 6),
    ]

    values = [1.0, 2.0, 3.0, 4.0, 5.0, 7.0]
    s0 = pd.Series(values, index=dates)
    s1 = pd.Series(values, index=pd.date_range('2019-01-01', periods=6, freq='D').date)

    for x in [s0, s1]:
        assert (date_range(x, 0, 0) == x).all()
        assert (date_range(x, 0, 0, True) == x.iloc[:-2]).all()

        assert date_range(x, 0, dt.date(2019, 1, 3)).index[-1] == dt.date(2019, 1, 3)
        assert (date_range(x, 0, dt.date(2019, 1, 3)) == x.iloc[:3]).all()

        assert date_range(x, dt.date(2019, 1, 3), dt.date(2019, 1, 6)).index[0] == dt.date(2019, 1, 3)
        assert date_range(x, dt.date(2019, 1, 3), dt.date(2019, 1, 6)).index[-1] == dt.date(2019, 1, 6)
        assert (date_range(x, dt.date(2019, 1, 3), dt.date(2019, 1, 6)) == x.iloc[2:6]).all()

    y = pd.Series(values, index=pd.date_range('2020-10-23', periods=6, freq='D'))
    assert (date_range(y, 1, 1, True) == y.iloc[3:5]).all()

    with pytest.raises(MqValueError):
        date_range(pd.Series([1]), 0, 0)

    with pytest.raises(MqTypeError):
        date_range(pd.Series([1]), 0, 0, 'string')

    idx = pd.date_range('2019-01-01', periods=6, freq='D')
    z = pd.Series(values, index=idx)
    result = date_range(z, dt.date(2019, 1, 3), 1)
    assert (result == z.iloc[2:5]).all()


def test_append():
    x = pd.Series([3.1, 4.1, 5.1], index=pd.date_range('2019-01-03', '2019-01-05'))
    y = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0, 7.0], index=pd.date_range('2019-01-01', "2019-01-06"))

    assert_series_equal(append([]), pd.Series(dtype='float64'), obj='append empty')

    assert_series_equal(append([x]), x, obj='append one series')

    actual = append([x, y])
    expected = pd.Series([3.1, 4.1, 5.1, 7.0], index=pd.date_range('2019-01-03', '2019-01-06'))
    assert_series_equal(actual, expected, obj='append two series')

    x = pd.Series([3.1, 4.1, 5.1], index=pd.date_range('2019-01-01 02:00', periods=3, freq='h'))
    y = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0, 7.0], index=pd.date_range('2019-01-01', periods=6, freq='h'))

    actual = append([x, y])
    expected = pd.Series([3.1, 4.1, 5.1, 7.0], index=pd.date_range('2019-01-01 02:00', periods=4, freq='h'))
    assert_series_equal(actual, expected, obj='append two real-time series')


def test_prepend():
    x = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0, 7.0], index=pd.date_range('2019-01-01', "2019-01-06"))
    y = pd.Series([3.1, 4.1, 5.1], index=pd.date_range('2019-01-03', '2019-01-05'))

    assert_series_equal(prepend([]), pd.Series(dtype='float64'), obj='prepend empty')

    assert_series_equal(prepend([x]), x, obj='prepend one series')

    actual = prepend([x, y])
    expected = pd.Series([1.0, 2.0, 3.1, 4.1, 5.1], index=pd.date_range('2019-01-01', '2019-01-05'))
    assert_series_equal(actual, expected, obj='prepend two series')

    x = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0, 7.0], index=pd.date_range('2019-01-01', periods=6, freq='h'))
    y = pd.Series([3.1, 4.1, 5.1], index=pd.date_range('2019-01-01 02:00', periods=3, freq='h'))

    actual = prepend([x, y])
    expected = pd.Series([1.0, 2.0, 3.1, 4.1, 5.1], index=pd.date_range('2019-01-01', periods=5, freq='h'))
    assert_series_equal(actual, expected, obj='prepend two real-time series')


def test_union():
    x = pd.Series([3.1, 4.1, np.nan], index=pd.date_range('2019-01-03', '2019-01-05'))
    y = pd.Series([1.0, np.nan, 3.0, 4.0, 5.0, 6.0], index=pd.date_range('2019-01-01', "2019-01-06"))
    z = pd.Series([60.0, 70.0], index=pd.date_range('2019-01-06', "2019-01-07"))

    assert_series_equal(union([]), pd.Series(dtype='float64'), obj='union empty')

    x.index.freq = None
    assert_series_equal(union([x]), x, obj='union of one series')

    actual = union([x, y, z])
    expected = pd.Series([1.0, np.nan, 3.1, 4.1, 5.0, 6.0, 70], index=pd.date_range('2019-01-01', '2019-01-07'))
    assert_series_equal(actual, expected, check_freq=False, obj='union of three series')

    x = pd.Series([3.1, 4.1, np.nan], index=pd.date_range('2019-01-01 02:00', periods=3, freq='h'))
    y = pd.Series([1.0, np.nan, 3.0, 4.0, 5.0, 6.0], index=pd.date_range('2019-01-01', periods=6, freq='h'))

    actual = union([x, y])
    expected = pd.Series([1.0, np.nan, 3.1, 4.1, 5.0, 6.0], index=pd.date_range('2019-01-01', periods=6, freq='h'))
    assert_series_equal(actual, expected, obj='union of two real-time series')


def test_bucketize():
    dates = pd.bdate_range(start='1/1/2021', end='4/23/2021')
    series = pd.Series(range(len(dates)), index=dates)

    actual = bucketize(series, AggregateFunction.MAX, AggregatePeriod.MONTH)
    expected_index = pd.DatetimeIndex(
        [dt.date(2021, 1, 31), dt.date(2021, 2, 28), dt.date(2021, 3, 31), dt.date(2021, 4, 23)]
    )
    expected = pd.Series([20, 40, 63, 80], index=expected_index)
    actual.index.freq = None  # Ignore the index freq
    assert_series_equal(actual, expected, check_index_type=False)


def test_day_count():
    assert day_count(dt.date(2021, 5, 7), dt.date(2021, 5, 10)) == 1
    assert day_count(dt.date(2021, 5, 10), dt.date(2021, 5, 14)) == 4
    assert day_count(dt.date(2021, 5, 10), dt.date(2021, 5, 17)) == 5

    with pytest.raises(MqValueError):
        day_count(dt.date(2021, 5, 7), '2021-05-10')


def test_day_countdown():
    start_dt = dt.date(2021, 5, 7)
    end_dt = dt.date(2021, 5, 17)

    # calendar days (default)
    actual = day_countdown(end_dt, start_dt)
    expected_idx = pd.date_range(start=start_dt, end=end_dt, freq='D')
    expected = pd.Series(list(range(10, -1, -1)), index=expected_idx, dtype=np.int64)
    assert_series_equal(actual, expected, obj='day_countdown calendar days')

    # business days (Mon-Fri)
    actual_bus = day_countdown(end_dt, start_dt, business_days=True)
    expected_bus_idx = pd.bdate_range(start=start_dt, end=end_dt)
    expected_bus = pd.Series([6, 5, 4, 3, 2, 1, 0], index=expected_bus_idx, dtype=np.int64)
    assert_series_equal(actual_bus, expected_bus, obj='day_countdown business days')

    # start_date after end_date => empty
    actual_empty = day_countdown(end_dt, dt.date(2021, 5, 18))
    assert_series_equal(actual_empty, pd.Series(dtype=np.int64), obj='day_countdown empty range')

    # type validation
    with pytest.raises(MqValueError):
        day_countdown(end_dt, '2021-05-07')

    with pytest.raises(MqValueError):
        day_countdown('2021-05-07', start_dt)

    # calendar single-day
    actual_single = day_countdown(dt.date(2021, 5, 17), dt.date(2021, 5, 17))
    expected_single_idx = pd.date_range(start=dt.date(2021, 5, 17), end=dt.date(2021, 5, 17), freq='D')
    expected_single = pd.Series([0], index=expected_single_idx, dtype=np.int64)
    assert_series_equal(actual_single, expected_single, obj='day_countdown single day calendar')

    # business single-day on weekend
    weekend = dt.date(2021, 5, 15)  # Saturday
    actual_weekend = day_countdown(weekend, weekend, business_days=True)
    expected_weekend = pd.Series(dtype=np.int64)
    assert_series_equal(actual_weekend, expected_weekend, obj='day_countdown single day business weekend')

    # business countdown over a weekend: Fri -> Mon
    fri = dt.date(2021, 5, 14)
    mon = dt.date(2021, 5, 17)
    actual_fri_mon = day_countdown(mon, fri, business_days=True)
    expected_fri_mon_idx = pd.bdate_range(start=fri, end=mon)
    expected_fri_mon = pd.Series([1, 0], index=expected_fri_mon_idx, dtype=np.int64)
    assert_series_equal(actual_fri_mon, expected_fri_mon, obj='day_countdown business cross weekend')

    # default start_date
    class _PatchedDate(dt.date):
        @classmethod
        def today(cls):
            return cls(2021, 5, 15)

    class _DtShim:
        date = _PatchedDate

    with mock.patch.dict(day_countdown.__globals__, {'dt': _DtShim}):
        actual_default = day_countdown(_PatchedDate(end_dt.year, end_dt.month, end_dt.day))

        expected_default_idx = pd.date_range(start=dt.date(2021, 5, 15), end=dt.date(2021, 5, 17), freq='D')
        expected_default = pd.Series([2, 1, 0], index=expected_default_idx, dtype=np.int64)
        assert_series_equal(actual_default, expected_default, obj='day_countdown default start_date')


@mock.patch.object(Dataset, 'get_coverage')
@mock.patch.object(Dataset, 'get_data')
def test_align_calendar(mocker_data, mocker_cov):
    dates = pd.date_range(start='1/1/2023', end='1/31/2023')
    series = pd.Series(range(len(dates)), index=dates)

    set_session()
    mocker_data.return_value = pd.DataFrame(index=[dt.datetime(2023, 1, 3)], data={'holiday': 'New Year'})
    mocker_cov.return_value = pd.DataFrame()

    GsCalendar.reset()

    aligned_series = align_calendar(series, 'NYC')
    # Check if the holiday was removed
    assert dt.datetime(2023, 1, 3) not in aligned_series
    # Check the first saturday was removed
    assert dt.datetime(2023, 1, 7) not in aligned_series
    # Check full series length is correct
    assert aligned_series.size == 21


def test_bucketize_empty_series():
    empty_series = pd.Series(dtype=float)
    result = bucketize(empty_series, AggregateFunction.MAX, AggregatePeriod.MONTH)
    assert result.empty, "The result should be an empty series when the input series is empty."


def test_bucketize_leaves_input_unchanged():
    x = pd.Series([1.0, 2.0], index=[dt.date(2021, 1, 4), dt.date(2021, 2, 1)])
    bucketize(x, AggregateFunction.LAST, AggregatePeriod.MONTH)
    assert not isinstance(x.index, pd.DatetimeIndex)


def _daily(values, start='2024-01-01'):
    return pd.Series(values, index=pd.date_range(start, periods=len(values), freq='D'), dtype=float)


def test_date_range_open_and_relative_bounds():
    x = _daily([1, 2, 3, 4, 5])
    assert_series_equal(date_range(x, dt.date(2024, 1, 3)), x.iloc[2:], check_freq=False)
    assert_series_equal(date_range(x, end_date=dt.date(2024, 1, 2)), x.iloc[:2], check_freq=False)

    today = dt.date.today()
    recent = pd.Series(range(5), index=pd.date_range(today - dt.timedelta(days=4), today), dtype=float)
    assert_series_equal(date_range(recent, '-2d'), recent.iloc[2:], check_freq=False)

    intraday = pd.Series(
        [1.0, 2.0, 3.0], index=pd.to_datetime(['2024-01-01 10:00', '2024-01-02 11:00', '2024-01-03 12:00'])
    )
    assert_series_equal(date_range(intraday, dt.date(2024, 1, 2), dt.date(2024, 1, 3)), intraday.iloc[1:])

    ticks = pd.Series(range(10), index=pd.date_range('2024-01-02 10:00', periods=10, freq='min'), dtype=float)
    assert_series_equal(date_range(ticks, 5), ticks.iloc[5:], check_freq=False)
    assert_series_equal(date_range(ticks, 0, 5), ticks.iloc[:5], check_freq=False)
    assert_series_equal(date_range(ticks, 2, dt.date(2024, 1, 2)), ticks.iloc[2:], check_freq=False)
    assert_series_equal(date_range(x, dt.datetime(2024, 1, 4, 15, 30)), x.iloc[3:], check_freq=False)
    assert_series_equal(date_range(x, 0, -2), x.iloc[:2], check_freq=False)
    assert_series_equal(date_range(x, -2), x.iloc[3:], check_freq=False)

    for start, end in [(0, 5), (0, 7), (5, 0), (3, 2), (3, dt.date(2024, 1, 2))]:
        with pytest.raises(MqValueError):
            date_range(x, start, end)
    with pytest.raises(MqValueError):
        date_range(x, dt.date(2024, 1, 4), dt.date(2024, 1, 2))
    with pytest.raises(MqTypeError):
        date_range(x, 1.5)


def test_exclude_range_and_in_range():
    x = _daily([1, 2, 3, 4, 5])
    actual = exclude_range(x, dt.date(2024, 1, 2), dt.date(2024, 1, 3))
    assert_series_equal(actual, x.iloc[[0, 3, 4]], check_freq=False)
    assert_series_equal(exclude_range(x, dt.date(2024, 1, 4)), x.iloc[:3], check_freq=False)
    with pytest.raises(MqValueError):
        exclude_range(x)

    expected = pd.Series([0, 1, 1, 0, 0], index=x.index)
    assert_series_equal(in_range(x, dt.date(2024, 1, 2), dt.date(2024, 1, 3)), expected)


def test_replace_range():
    x = pd.Series([1.0, 2.0, 5.0, 6.0], index=pd.to_datetime(['2024-01-01', '2024-01-02', '2024-01-05', '2024-01-06']))
    proxy = _daily([20, 30, 40, 50], start='2024-01-02')
    all_days = pd.date_range('2024-01-01', '2024-01-06')

    actual = replace_range(x, proxy, dt.date(2024, 1, 2), dt.date(2024, 1, 4))
    expected = pd.Series([1.0, 20.0, 30.0, 40.0, 5.0, 6.0], index=all_days)
    assert_series_equal(actual, expected, check_freq=False, check_index_type=False, obj='range filling missing dates')

    actual = replace_range(x, proxy)
    expected = pd.Series([1.0, 20.0, 30.0, 40.0, 50.0, 6.0], index=all_days)
    assert_series_equal(actual, expected, check_freq=False, check_index_type=False, obj='range defaults to y')

    actual = replace_range(x, constant(0, x), dt.date(2024, 1, 5))
    assert_series_equal(actual, pd.Series([1.0, 2.0, 0.0, 0.0], index=x.index), obj='constant from a date')

    dated = pd.Series([1.0, 2.0], index=[dt.date(2024, 1, 1), dt.date(2024, 1, 2)])
    assert list(replace_range(dated, proxy).values) == [1.0, 20.0, 30.0, 40.0, 50.0]
    assert_series_equal(replace_range(x, pd.Series(dtype=float)), x)


def test_splice():
    proxy = _daily([10, 11, 12, 13, 14])
    later = _daily([100, 110, 120], start='2024-01-04')
    all_days = pd.date_range('2024-01-01', '2024-01-06')

    assert_series_equal(splice(proxy, later), prepend([proxy, later]), obj='default join date')

    actual = splice(proxy, later, dt.date(2024, 1, 5))
    expected = pd.Series([10.0, 11.0, 12.0, 13.0, 110.0, 120.0], index=all_days)
    assert_series_equal(actual, expected, check_freq=False, obj='explicit join date')

    actual = splice(proxy, later, adjust=SpliceAdjust.MULTIPLICATIVE)
    expected = pd.Series([1000 / 13, 1100 / 13, 1200 / 13, 100.0, 110.0, 120.0], index=all_days)
    assert_series_equal(actual, expected, check_freq=False, obj='history scaled to the later series')

    actual = splice(proxy, later, dt.date(2024, 1, 5), SpliceAdjust.ADDITIVE, SpliceAnchor.EARLIER)
    expected = pd.Series([10.0, 11.0, 12.0, 13.0, 14.0, 24.0], index=all_days)
    assert_series_equal(actual, expected, check_freq=False, obj='later series shifted to the earlier one')

    actual = splice(proxy, later, adjust=SpliceAdjust.MULTIPLICATIVE, anchor=SpliceAnchor.EARLIER)
    assert list(actual.iloc[3:]) == pytest.approx([13.0, 14.3, 15.6])
    actual = splice(proxy, later, adjust=SpliceAdjust.ADDITIVE)
    assert list(actual.iloc[:3]) == [97.0, 98.0, 99.0]

    with pytest.raises(MqValueError):
        splice(proxy * 0, later, adjust=SpliceAdjust.MULTIPLICATIVE)
    with pytest.raises(MqValueError):
        splice(-proxy, later, adjust=SpliceAdjust.MULTIPLICATIVE)
    with pytest.raises(MqValueError):
        splice(proxy, later * np.nan, adjust=SpliceAdjust.ADDITIVE)
    assert_series_equal(splice(proxy, pd.Series(dtype=float)), proxy)

    by_name = splice(proxy, later, adjust='multiplicative', anchor='earlier')
    by_member = splice(proxy, later, adjust=SpliceAdjust.MULTIPLICATIVE, anchor=SpliceAnchor.EARLIER)
    assert_series_equal(by_name, by_member)
    with pytest.raises(MqValueError):
        splice(proxy, later, adjust='scaled')


def test_append_prepend_union_with_empty_and_mixed_indexes():
    empty = pd.Series(dtype=float)
    x = _daily([1, 2, 3])
    dated = pd.Series([3.5, 4.0], index=[dt.date(2024, 1, 3), dt.date(2024, 1, 4)])

    assert_series_equal(append([empty, empty]), empty)
    assert_series_equal(append([empty, x]), x)
    assert_series_equal(append([x, empty]), x)
    assert list(append([dated, dated.iloc[1:] * 2]).values) == [3.5, 4.0]
    assert_series_equal(prepend([x, empty]), x)
    assert list(append([x, dated]).values) == [1.0, 2.0, 3.0, 4.0]
    assert list(prepend([x, dated]).values) == [1.0, 2.0, 3.5, 4.0]
    assert isinstance(union([dated, x]).index, pd.DatetimeIndex)


def test_interpolate_time():
    x = pd.Series([1.0, 4.0], index=pd.to_datetime(['2024-01-01', '2024-01-04']))
    dates = [dt.date(2024, 1, 2), dt.date(2024, 1, 5)]
    assert_series_equal(interpolate(x, dates, Interpolate.TIME), pd.Series([2.0, np.nan], index=dates))
    assert value(x, dt.date(2024, 1, 3), Interpolate.TIME) == 3.0


def test_constant():
    x = _daily([1, 2, 3])
    assert_series_equal(constant(5, x), pd.Series(5.0, index=x.index))

    point = constant(1.5, dt.date(2025, 6, 30))
    assert point.to_dict() == {pd.Timestamp('2025-06-30'): 1.5}

    with DataContext(dt.date(2024, 1, 1), dt.date(2024, 1, 10)):
        assert len(constant(0)) == 10
    with pytest.raises(MqTypeError):
        constant(1, 'today')


def test_line():
    actual = line(dt.date(2024, 1, 1), 10, dt.date(2024, 1, 5), 14)
    expected = pd.Series([10.0, 11.0, 12.0, 13.0, 14.0], index=pd.date_range('2024-01-01', '2024-01-05'))
    assert_series_equal(actual, expected, check_freq=False, check_index_type=False)
    assert_series_equal(line(dt.date(2024, 1, 5), 14, dt.date(2024, 1, 1), 10), actual)

    with DataContext(dt.date(2023, 12, 30), dt.date(2024, 1, 7)):
        forward = line(dt.date(2024, 1, 1), 10, dt.date(2024, 1, 5), 14, Extrapolate.FORWARD)
        both = line(dt.date(2024, 1, 1), 10, dt.date(2024, 1, 5), 14, Extrapolate.BOTH)
    assert forward.index[0] == pd.Timestamp('2024-01-01') and forward.iloc[-1] == 16.0
    assert both.index[0] == pd.Timestamp('2023-12-30') and both.iloc[0] == 8.0

    domain = pd.Series(0.0, index=pd.to_datetime(['2023-12-25', '2024-01-03', '2024-01-10']))
    on_domain = line(dt.date(2024, 1, 1), 10, dt.date(2024, 1, 5), 14, Extrapolate.FORWARD, domain)
    assert on_domain.to_dict() == {pd.Timestamp('2024-01-03'): 12.0, pd.Timestamp('2024-01-10'): 19.0}

    assert line(2, 3.0, 10, 5.0).to_dict() == {2.0: 3.0, 10.0: 5.0}
    curve = pd.Series(0.0, index=[1.0, 5.0, 30.0])
    assert line(2, 3.0, 10, 5.0, Extrapolate.BOTH, curve).to_dict() == {1.0: 2.75, 5.0: 3.75, 30.0: 10.0}

    with pytest.raises(MqValueError):
        line(2, 3.0, 10, 5.0, Extrapolate.FORWARD)
    with pytest.raises(MqValueError):
        line(dt.date(2024, 1, 1), 1, dt.date(2024, 1, 1), 2)
    with pytest.raises(MqTypeError):
        line(dt.date(2024, 1, 1), 1, 5, 2)
    with pytest.raises(MqTypeError):
        line(2, 3.0, 10, 5.0, domain=domain)

    by_name = line(2, 3.0, 10, 5.0, 'both', curve)
    assert_series_equal(by_name, line(2, 3.0, 10, 5.0, Extrapolate.BOTH, curve))
    with pytest.raises(MqValueError):
        line(2, 3.0, 10, 5.0, 'ahead', curve)


def test_line_slope():
    weekly = line_slope(dt.date(2024, 1, 1), 100, 7, dt.date(2024, 1, 15), '1w')
    assert len(weekly) == 15 and weekly.iloc[-1] == 114.0

    with DataContext(dt.date(2024, 1, 1), dt.date(2024, 1, 10)):
        to_chart_end = line_slope(dt.date(2024, 1, 1), 0, 365)
    assert to_chart_end.index[-1] == pd.Timestamp('2024-01-10') and to_chart_end.iloc[-1] == 9.0

    curve = pd.Series(0.0, index=[1.0, 2.0, 5.0])
    assert line_slope(2, 1.0, 0.5, domain=curve).to_dict() == {2.0: 1.0, 5.0: 2.5}
    assert line_slope(2, 1.0, 0.5, 4).to_dict() == {2.0: 1.0, 4.0: 2.0}

    with pytest.raises(MqValueError):
        line_slope(dt.date(2024, 1, 1), 0, 1, period='1q')


if __name__ == "__main__":
    pytest.main(args=["test_datetime.py"])
