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
#
#
# Chart Service will attempt to make public functions (not prefixed with _) from this module available. Such functions
# should be fully documented: docstrings should describe parameters and the return value, and provide a 1-line
# description. Type annotations should be provided for parameters.
import re
from enum import Enum
from numbers import Real
from typing import Optional, Union

import numpy as np
import pandas as pd

from gs_quant.datetime import relative_date_add

from ..errors import MqValueError
from . import align
from .helper import Interpolate, Window, _enum_member, plot_function

"""
Timeseries analysis library contains functions used to analyze properties of timeseries, including laging, differencing,
autocorrelation, co-integration and other operations
"""


class ThresholdType(str, Enum):
    percentage = "percentage"
    absolute = "absolute"


class FillMethod(str, Enum):
    STEP = "step"
    LINEAR = "linear"
    ZERO = "zero"


class FillFrequency(str, Enum):
    DAY = "day"
    WEEKDAY = "weekday"


@plot_function
def smooth_spikes(
    x: pd.Series, threshold: float, threshold_type: ThresholdType = ThresholdType.percentage
) -> pd.Series:
    """
    Smooth out the spikes of a series. If a point is larger/smaller than (1 +/- threshold) times both neighbors, replace
    it with the average of those neighbours. Note: the first and last points in the input series are dropped.

    :param x: timeseries
    :param threshold: minimum increment to trigger filter
    :param threshold_type: type of threshold check
    :return: smoothed timeseries

    **Usage**

    Returns series where values that exceed the threshold relative to both neighbors are replaced.

    **Examples**

    Generate price series and smooth spikes over a threshold of 0.5.

    >>> prices = generate_series(100)
    >>> smooth_spikes(prices, 0.5)

    **See also**

    :func:`exponential_moving_average`
    """

    def check_percentage(previous, current, next_, multiplier) -> bool:
        current_higher = current > previous * multiplier and current > next_ * multiplier
        current_lower = previous > current * multiplier and next_ > current * multiplier
        return current_higher or current_lower

    def check_absolute(previous, current, next_, absolute) -> bool:
        current_higher = current > previous + absolute and current > next_ + absolute
        current_lower = previous > current + absolute and next_ > current + absolute
        return current_higher or current_lower

    if len(x) < 3:
        return pd.Series(dtype=float)

    threshold_value, check_spike = (
        (threshold, check_absolute) if threshold_type == ThresholdType.absolute else ((1 + threshold), check_percentage)
    )

    result = x.astype(float)
    current, next_ = x.iloc[0:2]
    for i in range(1, len(x) - 1):
        previous = current
        current = next_
        next_ = x.iloc[i + 1]

        if check_spike(previous, current, next_, threshold_value):
            result.iloc[i] = (previous + next_) / 2

    return result[1:-1]


@plot_function
def smooth_outliers(x: pd.Series, threshold: float = 0.5) -> pd.Series:
    """
    Smooth out anomalous regimes in a series, including prolonged dips or spikes that deviate
    significantly from the local trend and then revert.

    A point is flagged when its value deviates from a rolling median by more than ``threshold``
    as a fraction (e.g. 0.5 = 50 %). Flagged regions are replaced by linearly interpolating
    between the nearest normal neighbours.

    Unlike :func:`smooth_spikes`, this function handles multiple consecutive outliers and
    prolonged anomalous regimes (e.g. a sustained dip lasting months).

    :param x: timeseries
    :param threshold: fractional deviation from the rolling median to flag as anomalous
        (default 0.5, i.e. 50 %). A point is flagged when
        ``abs(value - rolling_median) / rolling_median > threshold``.
    :return: timeseries with anomalous regions replaced by linear interpolation

    **Usage**

    Smooth anomalous regimes where the value drops (or spikes) more than 50 % from the local trend.

    **Examples**

    Smooth anomalous dips that deviate more than 50 % from the local level:

    >>> prices = generate_series(100)
    >>> smooth_outliers(prices, threshold=0.5)

    **See also**

    :func:`smooth_spikes`
    """
    if len(x) < 3:
        return x.copy()

    if threshold <= 0:
        raise MqValueError('threshold must be positive')

    values = x.astype(float)

    # Use a rolling median over a large window as the "expected" level.
    # The window must be large enough that the anomalous region doesn't
    # dominate it.  We use the full series length (global median) as default,
    # then iteratively refine: after removing flagged points the median
    # becomes cleaner, which may reveal more of the anomalous region.
    result = values.copy()
    ever_outlier = pd.Series(False, index=x.index)

    for _ in range(10):
        # Build the expected-level series from clean (non-flagged) points,
        # interpolating across gaps, then smoothing with a large rolling
        # median so that the natural trend is preserved while the anomalous
        # region (which is the minority of the data) does not dominate.
        expected = values.copy()
        expected[ever_outlier] = np.nan
        expected = expected.interpolate(method='index').ffill().bfill()
        win = max(len(x) * 3 // 4, min(len(x), 30))
        expected = expected.rolling(window=win, center=True, min_periods=1).median()

        # Flag points that deviate from the expected level by more than threshold
        safe_expected = expected.replace(0, np.nan)
        pct_dev = ((values - expected) / safe_expected).abs()
        is_outlier = pct_dev > threshold

        new_outliers = is_outlier & ~ever_outlier
        if not new_outliers.any():
            break

        ever_outlier |= new_outliers
        result = values.copy()
        result[ever_outlier] = np.nan
        result = result.interpolate(method='index').ffill().bfill()

    return result


@plot_function
def repeat(x: pd.Series, n: int = 1) -> pd.Series:
    """
    Repeats values for days where data is missing. For any date with missing data, the last recorded value is used.
    Optionally downsamples the result such that there are data points every n days.

    :param x: date-based timeseries
    :param n: desired frequency of output
    :return: a timeseries that has been forward-filled, and optionally downsampled

    **Usage**

    Fill missing values with last seen value e.g. to combine daily with weekly or monthly data.
    """
    if not 0 < n < 367:
        raise MqValueError('n must be between 0 and 367')
    if x.empty:
        return x
    index = pd.date_range(freq=f'{n}D', start=x.index[0], end=x.index[-1])
    return x.reindex(index, method='ffill')


def _interpolate_linear(x: pd.Series) -> pd.Series:
    if pd.api.types.is_numeric_dtype(x.index):
        return x.interpolate('index')
    stamps = x.index if isinstance(x.index, pd.DatetimeIndex) else pd.DatetimeIndex(pd.to_datetime(x.index))
    return pd.Series(x.set_axis(stamps).interpolate('time').to_numpy(), index=x.index)


@plot_function
def fill_missing(
    x: pd.Series, method: FillMethod = FillMethod.LINEAR, frequency: Optional[FillFrequency] = None
) -> pd.Series:
    """
    Fill gaps in a series

    :param x: timeseries
    :param method: how to fill a gap: step (previous value), linear (interpolate in time) or zero (default: linear)
    :param frequency: add the dates missing at this frequency before filling: day or weekday. By default only missing
        values on the existing dates are filled
    :return: series with its gaps filled

    **Usage**

    Fills missing values that lie between two valid observations. Values before the first or after the last valid
    observation stay missing, so the series is not extended. With a frequency, the series is first given every
    calendar day or every weekday between its first and last dates.

    **Examples**

    Interpolate the gaps left by aligning two series:

    >>> x = generate_series(100)
    >>> fill_missing(x)

    Weekly data on every weekday, interpolated in time:

    >>> fill_missing(weekly_series, FillMethod.LINEAR, FillFrequency.WEEKDAY)

    **See also**

    :func:`repeat` :func:`interpolate` :func:`filter_`
    """
    method = _enum_member(FillMethod, method)
    frequency = None if frequency is None else _enum_member(FillFrequency, frequency)
    if x.empty:
        return x.copy()
    if frequency is not None:
        stamps = x.index if isinstance(x.index, pd.DatetimeIndex) else pd.DatetimeIndex(pd.to_datetime(x.index))
        calendar = pd.date_range(stamps.min(), stamps.max(), freq='D' if frequency == FillFrequency.DAY else 'B')
        x = x.set_axis(stamps)
        x = x.reindex(x.index.union(calendar))

    if method == FillMethod.STEP:
        filled = x.ffill()
    elif method == FillMethod.ZERO:
        filled = x.fillna(0)
    else:
        filled = _interpolate_linear(x)
    inside = x.ffill().notna() & x.bfill().notna()
    return filled.where(inside, x)


@plot_function
def first(x: pd.Series) -> pd.Series:
    """
    First value of series

    :param x: time series
    :return: time series of first value

    **Usage**

    Return series with first value of `X` for all dates:

    :math:`R_t = X_0`

    where :math:`X_0` is the first value in the series

    **Examples**

    Last value of series:

    >>> series = generate_series(100)
    >>> returns = first(series)

    **See also**

    :func:`last`

    """
    return pd.Series(x.iloc[0], x.index)


@plot_function
def last(x: pd.Series) -> pd.Series:
    """
    Last value of series (as a series)

    :param x: time series
    :return: time series of last value

    **Usage**

    Return series with last value of `X` for all dates:

    :math:`R_t = X_T`

    where :math:`X_T` is the last value in the series

    **Examples**

    Last value of series:

    >>> series = generate_series(100)
    >>> returns = last(series)

    **See also**

    :func:`first`

    """
    return pd.Series(x.dropna().iloc[-1], x.index)


@plot_function
def last_value(x: pd.Series) -> Union[int, float]:
    """
    Last value of series (as a scalar)

    :param x: time series
    :return: last value

    **Usage**

    Return a scalar value :math:`X_T` where T is the last index value in the series.

    **Examples**

    Last value of series:

    >>> series = generate_series(100)
    >>> lv = last_value(series)

    **See also**

    :func:`last`

    """
    if x.empty:
        raise MqValueError("cannot get last value of an empty series")
    return x.dropna().iloc[-1]


@plot_function
def count(x: pd.Series) -> pd.Series:
    """
    Count observations in series

    :param x: time series
    :return: number of observations

    **Usage**

    Count the number of valid observations in a series:

    :math:`R_t = R_{t-1} + 1`

    if :math:`X_t` is not NaN, and

    :math:`R_t = R_{t-1} + 0`

    if :math:`X_t` is NaN

    **Examples**

    Count observations in series:

    >>> series = generate_series(100)
    >>> count = count(series)

    **See also**

    :func:`sum`

    """
    return x.rolling(x.size, 0).count()


@plot_function
def diff(x: pd.Series, obs: Union[Window, int, str] = 1) -> pd.Series:
    """
    Diff observations with given lag

    :param x: time series of prices
    :param obs: number of observations to lag or relative date e.g. 3d, 1w, 1m
    :return: date-based time series of return

    **Usage**

    Compute the difference in series values over a given lag:

    :math:`R_t = X_t - X_{t-obs}`

    where :math:`obs` is the number of observations to lag series in diff function

    **Examples**

    Diff prices levels:

    >>> series = generate_series(100)
    >>> returns = diff(series)

    **See also**

    :func:`lag`

    """
    ret_series = x - lag(x, obs, LagMode.TRUNCATE)

    return ret_series


@plot_function
def compare(
    x: Union[pd.Series, Real], y: Union[pd.Series, Real], method: Interpolate = Interpolate.STEP
) -> Union[pd.Series, Real]:
    """
    Compare two series or scalars against each other

    :param x: timeseries or scalar
    :param y: timeseries or scalar
    :param method: interpolation method (default: step). Only used when both x and y are timeseries
    :return: binary timeseries with the result of x relation y or the comparison of the given real numbers

    **Usage**

    Compare two series or scalar variables applying the given interpolation method in case indices of :math:`x`
    and :math:`y` differ. Returns a signal with values of 1, 0, or -1.

    If :math:`X_t > Y_t`, then :math:`R_t = 1`.
    If :math:`X_t = Y_t`, then :math:`R_t = 0`.
    If :math:`X_t < Y_t`, then :math:`R_t = -1`.

    Alignment operators:

    =========   ========================================================================
    Method      Behavior
    =========   ========================================================================
    intersect   Resultant series only has values on the intersection of dates.
                Values for dates present in only one series will be ignored
    nan         Resultant series has values on the union of dates in both series. Values
                for dates only available in one series will be treated as nan in the
                other series, and therefore in the resultant series
    zero        Resultant series has values on the union of dates in both series. Values
                for dates only available in one series will be treated as zero in the
                other series
    step        Resultant series has values on the union of dates in both series. Values
                for dates only available in one series will be interpolated via step
                function in the other series
    time        Resultant series have values on the union of dates / times. Missing
                values surrounded by valid values will be interpolated given length of
                interval. Input series must use DateTimeIndex.
    =========   ========================================================================
    """
    x, y = align(x, y, method)

    return (x > y) * 1.0 + (x < y) * -1.0


class LagMode(Enum):
    TRUNCATE = "truncate"
    EXTEND = "extend"


class SignDirection(str, Enum):
    POSITIVE = "positive"
    NEGATIVE = "negative"


@plot_function
def lag(x: pd.Series, obs: Union[Window, int, str] = 1, mode: LagMode = LagMode.EXTEND) -> pd.Series:
    """
    Lag timeseries by a number of observations or a relative date.

    :param x: timeseries of prices
    :param obs: non-zero integer (number of observations) or relative date e.g. "-90d", "1d", "1m", "1y"
    :param mode: whether to extend series index (into the future)
    :return: date-based time series of return

    **Usage**

    Shift the series backwards by a specified number of observations:

    :math:`R_t =  X_{t-obs}`

    where :math:`obs` is the number of observations to lag series

    **Examples**

    Lag series by 2 observations:

    >>> prices = generate_series(100)
    >>> lagged = lag(prices, 2)

    Lag series by 1 year:

    >>> prices = generate_series(100)
    >>> lagged = lag(prices, '1y')

    **See also**

    :func:`diff`
    """
    if isinstance(obs, str):
        # Check for business day pattern and raise an error
        if re.search('[bB]', obs):
            raise MqValueError(
                f"Business day offset '{obs}' is not supported. "
                "If your dataset is indexed on business days, use an integer offset instead (e.g., 1, 2, -1)."
            )

        end = pd.Timestamp(x.index[-1])
        y = x.copy()  # avoid mutating the provided series

        match = re.fullmatch('(\\d+)y', obs)
        if match:
            y.index += pd.DateOffset(years=int(match.group(1)))
            y = y.groupby(y.index).first()
            if hasattr(y.index, 'as_unit'):
                y.index = y.index.as_unit('ns')
        else:
            _idx = pd.DatetimeIndex([(i + pd.DateOffset(relative_date_add(obs))).date() for i in y.index])
            y.index = _idx.as_unit('ns') if hasattr(_idx, 'as_unit') else _idx

        if mode == LagMode.EXTEND:
            return y
        return y[:end]

    obs = getattr(obs, 'w', obs)
    # Determine how we want to handle observations prior to start date
    if mode == LagMode.EXTEND:
        if x.empty:
            return x
        if x.index.resolution != 'day':
            raise MqValueError(f'unable to extend index with resolution {x.index.resolution}')
        kwargs = {'periods': abs(obs) + 1, 'freq': 'D'}
        if obs > 0:
            kwargs['start'] = x.index[-1]
        else:
            kwargs['end'] = x.index[0]
        x = x.reindex(x.index.union(pd.date_range(**kwargs)))
        if hasattr(x.index, 'as_unit'):
            x.index = x.index.as_unit('ns')
    return x.shift(obs)


@plot_function
def consecutive(x: pd.Series, direction: SignDirection = SignDirection.POSITIVE) -> pd.Series:
    """
    Count the number of consecutive points that are positive or negative.

    :param x: timeseries
    :param direction: whether to count consecutive positive or negative values
        (default: positive)
    :return: timeseries where each point shows the running count of consecutive
        values matching the chosen direction; resets to 0 when the condition breaks

    **Usage**

    For each date, count how many consecutive prior values (including the current one)
    satisfy the sign condition. The counter resets to 0 whenever the condition is not met.

    When ``direction`` is ``positive``, a point is counted when :math:`X_t > 0`.
    When ``direction`` is ``negative``, a point is counted when :math:`X_t < 0`.

    **Examples**

    Count consecutive positive values:

    >>> series = generate_series(100)
    >>> pos_run = consecutive(series, SignDirection.POSITIVE)

    Count consecutive negative values:

    >>> series = generate_series(100)
    >>> neg_run = consecutive(series, SignDirection.NEGATIVE)

    **See also**

    :func:`count`
    """
    if x.empty:
        return x.copy()

    if direction == SignDirection.POSITIVE:
        condition = x > 0
    else:
        condition = x < 0

    # Build a running count that resets to 0 when the condition is False.
    # groupby on the cumulative sum of ~condition creates groups of consecutive True runs.
    groups = (~condition).cumsum()
    result = condition.groupby(groups).cumsum().astype(int)

    return pd.Series(result, index=x.index)
