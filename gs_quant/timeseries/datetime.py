# Copyright 2018 Goldman Sachs.
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#   http://www.apache.org/licenses/LICENSE-2.0
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.
# Portions copyright Anton Tuzov. Licensed under Apache 2.0 license
#
#
# Chart Service will attempt to make public functions (not prefixed with _) from this module available. Such functions
# should be fully documented: docstrings should describe parameters and the return value, and provide a 1-line
# description. Type annotations should be provided for parameters.
import datetime as dt
import re
from enum import Enum
from numbers import Real
from typing import Any, Optional, Union

import numpy as np
import pandas as pd

from ..data import DataContext
from ..datetime import GsCalendar
from ..datetime.date import DayCountConvention, PaymentFrequency, day_count_fraction
from ..datetime.relative_date import RelativeDate
from ..errors import MqTypeError, MqValueError
from .helper import (
    FREQ_DAY,
    FREQ_MONTH_END,
    FREQ_QUARTER_END,
    FREQ_YEAR_END,
    Interpolate,
    _create_enum,
    _enum_member,
    plot_function,
    requires_session,
)

"""
Date and time manipulation for timeseries, including date or time shifting, calendar operations, curve alignment and
interpolation operations. Includes sampling operations based on daif dates[0]te or time manipulation
"""

AggregateFunction: Union[Union[type, Enum], Any] = _create_enum(
    'AggregateFunction', ['max', 'min', 'mean', 'sum', 'first', 'last']
)
AggregatePeriod = _create_enum('AggregatePeriod', ['week', 'month', 'quarter', 'year'])

DateBound = Union[dt.date, str, None]

_TENOR_DAYS = {'d': 1, 'w': 7, 'm': 365 / 12, 'y': 365}


class Extrapolate(str, Enum):
    NONE = 'none'
    FORWARD = 'forward'
    BACKWARD = 'backward'
    BOTH = 'both'


class SpliceAdjust(str, Enum):
    NONE = 'none'
    ADDITIVE = 'additive'
    MULTIPLICATIVE = 'multiplicative'


class SpliceAnchor(str, Enum):
    LATER = 'later'
    EARLIER = 'earlier'


def _check_time_series(x: pd.Series):
    if not (isinstance(x.index, pd.DatetimeIndex) or all(isinstance(a, dt.date) for a in x.index.values)):
        raise MqValueError('input is not a time series')


def _to_date(bound: Union[dt.date, str]) -> dt.date:
    if isinstance(bound, str):
        return RelativeDate(bound).apply_rule()
    if isinstance(bound, dt.datetime):
        return bound.date()
    if isinstance(bound, dt.date):
        return bound
    raise MqTypeError(f'expected a date or a relative date such as "-1y", got {bound!r}')


def _naive_timestamp(value: dt.date) -> pd.Timestamp:
    stamp = pd.Timestamp(value)
    return stamp.tz_localize(None) if stamp.tz is not None else stamp


def _timestamps(index: pd.Index) -> pd.DatetimeIndex:
    stamps = index if isinstance(index, pd.DatetimeIndex) else pd.DatetimeIndex(pd.to_datetime(index))
    return stamps.tz_localize(None) if stamps.tz is not None else stamps


def _within(x: pd.Series, start_date: DateBound, end_date: DateBound) -> np.ndarray:
    start = None if start_date is None else _to_date(start_date)
    end = None if end_date is None else _to_date(end_date)
    if start is not None and end is not None and start > end:
        raise MqValueError(f'start date {start} is after end date {end}')
    days = _timestamps(x.index).values.astype('datetime64[D]')
    mask = np.ones(len(days), dtype=bool)
    if start is not None:
        mask &= days >= np.datetime64(start, 'D')
    if end is not None:
        mask &= days <= np.datetime64(end, 'D')
    return mask


def _observation(x: pd.Series, position: int, name: str) -> int:
    try:
        return range(len(x))[position]
    except IndexError:
        raise MqValueError(f'{name} is out of range for a series of {len(x)} observations') from None


def _with_timestamp_index(series: list[pd.Series]) -> list[pd.Series]:
    if not any(isinstance(s.index, pd.DatetimeIndex) for s in series):
        return series
    return [s if isinstance(s.index, pd.DatetimeIndex) else s.set_axis(pd.to_datetime(s.index)) for s in series]


def _concat(parts: list[pd.Series]) -> pd.Series:
    non_empty = [part for part in parts if not part.empty]
    return pd.concat(non_empty) if non_empty else parts[0].copy()


def __interpolate_step(x: pd.Series, dates: pd.Series = None) -> pd.Series:
    if x.empty:
        raise MqValueError('Cannot perform step interpolation on an empty series')

    first_date = pd.Timestamp(dates.index[0]) if isinstance(x.index[0], pd.Timestamp) else dates.index[0]

    # locate previous valid date or take first value from series
    prev = x.index[0] if first_date < x.index[0] else x.index[x.index.get_indexer([first_date], method='pad')]

    current = x[prev]

    curve = x.align(
        dates,
        'right',
    )[0]  # only need values from dates

    for knot in curve.items():
        if np.isnan(knot[1]):
            curve[knot[0]] = current
        else:
            current = knot[1]
    return curve


@plot_function
def align(
    x: Union[pd.Series, Real], y: Union[pd.Series, Real], method: Interpolate = Interpolate.INTERSECT
) -> Union[list[pd.Series], list[Real]]:
    """
    Align dates of two series or scalars

    :param x: first timeseries or scalar
    :param y: second timeseries or scalar
    :param method: interpolation method (default: intersect). Only used when both x and y are timeseries
    :return: timeseries with specified dates or two scalars from the input

    **Usage**

    Align the dates of two series using the specified interpolation method. Returns two series with dates based on the
    method of interpolation, for example, can be used to intersect the dates of two series, union dates with a defined
    manner to compute missing values.

    Interpolation methods:

    =========   ========================================================================
    Type        Behavior
    =========   ========================================================================
    intersect   Resultant series only have values on the intersection of dates /times.
    nan         Resultant series have values on the union of dates /times. Values will
                be NaN for dates or times only present in the other series
    zero        Resultant series have values on the union of  dates / times. Values will
                be zero for dates or times only present in the other series
    step        Resultant series have values on the union of  dates / times. Each series
                will use the value of the previous valid point if requested date does
                not exist. Values prior to the first date will be equivalent to the
                first available value
    time        Resultant series have values on the union of dates / times. Missing
                values surrounded by valid values will be interpolated given length of
                interval. Input series must use DateTimeIndex.
    =========   ========================================================================

    **Examples**

    Stepwize interpolation of series based on dates in second series:

    >>> a = generate_series(100)
    >>> b = generate_series(100)
    >>> align(a, b)

    **See also**

    :func:`sub`
    """
    if isinstance(x, Real) and isinstance(y, Real):
        return [x, y]
    if isinstance(x, Real):
        return [pd.Series(x, index=y.index), y]
    if isinstance(y, Real):
        return [x, pd.Series(y, index=x.index)]

    if method == Interpolate.INTERSECT:
        return x.align(y, 'inner')
    if method == Interpolate.NAN:
        return x.align(y, 'outer')
    if method == Interpolate.ZERO:
        return x.align(y, 'outer', fill_value=0)
    if method == Interpolate.TIME:
        new_x, new_y = x.align(y, 'outer')
        new_x = new_x.interpolate('time', limit_area='inside')
        new_y = new_y.interpolate('time', limit_area='inside')
        return [new_x, new_y]
    if method == Interpolate.STEP:
        new_x, new_y = x.align(y, 'outer')
        new_x = new_x.ffill().bfill()
        new_y = new_y.ffill().bfill()
        return [new_x, new_y]
    else:
        raise MqValueError(f'Unknown intersection type: {method}')


@plot_function
def interpolate(
    x: pd.Series,
    dates: Union[list[dt.date], list[dt.time], pd.Series] = None,
    method: Interpolate = Interpolate.INTERSECT,
) -> pd.Series:
    """
    Interpolate over specified dates or times

    :param x: timeseries to interpolate
    :param dates: array of dates/times or another series to interpolate
    :param method: interpolation method (default: intersect)
    :return: timeseries with specified dates

    **Usage**

    Interpolate the series X over the dates specified by the dates parameter. This can be an array of dates or another
    series, in which case the index of the series will be used to specify dates

    Interpolation methods:

    =========   ========================================================================
    Type        Behavior
    =========   ========================================================================
    intersect   Resultant series only has values on the intersection of dates /times.
                Will only contain intersection of valid dates / times in the series
    nan         Resultant series only has values on the intersection of dates /times.
                Value will be NaN for dates not present in the series
    zero        Resultant series has values on all requested dates / times. The series
                will have a value of zero where the requested date or time was not
                present in the series
    step        Resultant series has values on all requested dates / times. The series
                will use the value of the previous valid point if requested date does
                not exist. Values prior to the first date will be equivalent to the
                first available value
    time        Resultant series has values on all requested dates / times. Values
                between two points of the series are interpolated linearly in time;
                values outside the span of the series are NaN
    =========   ========================================================================

    **Examples**

    Stepwize interpolation of series based on dates in second series:

    >>> a = generate_series(100)
    >>> b = generate_series(100)
    >>> interpolate(a, b, Interpolate.INTERSECT)

    **See also**

    :func:`sub`
    """
    if dates is None:
        dates = x

    if isinstance(dates, pd.Series):
        align_series = dates
    else:
        align_series = pd.Series(np.nan, dates)

    if method == Interpolate.INTERSECT:
        return x.align(align_series, 'inner')[0]
    if method == Interpolate.NAN:
        return x.align(align_series, 'right')[0]
    if method == Interpolate.ZERO:
        return x.align(align_series, 'right', fill_value=0)[0]
    if method == Interpolate.STEP:
        return __interpolate_step(x, align_series)
    if method == Interpolate.TIME:
        source, target = (s.set_axis(_timestamps(s.index)) for s in (x, align_series))
        combined = source.reindex(source.index.union(target.index)).interpolate('time', limit_area='inside')
        return pd.Series(combined.reindex(target.index).values, index=align_series.index)
    else:
        raise MqValueError(f'Unknown intersection type: {method}')


@plot_function
def value(x: pd.Series, date: Union[dt.date, dt.time], method: Interpolate = Interpolate.STEP) -> pd.Series:
    """
    Value at specified date or time

    :param x: timeseries
    :param date: requested date or time
    :param method: interpolation method (default: step)
    :return: value at specified date or time

    **Usage**

    Returns the value of series X at the specified date:

    :math:`Y_t = X_{date}`

    If the requested date or time is not present in the series, the value function will return the value from the
    previous available date or time by default. Caller can specify other interpolation styles via the method param:

    Interpolation methods:

    =========   ========================================================================
    Type        Behavior
    =========   ========================================================================
    intersect   Only returns a value for valid dates
    nan         Value will be NaN for dates not present in the series
    zero        Value will be zero for dates not present in the series
    step        Value of the previous valid point if requested date does not exist.
                Values prior to the first date will be equivalent to the first available
                value
    time        Linear interpolation in time between the surrounding points. NaN
                outside the span of the series
    =========   ========================================================================

    **Examples**

    Value of series on 5Mar18:

    >>> a = generate_series(100)
    >>> value(a, date(2019, 1, 3)

    **See also**

    :func:`interpolate`
    """

    values = interpolate(x, [date], method)
    return None if values.empty else values.iloc[0]


@plot_function
def day(x: pd.Series) -> pd.Series:
    """
    Day of each value in series

    :param x: time series
    :return: day of observations

    **Usage**

    Returns the day as a numeric value for each observation in the series:

    :math:`Y_t = day(t)`

    Day of the time or date is the integer day number within the month, e.g. 1-31

    **Examples**

    Day for observations in series:

    >>> series = generate_series(100)
    >>> days = day(series)

    **See also**

    :func:`month` :func:`year`

    """
    return pd.Series(pd.to_datetime(x.index.to_series()).dt.day, dtype=np.int64)


@plot_function
def month(x: pd.Series) -> pd.Series:
    """
    Month of each value in series

    :param x: time series
    :return: month of observations

    **Usage**

    Returns the month as a numeric value for each observation in the series:

    :math:`Y_t = month(t)`

    Month of the time or date is the integer month number, e.g. 1-12

    **Examples**

    Day for observations in series:

    >>> series = generate_series(100)
    >>> days = month(series)

    **See also**

    :func:`day` :func:`year`

    """
    return pd.Series(pd.to_datetime(x.index.to_series()).dt.month, dtype=np.int64)


@plot_function
def year(x: pd.Series) -> pd.Series:
    """
    Year of each value in series

    :param x: time series
    :return: year of observations

    **Usage**

    Returns the year as a numeric value for each observation in the series:

    :math:`Y_t = year(t)`

    Year of the time or date is the integer year number, e.g. 2019, 2020

    **Examples**

    Year for observations in series:

    >>> series = generate_series(100)
    >>> days = year(series)

    **See also**

    :func:`day` :func:`month`

    """
    return pd.Series(pd.to_datetime(x.index.to_series()).dt.year, dtype=np.int64)


@plot_function
def quarter(x: pd.Series) -> pd.Series:
    """
    Quarter of each value in series

    :param x: time series
    :return: quarter of observations

    **Usage**

    Returns the quarter as a numeric value for each observation in the series:

    :math:`Y_t = quarter(t)`

    Quarter of the time or date is the integer quarter number, e.g. 1, 2, 3, 4

    **Examples**

    Quarter for observations in series:

    >>> series = generate_series(100)
    >>> days = quarter(series)

    **See also**

    :func:`day` :func:`month`

    """
    return pd.Series(pd.to_datetime(x.index.to_series()).dt.quarter, dtype=np.int64)


@plot_function
def weekday(x: pd.Series) -> pd.Series:
    """
    Weekday of each value in series

    :param x: time series
    :return: weekday of observations

    **Usage**

    Returns the weekday as a numeric value for each observation in the series:

    :math:`Y_t = weekday(t)`

    Weekday of the time or date is the integer day of the week, e.g. 0-6, where 0 represents Monday

    **Examples**

    Weekday for observations in series:

    >>> series = generate_series(100)
    >>> days = weekday(series)

    **See also**

    :func:`day` :func:`month`

    """
    return pd.Series(pd.to_datetime(x.index.to_series()).dt.weekday, dtype=np.int64)


@plot_function
def day_count_fractions(
    dates: Union[list[dt.date], pd.Series],
    convention: DayCountConvention = DayCountConvention.ACTUAL_360,
    frequency: PaymentFrequency = PaymentFrequency.MONTHLY,
) -> pd.Series:
    """
    Day count fractions between dates in series

    :param dates: time series or array of dates
    :param convention: day count convention (default: Actual/360 ISDA)
    :param frequency: payment frequency of instrument (optional)
    :return: series of day count fractions

    **Usage**

    Returns the day count fraction between dates in the series

    :math:`Y_t = DCF(t_{-1}, t)`

    Default is Actual/360 per ISDA specification:

    :math:`Y_t = \frac{Days(t_{-1}, t)}{360}`

    For a full list of available conventions, see
    `Day Count Conventions <https://developer.gs.com/docs/gsquant/guides/Dates/1-day-count-conventions>`_.
    For more information on day count conventions, see the
    `day count conventions <https://en.wikipedia.org/wiki/Day_count_convention>`_ page on Wikipedia

    **Examples**

    Weekday for observations in series:

    >>> series = generate_series(100)
    >>> days = day_count_fractions(series)

    **See also**

    :func:`day` :func:`month` :func:`year`

    """
    if isinstance(dates, pd.Series):
        date_list = list(dates.index)
    else:
        date_list = dates

    if len(date_list) < 2:
        return pd.Series(dtype=float)

    start_dates = date_list[0:-1]
    end_dates = date_list[1 : len(date_list)]

    dcfs = map(lambda a, b: day_count_fraction(a, b, convention, frequency), start_dates, end_dates)
    return pd.Series(data=[np.nan] + list(dcfs), index=date_list[0 : len(date_list)])


@plot_function
def date_range(
    x: pd.Series,
    start_date: Union[dt.date, int, str, None] = None,
    end_date: Union[dt.date, int, str, None] = None,
    weekdays_only: bool = False,
) -> pd.Series:
    """
    Create a time series from a (sub-)range of dates in an existing time series.

    :param x: time series
    :param start_date: first date to keep, inclusive. If integer, number of observations after the first. If a
        relative date such as "-1y", that date relative to today. Defaults to the start of the series
    :param end_date: last date to keep, inclusive. If integer, number of observations before the last. If a relative
        date such as "-1m", that date relative to today. Defaults to the end of the series
    :param weekdays_only: whether to include only weekdays in the sliced ranges
    :return: sliced time series

    **Usage**

    Returns a restricted ("sliced") time series based on start and end dates:

    :math:`Y_t = X_t |_{start \\leq t \\leq end}`

    Bounds are whole days, so an intraday series keeps every observation on the start and end dates.

    **Examples**

    Slice the first and last week of a time series:

    >>> series = generate_series(100)
    >>> sliced_series = date_range(series,7,7)

    create time series with the absolute date:

    >>> date_range(series, dt.date(2021,1,1), dt.date(2021,12,30))

    keep the last six months of a series:

    >>> date_range(series, '-6m')

    **See also**

    :func:`exclude_range` :func:`replace_range` :func:`lag`

    """
    if not isinstance(weekdays_only, bool):
        raise MqTypeError('expected a boolean value for "weekdays_only"')
    _check_time_series(x)

    first = _observation(x, start_date, 'start_date') if isinstance(start_date, int) else None
    last = _observation(x, -(1 + end_date), 'end_date') if isinstance(end_date, int) else None
    if first is not None and last is not None and first > last:
        raise MqValueError('start_date is after end_date')
    keep = _within(x, start_date if first is None else x.index[first], end_date if last is None else x.index[last])
    if first is not None:
        keep[:first] = False
    if last is not None:
        keep[last + 1 :] = False
    if weekdays_only:
        keep &= np.is_busday(_timestamps(x.index).values.astype('datetime64[D]'))
    return x.loc[keep]


@plot_function
def exclude_range(x: pd.Series, start_date: DateBound = None, end_date: DateBound = None) -> pd.Series:
    """
    Remove a range of dates from a time series.

    :param x: time series
    :param start_date: first date to remove, inclusive, or a relative date such as "-1m". Defaults to the start of
        the series
    :param end_date: last date to remove, inclusive, or a relative date such as "-1w". Defaults to the end of the
        series
    :return: time series without the observations between start_date and end_date

    **Usage**

    Removes every observation between the start and end dates:

    :math:`Y_t = X_t |_{t < start \\lor t > end}`

    At least one of the bounds must be given. Bounds are whole days.

    **Examples**

    Remove March 2021 from a series:

    >>> series = generate_series(100)
    >>> exclude_range(series, dt.date(2021, 3, 1), dt.date(2021, 3, 31))

    **See also**

    :func:`date_range` :func:`replace_range` :func:`filter_dates`

    """
    _check_time_series(x)
    if start_date is None and end_date is None:
        raise MqValueError('exclude_range needs a start date, an end date or both')
    return x.loc[~_within(x, start_date, end_date)]


@plot_function
def in_range(x: pd.Series, start_date: DateBound = None, end_date: DateBound = None) -> pd.Series:
    """
    Flag the observations of a time series that fall in a range of dates.

    :param x: time series
    :param start_date: first date of the range, inclusive, or a relative date such as "-1m". Defaults to the start
        of the series
    :param end_date: last date of the range, inclusive, or a relative date such as "-1w". Defaults to the end of the
        series
    :return: series of 1s and 0s on the dates of x

    **Usage**

    Returns 1 for each date of x within the range and 0 for every other date. Combine with :func:`if_` or
    :func:`multiply` to treat a period differently from the rest of a series.

    **Examples**

    Use another series during 2020 only:

    >>> x = generate_series(100)
    >>> y = generate_series(100)
    >>> if_(in_range(x, dt.date(2020, 1, 1), dt.date(2020, 12, 31)), y, x)

    **See also**

    :func:`if_` :func:`date_range`

    """
    _check_time_series(x)
    return pd.Series(_within(x, start_date, end_date).astype(int), index=x.index)


@plot_function
def replace_range(x: pd.Series, y: pd.Series, start_date: DateBound = None, end_date: DateBound = None) -> pd.Series:
    """
    Replace a range of dates in one time series with the observations of another.

    :param x: time series to patch
    :param y: time series supplying the replacement observations
    :param start_date: first date to replace, inclusive, or a relative date such as "-1m". Defaults to the first
        date of y
    :param end_date: last date to replace, inclusive, or a relative date such as "-1w". Defaults to the last date
        of y
    :return: time series with observations of x outside the range and observations of y inside it

    **Usage**

    Within the range, the observations of x are dropped and the observations of y are used in their place, so the
    replacement keeps the dates of y and also fills dates that x is missing. Outside the range x is unchanged.

    To replace a range with a constant, pass :func:`constant` on the dates of x.

    **Examples**

    Replace a period of bad data with a proxy:

    >>> x = generate_series(100)
    >>> proxy = generate_series(100)
    >>> replace_range(x, proxy, dt.date(2021, 3, 1), dt.date(2021, 3, 31))

    Replace a period with zeros:

    >>> replace_range(x, constant(0, x), dt.date(2021, 3, 1), dt.date(2021, 3, 31))

    **See also**

    :func:`exclude_range` :func:`splice` :func:`union`

    """
    _check_time_series(x)
    _check_time_series(y)
    if y.empty and start_date is None and end_date is None:
        return x.copy()
    x, y = _with_timestamp_index([x, y])
    inside = _within(x, start_date, end_date)
    if not y.empty:
        if start_date is None:
            inside &= np.asarray(x.index >= y.index[0])
        if end_date is None:
            inside &= np.asarray(x.index <= y.index[-1])
    return _concat([x.loc[~inside], y.loc[_within(y, start_date, end_date)]]).sort_index()


@plot_function
def append(series: list[pd.Series]) -> pd.Series:
    """
    Append data series

    :param series: an array of timeseries
    :return: concatenated timeseries

    **Usage**

    For input series [:math:`x_1`, :math:`x_2`, ... , :math:`x_n`], takes data from series :math:`x_i` until
    that series runs out, then appends data from `x_{i+1}` until that series runs out.

    **Examples**

    Append two series:

    >>> x = generate_series(100)
    >>> y = generate_series(100)
    >>> append([x, y])

    **See also**

    :func:`prepend`

    """
    if not len(series):
        return pd.Series(dtype='float64')
    non_empty = _with_timestamp_index([s for s in series if not s.empty])
    if not non_empty:
        return series[0].copy()
    res = non_empty[0].copy()
    for cur in non_empty[1:]:
        res = pd.concat([res, cur.loc[cur.index > res.index[-1]]])
    return res


@plot_function
def prepend(x: list[pd.Series]) -> pd.Series:
    """
    Prepend data series

    :param x: an array of timeseries
    :return: concatenated timeseries

    **Usage**

    For input series [:math:`x_1`, :math:`x_2`, ... , :math:`X_n`], takes data from series :math:`X_i` until
    the first date for which :math:`X_{i+1}` has data, useful when a higher quality series has a shorter history
    than a lower quality series.

    **Examples**

    Prepend two series:

    >>> x = generate_series(100)
    >>> y = generate_series(100)
    >>> prepend([x, y])

    **See also**

    :func:`union`

    """
    if not x:
        return pd.Series(dtype='float64')
    non_empty = _with_timestamp_index([s for s in x if not s.empty])
    if len(non_empty) < 2:
        return (non_empty or x)[0].copy()
    parts = [this.loc[this.index < following.index[0]] for this, following in zip(non_empty, non_empty[1:])]
    return pd.concat(parts + [non_empty[-1]])


@plot_function
def union(x: list[pd.Series]) -> pd.Series:
    """
    Fill in missing dates or times of one series with another

    :param x: an array of timeseries
    :return: combined series

    **Usage**

    Starting from :math:`i=1`, takes points from series :math:`x_i`. Where points are missing from :math:`x_i`,
    returns points from :math:`x_{i+1}`.

    **Examples**

    Union of two series:

    >>> x = generate_series(100)
    >>> y = generate_series(100)
    >>> union([x, y])

    **See also**

    :func:`prepend`

    """
    if len(x):
        x = _with_timestamp_index(x)
        res = pd.Series(dtype='float64', index=x[0].index)
        for series in x:
            res = res.combine_first(series)
    else:
        res = pd.Series(dtype='float64')
    return res


@plot_function
def splice(
    x: pd.Series,
    y: pd.Series,
    date: DateBound = None,
    adjust: SpliceAdjust = SpliceAdjust.NONE,
    anchor: SpliceAnchor = SpliceAnchor.LATER,
) -> pd.Series:
    """
    Join two time series at a date, optionally matching their levels at the join

    :param x: earlier series, used before the join date
    :param y: later series, used from the join date onwards
    :param date: join date, or a relative date such as "-1y". Defaults to the first date of y
    :param adjust: how to match levels at the join: none, additive or multiplicative (default: none)
    :param anchor: which series keeps its levels when adjusting: later or earlier (default: later)
    :return: joined time series

    **Usage**

    Takes observations of x before the join date and observations of y from the join date onwards. With the default
    join date this is the same as :func:`prepend` of the two series.

    When adjusting, the level of x at the join is its last valid value on or before the join date, and the level of
    y is its first valid value on or after it. With the default anchor the earlier series is shifted (additive) or
    scaled (multiplicative) to meet the later one, which extends the history of a series with a proxy. Anchor on the
    earlier series to continue a series of actuals with a forecast instead.

    **Examples**

    Extend the history of a short index with a proxy, scaling the proxy to the index level:

    >>> index_series = generate_series(100)
    >>> proxy = generate_series(200)
    >>> splice(proxy, index_series, adjust=SpliceAdjust.MULTIPLICATIVE)

    Continue actuals with a forecast from a given date, shifting the forecast to start from the last actual:

    >>> splice(actuals, forecast, dt.date(2025, 1, 1), SpliceAdjust.ADDITIVE, SpliceAnchor.EARLIER)

    **See also**

    :func:`prepend` :func:`append` :func:`replace_range`

    """
    adjust, anchor = _enum_member(SpliceAdjust, adjust), _enum_member(SpliceAnchor, anchor)
    _check_time_series(x)
    _check_time_series(y)
    if date is None and y.empty:
        return x.copy()
    x, y = _with_timestamp_index([x, y])
    if date is None:
        before = np.asarray(x.index < y.index[0])
        up_to_join = np.asarray(x.index <= y.index[0])
        from_join = np.ones(len(y), dtype=bool)
    else:
        before = ~_within(x, date, None)
        up_to_join = _within(x, None, date)
        from_join = _within(y, date, None)
    earlier, later = x.loc[before], y.loc[from_join]

    if adjust != SpliceAdjust.NONE and not earlier.empty and not later.empty:
        earlier_levels, later_levels = x.loc[up_to_join].dropna(), later.dropna()
        if earlier_levels.empty or later_levels.empty:
            raise MqValueError('cannot adjust levels: no valid values at the join')
        earlier_level, later_level = earlier_levels.iloc[-1], later_levels.iloc[0]
        if adjust == SpliceAdjust.MULTIPLICATIVE:
            if earlier_level * later_level <= 0:
                raise MqValueError(
                    'cannot adjust levels multiplicatively: the levels at the join are zero or of opposite sign'
                )
            if anchor == SpliceAnchor.LATER:
                earlier = earlier * (later_level / earlier_level)
            else:
                later = later * (earlier_level / later_level)
        elif anchor == SpliceAnchor.LATER:
            earlier = earlier + (later_level - earlier_level)
        else:
            later = later + (earlier_level - later_level)
    return _concat([earlier, later])


@plot_function
def bucketize(series: pd.Series, aggregate_function: AggregateFunction, period: AggregatePeriod) -> pd.Series:
    """
    Bucketize a series and apply aggregate function to each bucket

    :param series: input series
    :param aggregate_function: function to use for aggregating data in each bucket
    :param period: size of each bucket
    :return: output series

    **Usage**

    Bucketize a series and apply aggregate function to each bucket. The result will be indexed by the end date of each
    bucket.

    **Examples**

    Monthly mean of a series:

    >>> x = generate_series(100)
    >>> bucketize(x, AggregateFunction.MEAN, AggregatePeriod.MONTH)

    **See also**

    :func:`moving_average`
    """
    series = series.set_axis(pd.to_datetime(series.index))
    period_char = period.value[0].upper()
    frequency_map = {'W': 'W', 'M': FREQ_MONTH_END, 'Q': FREQ_QUARTER_END, 'Y': FREQ_YEAR_END}
    frequency = frequency_map.get(period_char, period_char)
    agg = aggregate_function.value
    result = series.resample(frequency).apply(agg)

    if result.empty:
        return result
    last_timestamp = min(series.index[-1], result.index[-1])
    idx = result.index[:-1].insert(len(result) - 1, last_timestamp)
    result.index = idx
    return result


@plot_function
def day_count(first: dt.date, second: dt.date) -> int:
    """
    Counts the number of business days between two dates. Monday through Friday are considered to be business days.

    :param first: first date
    :param second: second date
    :return: number of business days between first and second
    """
    if not (isinstance(first, dt.date) and isinstance(second, dt.date)):
        raise MqValueError('inputs must be dates')
    return np.busday_count(first, second)


@plot_function
def day_countdown(end_date: dt.date, start_date: dt.date = None, business_days: bool = False) -> pd.Series:
    """Create a series counting down the number of days from each date to ``end_date``.

    :param end_date: last date / countdown target
    :param start_date: first date in the generated series (default: today)
    :param business_days: whether to use business days (default False)
    :return: timeseries of day counts

    **Usage**

    The returned series is indexed by dates from ``start_date`` to ``end_date`` (inclusive). Values are integers giving
    the number of days between the index date and ``end_date``.

    If ``business_days`` is True, the index will include only Monday through Friday as business days and the
    counts will be business-day counts. If False (default), the index will include all
    calendar days and the counts will be calendar-day counts.

    **Examples**

    Calendar-day countdown from 7May21 to 17May21:
    >>> day_countdown(Date(2035, 5, 17), Date(2025, 5, 7))

    Business-day countdown (Mon-Fri only):
    >>> day_countdown(Date(2035, 5, 17), Date(2025, 5, 7), True)

    Calendar-day countdown starting today:
    >>> day_countdown(Date(2035, 5, 17))
    """
    if start_date is None:
        start_date = dt.date.today()

    if not isinstance(start_date, dt.date):
        raise MqValueError('start_date must be a date')
    if not isinstance(end_date, dt.date):
        raise MqValueError('end_date must be a date')

    if start_date > end_date:
        return pd.Series(dtype=np.int64)

    if business_days:
        idx = pd.bdate_range(start=start_date, end=end_date)
        if idx.empty:
            return pd.Series(dtype=np.int64)
        # busday_count is [start, end) so end_date itself is 0
        start_days = idx.values.astype('datetime64[D]')
        end_day = np.datetime64(end_date).astype('datetime64[D]')
        values = np.busday_count(start_days, end_day).astype(np.int64)
    else:
        idx = pd.date_range(start=start_date, end=end_date, freq=FREQ_DAY)
        start_days = idx.values.astype('datetime64[D]')
        end_day = np.datetime64(end_date).astype('datetime64[D]')
        values = (end_day - start_days).astype(np.int64)

    return pd.Series(values, index=idx)


@plot_function
def constant(value: float, dates: Union[pd.Series, dt.date, None] = None) -> pd.Series:
    """
    Series with the same value on every date

    :param value: value of the series
    :param dates: series whose dates (or numbers) to use, or a single date. Defaults to every day of the chart's date
        range
    :return: constant series

    **Usage**

    Returns :math:`Y_t = value` on the dates of another series, on a single date, or on every calendar day of the
    current date range. Useful as an input to functions that combine series, for example to replace a range of a
    series with a fixed level.

    **Examples**

    Zero on the dates of a series:

    >>> x = generate_series(100)
    >>> constant(0, x)

    A single point:

    >>> constant(1.5, dt.date(2025, 6, 30))

    **See also**

    :func:`replace_range` :func:`line`

    """
    if dates is None:
        context = DataContext.current
        index = pd.date_range(context.start_date, context.end_date, freq=FREQ_DAY)
    elif isinstance(dates, pd.Series):
        index = dates.index
    elif isinstance(dates, dt.date):
        index = pd.DatetimeIndex([pd.Timestamp(dates)])
    else:
        raise MqTypeError('dates must be a series or a date')
    return pd.Series(value, index=index, dtype=float)


def _check_x_values(*values):
    if all(isinstance(v, dt.date) for v in values):
        return
    if all(isinstance(v, Real) and not isinstance(v, bool) for v in values):
        return
    raise MqTypeError('x values must all be dates or all be numbers')


def _distance(start: Union[dt.date, float], end: Union[dt.date, float]) -> float:
    if isinstance(start, dt.date):
        return (_naive_timestamp(end) - _naive_timestamp(start)) / pd.Timedelta(days=1)
    return end - start


def _tenor_days(period: str) -> float:
    match = re.fullmatch(r'([1-9]\d*)([dwmy])', period)
    if match is None:
        raise MqValueError(f'invalid period "{period}": expected a tenor such as 1d, 1w, 1m or 1y')
    return int(match.group(1)) * _TENOR_DAYS[match.group(2)]


def _line_series(
    origin: Union[dt.date, float],
    level: float,
    slope: float,
    start: Union[dt.date, float],
    end: Union[dt.date, float, None],
    extrapolate: Extrapolate,
    domain: Optional[pd.Series],
) -> pd.Series:
    extrapolate = _enum_member(Extrapolate, extrapolate)
    backward = extrapolate in (Extrapolate.BACKWARD, Extrapolate.BOTH)
    forward = end is None or extrapolate in (Extrapolate.FORWARD, Extrapolate.BOTH)
    if isinstance(origin, dt.date):
        if domain is None:
            context = DataContext.current
            first = _naive_timestamp(start)
            last = first if end is None else _naive_timestamp(end)
            lo = min(first, pd.Timestamp(context.start_date)) if backward else first
            hi = max(last, pd.Timestamp(context.end_date)) if forward else last
            index = pd.date_range(lo, hi, freq=FREQ_DAY)
        else:
            _check_time_series(domain)
            index = domain.index
        offsets = np.asarray((_timestamps(index) - _naive_timestamp(origin)) / pd.Timedelta(days=1), dtype=float)
    else:
        if domain is None:
            if backward or forward:
                raise MqValueError('a line over numbers needs a domain series to extend over')
            index = pd.Index(sorted({float(start), float(end)}))
        elif pd.api.types.is_numeric_dtype(domain.index):
            index = domain.index
        else:
            raise MqTypeError('domain must be indexed by numbers when the x values are numbers')
        offsets = np.asarray(index, dtype=float) - origin

    keep = np.ones(len(offsets), dtype=bool)
    if not backward:
        keep &= offsets >= _distance(origin, start)
    if not forward:
        keep &= offsets <= _distance(origin, end)
    return pd.Series(level + slope * offsets, index=index)[keep]


@plot_function
def line(
    x1: Union[dt.date, float],
    y1: float,
    x2: Union[dt.date, float],
    y2: float,
    extrapolate: Extrapolate = Extrapolate.NONE,
    domain: Optional[pd.Series] = None,
) -> pd.Series:
    """
    Straight line through two points

    :param x1: x value of the first point: a date or a number
    :param y1: value at x1
    :param x2: x value of the second point: a date or a number, the same kind as x1
    :param y2: value at x2
    :param extrapolate: extend the line beyond the two points: none, forward, backward or both (default: none)
    :param domain: series whose dates (or numbers) to evaluate the line on. Defaults to every calendar day for dates
    :return: series of the line

    **Usage**

    Returns the line through :math:`(x_1, y_1)` and :math:`(x_2, y_2)`:

    :math:`Y_x = y_1 + (y_2 - y_1) \\frac{x - x_1}{x_2 - x_1}`

    For dates, :math:`x - x_1` is measured in calendar days. Without extrapolation the line runs from x1 to x2.
    Extrapolating extends it to the start and/or end of the chart's date range for dates, or of the domain series.
    Lines over numbers, such as tenors or strikes, can only be extrapolated over a domain series.

    **Examples**

    Line from 100 to 120 over 2024:

    >>> line(dt.date(2024, 1, 1), 100, dt.date(2024, 12, 31), 120)

    The same line projected forward on the dates of another series:

    >>> line(dt.date(2024, 1, 1), 100, dt.date(2024, 12, 31), 120, Extrapolate.FORWARD, generate_series(1000))

    Line over a curve indexed by tenor in years:

    >>> line(2, 3.5, 10, 4.1)

    **See also**

    :func:`line_slope` :func:`linear_trend` :func:`constant`

    """
    _check_x_values(x1, x2)
    span = _distance(x1, x2)
    if span == 0:
        raise MqValueError('x1 and x2 must be different')
    if span < 0:
        x1, y1, x2, y2, span = x2, y2, x1, y1, -span
    return _line_series(x1, y1, (y2 - y1) / span, x1, x2, extrapolate, domain)


@plot_function
def line_slope(
    x1: Union[dt.date, float],
    y1: float,
    slope: float,
    x2: Union[dt.date, float, None] = None,
    period: str = '1y',
    extrapolate: Extrapolate = Extrapolate.NONE,
    domain: Optional[pd.Series] = None,
) -> pd.Series:
    """
    Straight line through a point with a given slope

    :param x1: x value of the point: a date or a number
    :param y1: value at x1
    :param slope: change in value per period for dates, or per unit of x for numbers
    :param x2: where the line ends: a date or a number, the same kind as x1. Defaults to the end of the chart's date
        range for dates, or of the domain series
    :param period: tenor the slope is quoted over when x1 is a date, e.g. 1d, 1w, 1m or 1y (default: 1y). A month is
        365/12 days and a year 365 days
    :param extrapolate: extend the line beyond x1 and x2: none, forward, backward or both (default: none)
    :param domain: series whose dates (or numbers) to evaluate the line on. Defaults to every calendar day for dates
    :return: series of the line

    **Usage**

    Returns the line through :math:`(x_1, y_1)` with the given slope:

    :math:`Y_x = y_1 + slope \\times \\frac{x - x_1}{period}`

    **Examples**

    Line starting at 100 today and rising by 5 a year:

    >>> line_slope(dt.date.today(), 100, 5)

    Line falling by 2bp a month until the end of 2026, drawn back to the start of the chart:

    >>> line_slope(dt.date(2025, 1, 1), 4.25, -0.02, dt.date(2026, 12, 31), '1m', Extrapolate.BACKWARD)

    **See also**

    :func:`line` :func:`linear_trend`

    """
    _check_x_values(*(v for v in (x1, x2) if v is not None))
    slope_per_unit = slope / _tenor_days(period) if isinstance(x1, dt.date) else slope
    start, end = (x1, x2) if x2 is None or _distance(x1, x2) >= 0 else (x2, x1)
    return _line_series(x1, y1, slope_per_unit, start, end, extrapolate, domain)


@requires_session
@plot_function
def align_calendar(series: pd.Series, calendar: str) -> pd.Series:
    """
    Aligns a series to a given calendar removing values in the holiday calendar and the week mask (i.e. remove Saturday
    and Sunday)

    :param series: data series to align
    :param calendar: calendar to align the series (i.e. NYC, NYSE, USD)

    :return: timeseries of the data aligned to a calendar

    **Examples**

    >>> x = generate_series(100)
    >>> align_calendar(x, 'NYC')
    """
    gs_calendar = GsCalendar.get(calendar)
    cbd = pd.tseries.offsets.CustomBusinessDay(calendar=gs_calendar.business_day_calendar())
    filtered_series = series[
        series.index.isin(pd.date_range(start=series.first_valid_index(), end=series.last_valid_index(), freq=cbd))
    ]
    return filtered_series
