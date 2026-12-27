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
# Portions copyright Raj Odedra. Licensed under Apache 2.0 license
#
# Chart Service will attempt to make public functions (not prefixed with _) from this module available. Such functions
# should be fully documented: docstrings should describe parameters and the return value, and provide a 1-line
# description. Type annotations should be provided for parameters.
import datetime as dt
import math
from enum import Enum, IntEnum
from typing import Optional, Union

import numpy as np
import pandas as pd

from gs_quant.api.gs.data import GsDataApi, QueryType
from gs_quant.common import Currency
from gs_quant.markets.securities import Asset

from ..data import DataContext
from ..datetime import DayCountConvention, day_count_fraction
from ..errors import MqTypeError, MqValueError
from .analysis import LagMode, lag
from .datetime import _within, align, interpolate
from .helper import (
    CurveType,
    Interpolate,
    Returns,
    SeriesType,
    Window,
    apply_ramp,
    normalize_window,
    plot_function,
    plot_session_function,
)
from .statistics import MeanType, mean, product, std, sum_

"""
Econometrics timeseries library is for standard economic and time series analytics operations, including returns,
diffs, lags, volatilities and other numerical operations which are generally finance-oriented
"""


class AnnualizationFactor(IntEnum):
    DAILY = 252
    WEEKLY = 52
    SEMI_MONTHLY = 26
    MONTHLY = 12
    QUARTERLY = 4
    ANNUALLY = 1


class AnnualizeMode(Enum):
    """Scaling applied by :func:`annualize`."""

    VOLATILITY = 'volatility'
    RETURN = 'return'


class SharpeAssets(Enum):
    USD = 'MAP35DA6K5B1YXGX'
    AUD = 'MAFRZWJ790MQY0EW'
    CHF = 'MAS0NN4ZX7NYXB36'
    EUR = 'MA95W0N1214395N8'
    GBP = 'MA41ZEFTWR8Q7HBM'
    JPY = 'MA8GXV3SJ0TXH1JV'
    SEK = 'MAGNZZY0GJ4TATNG'


def excess_returns_pure(price_series: pd.Series, spot_curve: pd.Series) -> pd.Series:
    curve, bench_curve = align(price_series, spot_curve, Interpolate.INTERSECT)

    e_returns = [curve.iloc[0]]
    for i in range(1, len(curve)):
        multiplier = 1 + curve.iloc[i] / curve.iloc[i - 1] - bench_curve.iloc[i] / bench_curve.iloc[i - 1]
        e_returns.append(e_returns[-1] * multiplier)
    return pd.Series(e_returns, index=curve.index)


def excess_returns(
    price_series: pd.Series,
    benchmark_or_rate: Union[Asset, Currency, float],
    *,
    day_count_convention=DayCountConvention.ACTUAL_360,
) -> pd.Series:
    if isinstance(benchmark_or_rate, float):
        er = [price_series.iloc[0]]
        for j in range(1, len(price_series)):
            fraction = day_count_fraction(price_series.index[j - 1], price_series.index[j], day_count_convention)
            er.append(er[-1] + price_series.iloc[j] - price_series.iloc[j - 1] * (1 + benchmark_or_rate * fraction))
        return pd.Series(er, index=price_series.index)

    if isinstance(benchmark_or_rate, Currency):
        try:
            marquee_id = SharpeAssets[benchmark_or_rate.value].value
        except KeyError:
            raise MqValueError(f"unsupported currency {benchmark_or_rate}")
    else:
        marquee_id = benchmark_or_rate.get_marquee_id()

    with DataContext(price_series.index[0], price_series.index[-1]):
        q = GsDataApi.build_market_data_query([marquee_id], QueryType.SPOT)
        df = GsDataApi.get_market_data(q)
    if df.empty:
        raise MqValueError(f'could not retrieve risk-free rate {marquee_id}')
    df = df[~df.index.duplicated(keep='first')]  # handle bad data (duplicate rows)

    return excess_returns_pure(price_series, df['spot'])


def _annualized_return(
    levels: pd.Series, rolling: Union[int, pd.DateOffset], interpolation_method: Interpolate = Interpolate.NAN
) -> pd.Series:
    if isinstance(rolling, pd.DateOffset):
        starting = [tstamp - rolling for tstamp in levels.index]
        levels = interpolate(levels, method=interpolation_method)
        points = list(
            map(
                lambda d, v, i: pow(v / levels.get(i, np.nan), 365.25 / (d - i).days) - 1,
                levels.index[1:],
                levels.values[1:],
                starting[1:],
            )
        )
    else:
        if interpolation_method is not Interpolate.NAN:
            raise MqValueError(
                f'If w is not a relative date, method must be nan. You specified method: {interpolation_method.value}.'
            )
        starting = [0] * rolling
        starting.extend([a for a in range(1, len(levels) - rolling + 1)])
        points = list(
            map(
                lambda d, v, i: pow(v / levels.iloc[i], 365.25 / (d - levels.index[i]).days) - 1,
                levels.index[1:],
                levels.values[1:],
                starting[1:],
            )
        )
    points.insert(0, 0)
    return pd.Series(points, index=levels.index)


def get_ratio_pure(
    er: pd.Series, w: Union[Window, int, str], interpolation_method: Interpolate = Interpolate.NAN
) -> pd.Series:
    w = normalize_window(er, w or None)  # continue to support 0 as an input for window
    ann_return = _annualized_return(er, w.w, interpolation_method=interpolation_method)
    long_enough = (er.index[-1] - w.w) >= er.index[0] if isinstance(w.w, pd.DateOffset) else w.w < len(er)
    ann_vol = volatility(er, w).iloc[1:] if long_enough else volatility(er)
    result = ann_return / ann_vol * 100
    return apply_ramp(result, w)


def _get_ratio(
    input_series: pd.Series,
    benchmark_or_rate: Union[Asset, float, str],
    w: Union[Window, int, str],
    *,
    day_count_convention: DayCountConvention,
    curve_type: CurveType = CurveType.PRICES,
    interpolation_method: Interpolate = Interpolate.NAN,
) -> pd.Series:
    if curve_type == CurveType.PRICES:
        er = excess_returns(input_series, benchmark_or_rate, day_count_convention=day_count_convention)
    else:
        assert curve_type == CurveType.EXCESS_RETURNS
        er = input_series

    return get_ratio_pure(er, w, interpolation_method)


class RiskFreeRateCurrency(Enum):
    USD = "USD"
    AUD = "AUD"
    CHF = "CHF"
    EUR = "EUR"
    GBP = "GBP"
    JPY = "JPY"
    SEK = "SEK"
    _USD = "usd"
    _AUD = "aud"
    _CHF = "chf"
    _EUR = "eur"
    _GBP = "gbp"
    _JPY = "jpy"
    _SEK = "sek"


@plot_session_function
def excess_returns_(price_series: pd.Series, currency: RiskFreeRateCurrency = RiskFreeRateCurrency.USD) -> pd.Series:
    """
    Calculate excess returns

    :param price_series: price series
    :param currency: currency for risk-free rate, defaults to USD
    :return: excess returns

    **Usage**

    Given a price series P and risk-free rate R, excess returns E are defined as:

    :math:`E_t = E_{t-1} + P_t - P_{t-1} * (1 + R * (D_t - D_{t-1}) / 360)`

    The `Actual/360 <https://en.wikipedia.org/wiki/Day_count_convention#Actual/360>`_ day count convention is used.

    **Examples**

    Get excess returns from a price series.

    >>> er = excess_returns(generate_series(100), USD)
    """
    return excess_returns(price_series, Currency(currency.value), day_count_convention=DayCountConvention.ACTUAL_360)


@plot_session_function
def sharpe_ratio(
    series: pd.Series,
    currency: RiskFreeRateCurrency = RiskFreeRateCurrency.USD,
    w: Union[Window, int, str] = None,
    curve_type: CurveType = CurveType.PRICES,
    method: Interpolate = Interpolate.NAN,
) -> pd.Series:
    """
    Calculate Sharpe ratio

    :param series: series of prices or excess returns for an asset
    :param currency: currency for risk-free rate, defaults to USD
    :param w: Window or int: size of window and ramp up to use. e.g. Window(22, 10) where 22 is the window size
              and 10 the ramp up value.  If w is a string, it should be a relative date like '1m', '1d', etc.
              Window size defaults to length of series.
    :param curve_type: whether input series is of prices or excess returns, defaults to prices
    :param method: interpolation method (default: nan). Used to calculate returns on dates without data (i.e. weekends)
              when window is a relative date. Defaults to no interpolation.
    :return: Sharpe ratio

    **Usage**

    Given a price series P, risk-free rate R, and window of size w returns the rolling
    `Sharpe ratio <https://en.wikipedia.org/wiki/Sharpe_ratio>`_ S:

    :math:`S_t = \\frac{(E_t / E_{t-w+1})^{365.25 / (D_t - D_{t-w})}-1}{volatility(E, w)_t}`

    Excess returns E are defined as:

    :math:`E_t = E_{t-1} + P_t - P_{t-1} * (1 + R * (D_t - D_{t-1}) / 360)`

    where D is the date for a data point. The
    `Actual/360 <https://en.wikipedia.org/wiki/Day_count_convention#Actual/360>`_ day count convention is used.

    **Examples**

    Get rolling sharpe ratio of a price series (with window of 22).

    >>> sr = sharpe_ratio(generate_series(365, END_TODAY), USD, 22, PRICES)

    **See also**

    :func:`volatility`
    """
    return _get_ratio(
        series,
        Currency(currency.value),
        w,
        day_count_convention=DayCountConvention.ACTUAL_360,
        curve_type=curve_type,
        interpolation_method=method,
    )


_PERIOD_TO_DATE_FREQUENCIES = {'ytd': 'Y', 'qtd': 'Q'}


def _previous_period_close(series: pd.Series, freq: str) -> pd.Series:
    index = pd.DatetimeIndex(series.index)
    periods = index.to_period(freq)
    closes = series.groupby(periods).last().shift(1)
    return pd.Series(closes.reindex(periods).values, index=index)


def lookback_start(obs: Union[Window, int, str], start: dt.date) -> Optional[dt.date]:
    """
    Earliest date returns needs data from for a ytd / qtd lookback to be populated from a start date

    :param obs: lookback as passed to returns
    :param start: first date the returns are required for
    :return: last day of the calendar year / quarter before the one containing start for ytd / qtd, None for any
             other lookback

    **Examples**

    >>> lookback_start('ytd', dt.date(2026, 10, 1))
    datetime.date(2025, 12, 31)

    **See also**

    :func:`returns`
    """
    obs = getattr(obs, 'w', obs)
    freq = _PERIOD_TO_DATE_FREQUENCIES.get(obs.lower()) if isinstance(obs, str) else None
    if freq is None:
        return None
    period_start = pd.Timestamp(start).tz_localize(None).to_period(freq).start_time
    return (period_start - pd.Timedelta(days=1)).date()


@plot_function
def returns(series: pd.Series, obs: Union[Window, int, str] = 1, type: Returns = Returns.SIMPLE) -> pd.Series:
    """
    Calculate returns from price series

    :param series: time series of prices
    :param obs: number of observations or relative date e.g. 3d, 1w, 1m ( relative date should be of pattern \d+[dmywDMYW] ),
                or ytd / qtd for returns since the close of the previous calendar year / quarter.
    :param type: returns type: simple, logarithmic or absolute
    :return: date-based time series of return

    **Usage**

    Compute returns series from price levels, based on the value of *type*:

    ===========   =============================
    Type          Description
    ===========   =============================
    simple        Simple arithmetic returns
    logarithmic   Logarithmic returns
    absolute      Absolute returns
    ===========   =============================

    *Simple*

    Simple geometric change in asset prices, which can be aggregated across assets

    :math:`Y_t = \\frac{X_t}{X_{t-obs}} - 1`

    where :math:`X_t` is the asset price at time :math:`t`

    *Logarithmic*

    Natural logarithm of asset price changes, which can be aggregated through time

    :math:`Y_t = log(X_t) - log(X_{t-obs})`

    where :math:`X_t` is the asset price at time :math:`t`

    *Absolute*

    Absolute change in asset prices

    :math:`Y_t = X_t - X_{t-obs}`

    where :math:`X_t` is the asset price at time :math:`t`

    **Examples**

    Generate price series and take compute returns

    >>> prices = generate_series(100)
    >>> returns = returns(prices)

    Compute year-to-date returns, relative to the last price of the previous year

    >>> ytd_returns = returns(prices, 'ytd')

    **See also**

    :func:`prices`
    """

    if series.size < 1:
        return series

    if isinstance(obs, str) and obs.lower() in _PERIOD_TO_DATE_FREQUENCIES:
        shifted_series = _previous_period_close(series, _PERIOD_TO_DATE_FREQUENCIES[obs.lower()])
    else:
        shifted_series = lag(series, obs, LagMode.TRUNCATE)

    if isinstance(obs, str) and not isinstance(series.index, pd.DatetimeIndex):
        series = series.copy()
        series.index = pd.DatetimeIndex(series.index)

    if type == Returns.SIMPLE:
        ret_series = series / shifted_series - 1
    elif type == Returns.LOGARITHMIC:
        ret_series = series.apply(math.log) - shifted_series.apply(math.log)
    elif type == Returns.ABSOLUTE:
        ret_series = series - shifted_series
    else:
        raise MqValueError('Unknown returns type (use simple / logarithmic / absolute)')

    return ret_series


@plot_function
def prices(series: pd.Series, initial: int = 1, type: Returns = Returns.SIMPLE) -> pd.Series:
    """
    Calculate price levels from returns series

    :param series: time series of returns
    :param initial: initial price level
    :param type: returns type: simple, logarithmic or absolute
    :return: date-based time series of prices

    **Usage**

    Compute price levels from returns series, based on the value of *type*:

    ===========   =============================
    Type          Description
    ===========   =============================
    simple        Simple arithmetic returns
    logarithmic   Logarithmic returns
    absolute      Absolute returns
    ===========   =============================

    *Simple*

    Compute asset price series from simple returns:

    :math:`Y_t = (1 + X_t) Y_{t-1}`

    where :math:`X_t` is the return at time :math:`t` and :math:`Y_0 = initial`

    *Logarithmic*

    Compute asset price series from logarithmic returns:

    :math:`Y_t = e^{X_t} Y_{t-1}`

    where :math:`X_t` is the return at time :math:`t` and :math:`Y_0 = initial`

    *Absolute*

    Compute asset price series from absolute returns:

    :math:`Y_t = X_t + Y_{t-1}`

    where :math:`X_t` is the return at time :math:`t` and :math:`Y_0 = initial`

    **Examples**

    Generate price series and take compute returns

    >>> series = generate_series(100)
    >>> returns = prices(returns(series))

    **See also**

    :func:`returns` :func:`product` :func:`exp`
    """

    if series.size < 1:
        return series

    if type == Returns.SIMPLE:
        return product(1 + series) * initial
    elif type == Returns.LOGARITHMIC:
        return product(series.apply(math.exp)) * initial
    elif type == Returns.ABSOLUTE:
        return sum_(series) + initial
    else:
        raise MqValueError('Unknown returns type (use simple / Logarithmic / absolute)')


@plot_function
def index(x: pd.Series, initial: int = 1, date: Union[dt.date, str, None] = None) -> pd.Series:
    """
    Geometric series normalization

    :param x: time series
    :param initial: initial value
    :param date: date on which the normalized series equals the initial value, or a relative date such as "-1y".
        Defaults to the first date of the series
    :return: normalized time series

    **Usage**

    Divides every value in x by the value of x on the given date, by default its first value:

    :math:`Y_t = initial * X_t / X_{date}`

    If x has no value on the date, the last valid value before it is used, or the first valid value if the series
    starts after the date.

    **Examples**

    Normalize series to 1:

    >>> series = generate_series(100)
    >>> returns = index(series)

    Rebase series to 100 at the start of 2024:

    >>> index(series, 100, dt.date(2024, 1, 1))

    **See also**

    :func:`returns`

    """
    valid = x.dropna()
    if valid.empty:
        return pd.Series(dtype=float)
    on_or_before = valid.iloc[:0] if date is None else valid.loc[_within(valid, None, date)]
    base = valid.iloc[0] if on_or_before.empty else on_or_before.iloc[-1]
    if not base:
        raise MqValueError('Divide by zero error. Ensure that the value used by index(...) to normalize is non-zero')
    return initial * x / base


@plot_function
def change(x: pd.Series) -> pd.Series:
    """
    Arithmetic series normalization

    :param x: time series
    :return: normalized time series

    **Usage**

    Compute difference of every value from the initial value of x:

    :math:`Y_t = X_t - X_0`

    where :math:`X_0` is the first value in the series

    **Examples**

    Change in level from initial value:

    >>> series = generate_series(100)
    >>> returns = change(series)

    **See also**

    :func:`index`

    """
    return x - x.iloc[0]


def _get_annualization_factor(x):
    prev_idx = x.index[0]
    distances = []

    for idx, value in x.iloc[1:].items():
        d = (idx - prev_idx).days
        if d == 0:
            raise MqValueError('multiple data points on same date')
        distances.append(d)
        prev_idx = idx

    average_distance = np.average(distances)
    if average_distance < 2.1:
        factor = AnnualizationFactor.DAILY
    elif 6 <= average_distance < 8:
        factor = AnnualizationFactor.WEEKLY
    elif 14 <= average_distance < 17:
        factor = AnnualizationFactor.SEMI_MONTHLY
    elif 25 <= average_distance < 35:
        factor = AnnualizationFactor.MONTHLY
    elif 85 <= average_distance < 97:
        factor = AnnualizationFactor.QUARTERLY
    elif 360 <= average_distance < 386:
        factor = AnnualizationFactor.ANNUALLY
    else:
        raise MqValueError('Cannot infer annualization factor, average distance: ' + str(average_distance))
    return factor


@plot_function
def annualize(x: pd.Series, mode: AnnualizeMode = AnnualizeMode.VOLATILITY) -> pd.Series:
    """
    Annualize series based on sample observation frequency

    :param x: time series to annualize
    :param mode: volatility scales by the square root of the annualization factor; return scales by the factor itself
    :return: date-based time series of annualized values

    **Usage**

    Based on the number of days between observations, determines an annualization factor and scales the series.
    ``AnnualizeMode.VOLATILITY`` is the default and is the scaling for a volatility or standard deviation.
    ``AnnualizeMode.RETURN`` annualizes a mean return by the factor itself.

    =========   =============================
    Mode        Scaling
    =========   =============================
    volatility  :math:`Y_t = X_t * \\sqrt{F}`
    return      :math:`Y_t = X_t * F`
    =========   =============================

    Annualization factors as follows, based on period implied by observations:

    =========   =============================
    Period      Annualization Factor (F)
    =========   =============================
    Daily       :math:`252`
    Weekly      :math:`52`
    Bi-Weekly   :math:`26`
    Monthly     :math:`12`
    Quarterly   :math:`4`
    Annually    :math:`1`
    =========   =============================

    **Examples**

    Annualize the standard deviation of a daily return series:

    >>> prices = generate_series(100)
    >>> ann = annualize(std(returns(prices)))

    Annualize a mean return:

    >>> ann_return = annualize(returns(prices), AnnualizeMode.RETURN)

    **See also**

    :func:`std` :func:`volatility` :func:`returns`
    """

    factor: int = _get_annualization_factor(x)
    if mode == AnnualizeMode.VOLATILITY:
        return x * math.sqrt(factor)
    if mode == AnnualizeMode.RETURN:
        return x * int(factor)
    raise MqValueError('Unknown annualize mode (use volatility / return)')


@plot_function
def volatility(
    x: pd.Series,
    w: Union[Window, int, str] = Window(None, 0),
    returns_type: Optional[Returns] = Returns.SIMPLE,
    annualization_factor: Optional[int] = None,
    assume_zero_mean: bool = False,
) -> pd.Series:
    """
    Realized volatility of price or return series

    :param x: time series of prices or returns (see returns_type parameter)
    :param w: Window or int: size of window and ramp up to use. e.g. Window(22, 10) where 22 is the window size
              and 10 the ramp up value.  If w is a string, it should be a relative date like '1m', '1d', etc.
              Window size defaults to length of series.
    :param returns_type: returns type: simple, logarithmic or absolute. If None, x is assumed to be a returns series.
    :param annualization_factor: Annualization factor for volatility scaling. If None (default),
                             auto-detects based on data frequency (252 for daily, 52 for weekly, etc.).
    :param assume_zero_mean: if True, assumes zero mean for returns (uses population formula with N denominator).
                            if False (default), uses sample statistics (N-1 denominator).
    :return: date-based time series of annualized volatility (in percent)

    **Usage**

    Calculate rolling annualized realized volatility of a price series over a given window. Annual volatility of 20% is
    returned as 20.0:

    **Standard volatility (assume_zero_mean=False, default):**

    :math:`Y_t = \\sqrt{\\frac{1}{N-1} \\sum_{i=t-w+1}^t (R_t - \\overline{R_t})^2} * \\sqrt{252} * 100`

    where N is the number of observations in each rolling window :math:`w`, :math:`R_t` is the return on time
    :math:`t` based on *returns_type*

    **Zero-mean volatility (assume_zero_mean=True):**

    Uses root-mean-square (RMS) with population formula:

    :math:`Y_t = \\sqrt{\\frac{1}{N} \\sum_{i=t-w+1}^t R_i^2} \\times \\sqrt{252} \\times 100`

    This assumes $$\\overline{R} = 0$$ and uses $$N$$ (not $$N-1$$) in the denominator. This is the standard
    convention for:

    - Correlation swap volatility calculations (to match zero-mean covariance)
    - Variance swap realized volatility
    - Pre-demeaned returns or zero-drift processes

    **Returns types:**

    ===========   =======================================================
    Type          Description
    ===========   =======================================================
    simple        Simple geometric change in asset prices:
                  :math:`R_t = \\frac{X_t}{X_{t-1}} - 1`
                  where :math:`X_t` is the asset price at time :math:`t`
    logarithmic   Natural logarithm of asset price changes:
                  :math:`R_t = log(X_t) - log(X_{t-1})`
                  where :math:`X_t` is the asset price at time :math:`t`
    absolute      Absolute change in asset prices:
                  :math:`Y_t = X_t - X_{t-obs}`
                  where :math:`X_t` is the asset price at time :math:`t`
    NULL          Input x is already a returns series; no conversion
                  is performed
    ===========   =======================================================

    and :math:`\\overline{R_t}` is the mean value over the same window:

    :math:`\\overline{R_t} = \\frac{\\sum_{i=t-w+1}^{t} R_t}{N}`

    If window is not provided, computes realized volatility over the full series.

    **Annualization:**

    If `annualization_factor` is None, the factor is auto-detected based on average time between observations:

    ==================  =============================
    Data Frequency      Annualization Factor (F)
    ==================  =============================
    Daily               $$252$$
    Weekly              $$52$$
    Semi-Monthly        $$26$$
    Monthly             $$12$$
    Quarterly           $$4$$
    Annually            $$1$$
    ==================  =============================

    **Examples**

    Compute rolling :math:`1` month (:math:`22` business day) annualized volatility of price series

    >>> series = generate_series(100)
    >>> vol_series = volatility(series, 22)
    >>> vol_series = volatility(series, Window(22, 30))

    Compute volatility with logarithmic returns:

    >>> vol_log = volatility(series, 22, returns_type=Returns.LOGARITHMIC)

    Compute volatility from a returns series directly:

    >>> returns_series = returns(series, Returns.SIMPLE)
    >>> vol_from_returns = volatility(returns_series, 22, returns_type=None)

    Compute zero-mean volatility:

    >>> vol_zero_mean = volatility(series, 22, assume_zero_mean=True)

    Compute FX volatility with 365-day annualization:

    >>> vol_fx = volatility(fx_series, 22, annualization_factor=365)

    **See also**

    :func:`std` :func:`annualize` :func:`returns` :func:`mean` :func:`corr_swap_correlation`

    """
    w = normalize_window(x, w)

    if x.size < 1:
        return x

    ret = returns(x, type=returns_type) if returns_type is not None else x
    window = Window(w.w, 0)
    vol = mean(ret, window, MeanType.QUADRATIC) if assume_zero_mean else std(ret, window)

    annualized_vol = vol * math.sqrt(annualization_factor) if annualization_factor is not None else annualize(vol)

    return apply_ramp(annualized_vol.mul(100), w)


@plot_function
def vol_swap_volatility(
    prices: pd.Series, n_days: Union[int, Window] = None, annualization_factor: int = 252, assume_zero_mean: bool = True
) -> pd.Series:
    """
    Rolling volatility of a price series for volatility swap pricing

    :param prices: price series
    :param n_days: number of price days in the rolling window. Defaults to length of series if not provided.
    :param annualization_factor: number of periods per year for annualization. Default is 252
    :param assume_zero_mean: if False, uses sample mean in volatility calculation (standard volatility).
                             if True (default), assumes zero mean for returns (volatility swap convention)
    :return: date-based time series of annualized volatility in percentage terms

    **Usage**

    Calculate rolling realized volatility, :math:`\\sigma_t` of a price series over a given window
    using logarithmic returns.

    **When assume_zero_mean=True (default):**

    Computes zero-mean volatility (volatility swap convention):

    :math:`\\sigma_t = \\sqrt{AF \\times \\frac{1}{N}\\sum_{i=1}^{N} R_i^2}`

    where :math:`AF` is the annualization factor (default 252), :math:`N` is the number of returns
    (n_days - 1), and :math:`R_i` are the logarithmic returns:

    :math:`R_i = \\ln\\left(\\frac{P_i}{P_{i-1}}\\right)`

    This assumes :math:`\\overline{R} = 0`, which is the standard convention for volatility swap
    payoff calculations. The divisor is :math:`N` (not :math:`N-1`).

    **When assume_zero_mean=False:**

    Computes standard sample volatility:

    :math:`\\sigma_t = \\sqrt{AF \\times \\frac{1}{N-1}\\sum_{i=1}^{N} (R_i - \\overline{R})^2}`

    where :math:`\\overline{R}` is the sample mean over the window, and the divisor is :math:`N-1`
    (Bessel's correction for unbiased estimation).

    **Examples**

    Compute rolling 22 price day (21 return) volatility swap volatility:

    >>> series = generate_series(100)
    >>> vol_swap = vol_swap_volatility(series, n_days=22)

    Compute with 365-day annualization instead of default 252:

    >>> vol_252 = vol_swap_volatility(series, n_days=22, annualization_factor=365)

    Compute volatility over the full series:

    >>> full_vol = vol_swap_volatility(series)  # n_days defaults to series length

    **See also**

    :func:`volatility` :func:`returns`

    """
    if n_days is None:
        n_days = len(prices)
    if isinstance(n_days, Window):
        if n_days.r != n_days.w - 1:
            raise MqTypeError('Ramp-up must be the size of the window minus 1, e.g. Window(4, 3).')
        window = n_days
    else:
        window = Window(n_days, n_days - 1)
    return volatility(prices, window, Returns.LOGARITHMIC, annualization_factor, assume_zero_mean)


def _paired_returns(
    x: pd.Series, y: pd.Series, given_prices: bool, returns_types: tuple = (Returns.SIMPLE, Returns.SIMPLE)
) -> pd.DataFrame:
    x = x[~x.index.duplicated(keep='first')]
    y = y[~y.index.duplicated(keep='first')]
    paired = pd.concat({'x': x, 'y': y}, axis=1, join='inner')
    if not given_prices:
        return paired.where(paired.notna().all(axis=1))
    paired = paired.dropna()
    return pd.DataFrame(
        {'x': returns(paired['x'], type=returns_types[0]), 'y': returns(paired['y'], type=returns_types[1])}
    )


class _TrailingOffsetWindow(pd.api.indexers.BaseIndexer):
    def get_window_bounds(self, num_values=0, min_periods=None, center=None, closed=None, step=None):
        start = self.dates.searchsorted(self.dates - self.offset, side='right')
        return start.astype(np.int64), np.arange(1, num_values + 1, dtype=np.int64)


def _rolling(x: pd.Series, w: Window):
    if isinstance(w.w, pd.DateOffset):
        return x.rolling(_TrailingOffsetWindow(dates=pd.DatetimeIndex(x.index), offset=w.w), min_periods=0)
    return x.rolling(w.w, min_periods=0)


def _is_constant_in_window(x: pd.Series, w: Window) -> pd.Series:
    return _rolling(x, w).max() == _rolling(x, w).min()


def _blank_ramp(x: pd.Series, w: Window) -> pd.Series:
    if not isinstance(w.r, pd.DateOffset):
        return x.where(np.arange(len(x)) >= w.r)
    if x.empty:
        return x
    cutoff = x.index[0] + w.r
    return x.where(x.index >= (cutoff if isinstance(x.index, pd.DatetimeIndex) else cutoff.date()))


@plot_function
def correlation(
    x: pd.Series,
    y: pd.Series,
    w: Union[Window, int, str] = Window(None, 0),
    type_: SeriesType = SeriesType.PRICES,
    returns_type: Returns = Returns.SIMPLE,
    assume_zero_mean: bool = False,
) -> pd.Series:
    """
    Rolling correlation of two price series

    :param x: price series
    :param y: price series
    :param w: Window, int, or str: size of window and ramp up to use. e.g. Window(22, 10) where 22 is the window size
              and 10 the ramp up value. If w is a string, it should be a relative date like '1m', '1d', etc.
              Window size defaults to length of series.
    :param type_: type of both input series: prices or returns
    :param returns_type: Method to calculate returns when type_ is PRICES, simple, logarithmic or absolute. You can
                        also pass two methods to calculate returns for x and y respectively.
    :param assume_zero_mean: if False (default), uses sample mean in correlation calculation
                            (standard Pearson correlation).
                             if True, assumes zero mean for returns (correlation swap convention)
    :return: date-based time series of correlation

    **Usage**

    Calculate rolling `realized correlation <https://en.wikipedia.org/wiki/Correlation_and_dependence>`_,
    :math:`\\rho_t` of two price series over a given window:

    :math:`\\rho_t =
    \\frac{\\sum_{i=t-w+1}^t (R_i - \\overline{R_t})(S_i - \\overline{S_t})}{(N-1)\\sigma R_t\\sigma S_t}`

    where N is the number of observations in each rolling window, :math:`w`, and :math:`R_i` and :math:`S_i` are the
    returns of each series on date :math:`i`

    If prices are provided then returns are calculated based on the returns_type e.g. for simple returns:

    :math:`R_i = \\frac{X_i}{X_{i-1}} - 1` and :math:`S_i = \\frac{Y_i}{Y_{i-1}} - 1`

    If returns are provided:

    :math:`R_i = X_i` and :math:`S_i = Y_i`

    Both series are first aligned on the dates on which each has a value, so :math:`i-1` is the previous such date
    and :math:`R_i` and :math:`S_i` always cover the same period.

    :math:`\\overline{R_t}`, :math:`\\overline{S_t}` are the mean values, and :math:`\\sigma R_{t}` and
    :math:`\\sigma S_{t}` are the sample standard deviations, of  series
    :math:`R_i` and :math:`S_i` over the same window. Correlation is NaN for a window in which either series is
    constant.

    If assume_zero_mean is True, the means are taken to be zero:

    :math:`\\rho_t = \\frac{\\sum_{i=t-w+1}^t R_i S_i}{\\sqrt{\\sum_{i=t-w+1}^t R_i^2 \\sum_{i=t-w+1}^t S_i^2}}`

    If window is not provided, computes realized correlation over all observations up to each date

    **Examples**

    Compute rolling :math:`1` month (:math:`22` business day) correlation of price series

    >>> series1 = generate_series(100)
    >>> series2 = generate_series(100)
    >>> corr = correlation(series1, series2, 22)

    **See also**

    :func:`std` :func:`returns`

    """
    w = normalize_window(x, w)

    if x.size < 1:
        return x

    given_prices = type_ == SeriesType.PRICES
    returns_types = (returns_type, returns_type)
    if given_prices and isinstance(returns_type, (tuple, list)):
        if len(returns_type) != 2:
            raise MqValueError('Expected a list of length 2 for "returns_type"')
        if not all(isinstance(r, Returns) for r in returns_type):
            raise MqTypeError('Expected a list of Returns for "returns_type"')
        returns_types = tuple(returns_type)

    paired = _paired_returns(x, y, given_prices, returns_types)
    ret_x, ret_y = paired['x'], paired['y']

    if assume_zero_mean:
        corr = _rolling(ret_x * ret_y, w).sum() / np.sqrt(_rolling(ret_x**2, w).sum() * _rolling(ret_y**2, w).sum())
    else:
        corr = _rolling(ret_x, w).corr(ret_y)
        corr = corr.where(~(_is_constant_in_window(ret_x, w) | _is_constant_in_window(ret_y, w)))

    return apply_ramp(interpolate(_blank_ramp(corr, w), x, Interpolate.NAN), w)


@plot_function
def corr_swap_correlation(
    x: pd.Series, y: pd.Series, n_days: Union[int, Window] = None, assume_zero_mean: bool = True
) -> pd.Series:
    """
    Rolling correlation of two price series for correlation swap pricing

    :param x: price series
    :param y: price series
    :param n_days: number of price days in the rolling window. Defaults to length of series if not provided.
                   Note: the returns window size will be n_days - 1
    :param assume_zero_mean: if False, uses sample mean in correlation calculation (Pearson correlation).
                             if True (default), assumes zero mean for returns (correlation swap convention)
    :return: date-based time series of correlation

    **Usage**

    Calculate rolling `realized correlation <https://en.wikipedia.org/wiki/Correlation_and_dependence>`_,
    :math:`\\rho_t` of two price series over a given window using logarithmic returns.

    **When assume_zero_mean=False (default):**

    Computes standard Pearson correlation:

    :math:`\\rho_t =
    \\frac{\\sum_{i=t-w+1}^t (R_i - \\overline{R})(S_i - \\overline{S})}{(w-1)\\sigma_R \\sigma_S}`

    where :math:`w` is the window size (n_days - 1), :math:`R_i` and :math:`S_i` are the logarithmic returns:

    :math:`R_i = \\ln\\left(\\frac{X_i}{X_{i-1}}\\right)` and :math:`S_i = \\ln\\left(\\frac{Y_i}{Y_{i-1}}\\right)`

    :math:`\\overline{R}` and :math:`\\overline{S}` are the sample means, and :math:`\\sigma_R` and
    :math:`\\sigma_S` are the sample standard deviations over the window.

    **When assume_zero_mean=True:**

    Computes zero-mean correlation (correlation swap convention):

    :math:`\\rho_t =
    \\frac{\\sum_{i=t-w+1}^t R_i S_i}{(w-1)\\sqrt{\\sum_{i=t-w+1}^t R_i^2} \\sqrt{\\sum_{i=t-w+1}^t S_i^2}}`

    This assumes :math:`\\overline{R} = \\overline{S} = 0`, which is the standard convention for
    correlation swap payoff calculations.

    **Examples**

    Compute rolling :math:`22` price day (21 return) standard Pearson correlation:

    >>> series1 = generate_series(100)
    >>> series2 = generate_series(100)
    >>> corr = corr_swap_correlation(series1, series2, n_days=22, assume_zero_mean=False)

    Compute zero-mean correlation for correlation swap pricing:

    >>> corr_swap = corr_swap_correlation(series1, series2, n_days=22)

    Compute correlation over the full series:

    >>> full_corr = corr_swap_correlation(series1, series2)  # n_days defaults to series length

    **See also**

    :func:`correlation` :func:`returns` :func:`volatility`

    """
    if n_days is None:
        n_days = min(len(x), len(y))
    if isinstance(n_days, Window):
        if n_days.r != n_days.w - 1:
            raise MqTypeError('Ramp-up must be the size of the window minus 1, e.g. Window(4, 3).')
        window = n_days
    else:
        window = Window(n_days - 1, n_days - 2)
    return correlation(x, y, window, SeriesType.PRICES, Returns.LOGARITHMIC, assume_zero_mean)


@plot_function
def beta(x: pd.Series, b: pd.Series, w: Union[Window, int, str] = Window(None, 0), prices: bool = True) -> pd.Series:
    """
    Rolling beta of price series and benchmark

    :param x: time series of prices
    :param b: time series of benchmark prices
    :param w: Window, int, or str: size of window and ramp up to use. e.g. Window(22, 10) where 22 is the window size
              and 10 the ramp up value.  If w is a string, it should be a relative date like '1m', '1d', etc.
              Window size defaults to length of series.
    :param prices: True if input series are prices, False if they are returns
    :return: date-based time series of beta

    **Usage**

    Calculate rolling `beta <https://en.wikipedia.org/wiki/Beta_(finance)>`_,
    :math:`\\beta_t` of a series to a benchmark over a given window:

    :math:`R_t = \\alpha_t + \\beta S_t + \\epsilon_t`

    Calculated as:

    :math:`\\beta_t = \\frac{Cov(R, S)_t}{Var(S)_t}`

    where :math:`Cov(R, S)_t` and :math:`Var(S)_t` are the sample covariance and variance of :math:`R_i` and
    :math:`S_i` over the dates :math:`i` in the window :math:`w` ending on date :math:`t`, and :math:`R_i` and
    :math:`S_i` are the simple returns of each series on date :math:`i`:

    :math:`R_i = \\frac{X_i}{X_{i-1}} - 1` and :math:`S_i = \\frac{b_i}{b_{i-1}} - 1`

    If prices = False, assumes returns are provided:

    :math:`R_i = X_i` and :math:`S_i = b_i`

    Both series are first aligned on the dates on which each has a value, so :math:`i-1` is the previous such date
    and both variance and covariance use only dates on which both returns are known. Beta is NaN for the first three
    dates, and for a window in which the benchmark is constant.

    If window is not provided, computes beta over all observations up to each date

    **Examples**

    Compute rolling :math:`1` month (:math:`22` business day) beta of two price series

    >>> series = generate_series(100)
    >>> benchmark = generate_series(100)
    >>> b = beta(series, benchmark, 22)

    **See also**

    :func:`var` :func:`cov` :func:`correlation` :func:`returns`
    """
    if not isinstance(prices, bool):
        raise MqTypeError('expected a boolean value for "prices"')

    w = normalize_window(x, w)

    if x.size < 1:
        return x

    paired = _paired_returns(x, b, prices)
    ret_series, ret_benchmark = paired['x'], paired['y']

    result = _rolling(ret_series, w).cov(ret_benchmark) / _rolling(ret_benchmark, w).var()
    result = result.where(~_is_constant_in_window(ret_benchmark, w))

    # do not compute initial values as they may be extreme when sample size is small
    result.iloc[:3] = np.nan
    return apply_ramp(interpolate(_blank_ramp(result, w), x, Interpolate.NAN), w)


def _max_drawdown_in_window(values: np.ndarray) -> float:
    with np.errstate(divide='ignore', invalid='ignore'):
        drawdowns = values / np.fmax.accumulate(values) - 1
    drawdowns = drawdowns[~np.isnan(drawdowns)]
    return drawdowns.min() if drawdowns.size else np.nan


@plot_function
def max_drawdown(x: pd.Series, w: Union[Window, int, str] = Window(None, 0)) -> pd.Series:
    """
    Compute the maximum peak to trough drawdown over a rolling window as a ratio, with both the peak and the trough
    inside the window.

    i.e. if the max drawdown for a period is 20%, this function will return -0.2.

    :param x: time series
    :param w: Window, int, or str: size of window and ramp up to use. e.g. Window(22, 10) where 22 is the window size
              and 10 the ramp up value.  If w is a string, it should be a relative date like '1m', '1d', etc.
              Window size defaults to length of series.
    :return: time series of rolling maximum drawdown

    **Examples**

    Compute the maximum peak to trough `drawdown <https://en.wikipedia.org/wiki/Drawdown_(economics)>`_

    >>> series = generate_series(100)
    >>> max_drawdown(series)

    **See also**

    :func:`returns`

    """
    w = normalize_window(x, w)
    if isinstance(w.w, pd.DateOffset):
        if pd.api.types.is_datetime64_any_dtype(x.index):
            values = x.to_numpy(dtype=float)
            result = pd.Series(
                [_max_drawdown_in_window(values[(x.index > idx - w.w) & (x.index <= idx)]) for idx in x.index],
                index=x.index,
            )
        else:
            raise TypeError('Please pass in list of dates as index')
    elif w.w >= len(x):
        result = (x / x.expanding().max() - 1).expanding().min()
    else:
        result = x.rolling(w.w, 0).apply(_max_drawdown_in_window, raw=True)
    return apply_ramp(result, w)
