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
from gs_quant.backtests.actions import AddTradeAction, HedgeAction
from gs_quant.backtests.backtest_objects import ConstantTransactionModel
from gs_quant.backtests.generic_engine import GenericEngine
from gs_quant.backtests.strategy import Strategy
from gs_quant.backtests.triggers import DateTrigger, DateTriggerRequirements
from gs_quant.instrument import EqOption, Instrument
from gs_quant.risk import EqDelta, FloatWithInfo
from gs_quant.session import Environment, GsSession
from gs_quant.target.measures import ResolvedInstrumentValues

PRICES = {}
DAYS = [d.date() for d in pd.bdate_range('2024-01-01', periods=8)]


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


def _on(dates, action):
    return DateTrigger(DateTriggerRequirements(dates=dates), action)


def _run(exit_date):
    hedge = HedgeAction(
        EqDelta,
        _option('hedge'),
        '1b',
        name='H',
        transaction_cost=ConstantTransactionModel(1.0),
    )
    triggers = [
        _on([DAYS[0]], AddTradeAction(_option('call'), exit_date, name='A')),
        _on(DAYS[:6], hedge),
    ]
    return GenericEngine().run_backtest(Strategy(None, triggers), states=list(DAYS), show_progress=False)


def _hedge_fill_count(backtest):
    return sum('hedge' in payment.trade.name for payments in backtest.cash_payments.values() for payment in payments)


def test_hedges_skipped_when_nothing_is_held_are_not_charged():
    backtest = _run(DAYS[2])
    summary = backtest.result_summary

    assert _hedge_fill_count(backtest) == 4
    assert summary['Transaction Costs'].iloc[-1] == -4.0


def test_hedges_that_are_traded_are_all_charged():
    backtest = _run(dt.date(2024, 2, 1))
    summary = backtest.result_summary

    assert _hedge_fill_count(backtest) == 12
    assert summary['Transaction Costs'].iloc[-1] == -12.0
