"""
Copyright 2026 Anton Tuzov.
Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

  http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an
"AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
KIND, either express or implied.  See the License for the
specific language governing permissions and limitations
under the License.
"""

import datetime as dt

import pandas as pd
import pytest

from gs_quant.api.risk import GenericRiskApi
from gs_quant.backtests.actions import AddTradeAction
from gs_quant.backtests.backtest_objects import DataCashAccrualModel
from gs_quant.backtests.data_sources import GenericDataSource
from gs_quant.backtests.generic_engine import GenericEngine
from gs_quant.backtests.strategy import Strategy
from gs_quant.backtests.triggers import DateTrigger, DateTriggerRequirements
from gs_quant.instrument import EqOption, Instrument
from gs_quant.risk import EqDelta, FloatWithInfo
from gs_quant.session import Environment, GsSession
from gs_quant.target.measures import ResolvedInstrumentValues

PRICES = {}
DAYS = [d.date() for d in pd.bdate_range('2024-01-01', '2024-01-31')]
CALENDAR = pd.date_range('2024-01-01', '2024-01-31')
RATES = pd.Series(
    [0.01 if d.day < 4 else 0.05 for d in CALENDAR],
    [d.date() for d in CALENDAR],
)
INITIAL_VALUE = 1e6


class FixedPrices(GenericRiskApi):
    """Value every option from PRICES with a fixed delta, without contacting a GS session."""

    @classmethod
    def populate_pending_futures(cls, requests, session, pending, **kwargs):
        while pending:
            (key, instrument), future = pending.popitem()
            if key.risk_measure == ResolvedInstrumentValues:
                future.set_result(instrument.resolved({}, key))
                continue
            value = 0.5 if key.risk_measure == EqDelta else PRICES[key.date]
            future.set_result(FloatWithInfo(key, value * instrument.number_of_options, unit={'USD': 1}))


@pytest.fixture(autouse=True)
def fixed_prices():
    original_provider = Instrument.PROVIDER
    original_session = GsSession.current if GsSession.current_is_set else None
    PRICES.clear()
    PRICES.update({d: 10.0 for d in DAYS})
    Instrument.PROVIDER = FixedPrices
    GsSession.current = GsSession.get(Environment.QA, client_id='x', client_secret='y')
    try:
        yield
    finally:
        Instrument.PROVIDER = original_provider
        if original_session is not None:
            GsSession.current = original_session
        PRICES.clear()


def _option(name):
    return EqOption(
        '.SPX',
        strike_price=100.0,
        expiration_date=dt.date(2025, 6, 20),
        option_type='Call',
        buy_sell='Buy',
        number_of_options=1,
        name=name,
    )


def _interest(trade_dates):
    action = AddTradeAction(_option('call'), dt.date(2024, 3, 1), name='A')
    strategy = Strategy(
        None,
        DateTrigger(DateTriggerRequirements(dates=trade_dates), action),
        cash_accrual=DataCashAccrualModel(GenericDataSource(RATES)),
    )
    backtest = GenericEngine().run_backtest(
        strategy, states=list(DAYS), show_progress=False, initial_value=INITIAL_VALUE
    )
    return backtest.result_summary['Cumulative Cash'].iloc[-1] - INITIAL_VALUE + 10 * len(trade_dates)


EXPECTED_INTEREST = INITIAL_VALUE
for start, end in zip(DAYS, DAYS[1:]):
    EXPECTED_INTEREST *= (1 + RATES[start] / 365) ** (end - start).days
EXPECTED_INTEREST -= INITIAL_VALUE


def test_cash_accrual_uses_each_days_rate_between_payments():
    assert _interest([DAYS[0]]) == pytest.approx(EXPECTED_INTEREST, abs=0.1)


def test_cash_accrual_rate_change_is_not_skipped_by_a_later_payment():
    assert _interest([DAYS[0], dt.date(2024, 1, 15)]) == pytest.approx(EXPECTED_INTEREST, abs=0.1)


def test_cash_accrual_with_daily_payments_matches_expected_range():
    assert _interest(DAYS) == pytest.approx(EXPECTED_INTEREST, abs=0.6)
