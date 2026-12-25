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
from gs_quant.backtests.generic_engine import GenericEngine
from gs_quant.backtests.strategy import Strategy
from gs_quant.backtests.triggers import DateTrigger, DateTriggerRequirements
from gs_quant.instrument import EqOption, Instrument
from gs_quant.risk import EqDelta, FloatWithInfo, Price
from gs_quant.session import Environment, GsSession
from gs_quant.target.measures import ResolvedInstrumentValues

PRICES = {}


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
    PRICES.update(zip(DAYS, [10.0, 9.0, 7.0, 7.0, 7.0]))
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


def _run(exit_date):
    trigger = DateTrigger(
        DateTriggerRequirements(dates=[DAYS[0]]),
        AddTradeAction(_option('call'), exit_date, name='A'),
    )
    return GenericEngine().run_backtest(Strategy(None, trigger), states=list(DAYS), show_progress=False)


DAYS = [d.date() for d in pd.bdate_range('2024-01-01', periods=5)]


def test_closed_position_has_no_mark_to_market_in_result_summary():
    summary = _run(DAYS[2]).result_summary

    assert summary[Price].tolist() == [10.0, 9.0, 0.0, 0.0, 0.0]
    assert summary['Cumulative Cash'].tolist() == [-10.0, -10.0, -3.0, -3.0, -3.0]
    assert summary['Total'].tolist() == [0.0, -1.0, -3.0, -3.0, -3.0]


def test_open_position_still_reports_its_last_mark_to_market():
    summary = _run(dt.date(2024, 2, 1)).result_summary

    assert summary[Price].tolist() == [10.0, 9.0, 7.0, 7.0, 7.0]
    assert summary['Total'].tolist() == [0.0, -1.0, -3.0, -3.0, -3.0]
