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
"""

import datetime as dt

import pandas as pd

from gs_quant.api.gs.backtests_xasset.response import BacktestResponse, RiskResponse
from gs_quant.api.gs.backtests_xasset.response_datatypes.backtest_datatypes import (
    AdditionalResults,
    TradeEvent,
    Transaction,
    TransactionDirection,
)
from gs_quant.api.gs.backtests_xasset.response_datatypes.risk_result import (
    RefType,
    RiskResultsByDate,
    RiskResultsError,
)
from gs_quant.api.gs.backtests_xasset.response_datatypes.risk_result_datatypes import (
    DefnValuesWithData,
    DictsWithData,
    FloatWithData,
    MatrixWithData,
    StringWithData,
    VectorWithData,
)
from gs_quant.backtests.actions import AddTradeAction
from gs_quant.backtests.strategy import Strategy
from gs_quant.backtests.triggers import PeriodicTrigger, PeriodicTriggerRequirements
from gs_quant.common import Currency, OptionStyle, OptionType, PayReceive
from gs_quant.instrument import EqOption, IRSwap
from gs_quant.risk import IRDelta, Price
from gs_quant.target.backtests import FlowVolBacktestMeasure

FIRST, SECOND = dt.date(2025, 5, 1), dt.date(2025, 5, 2)


def option(name=None) -> EqOption:
    return EqOption(
        underlier='.SPX',
        expiration_date=dt.date(2025, 12, 19),
        strike_price=5000.0,
        option_type=OptionType.Call,
        option_style=OptionStyle.European,
        number_of_options=1.0,
        name=name,
    )


def swap(name=None) -> IRSwap:
    return IRSwap(
        pay_or_receive=PayReceive.Pay,
        termination_date='10y',
        notional_currency=Currency.USD,
        fixed_rate=0.01,
        name=name,
    )


def strategy() -> Strategy:
    requirements = PeriodicTriggerRequirements(start_date=FIRST, end_date=SECOND, frequency='1b')
    action = AddTradeAction(priceables=option('option'), trade_duration='1m', name='Action1')
    return Strategy(initial_portfolio=None, triggers=PeriodicTrigger(trigger_requirements=requirements, actions=action))


def backtest_response() -> BacktestResponse:
    return BacktestResponse(
        measures={FlowVolBacktestMeasure.PNL: {FIRST: FloatWithData(unit='USD', result=1.5), SECOND: FloatWithData()}},
        portfolio={FIRST: (option('Action1_option'), swap('hedge_leg')), SECOND: ()},
        transactions={
            FIRST: (
                Transaction(
                    portfolio=(option('Action1_option'),),
                    portfolio_price=51.5,
                    cost=0.5,
                    currency=Currency.USD,
                    direction=TransactionDirection.Entry,
                    quantity=2.0,
                ),
                Transaction(portfolio=(swap('hedge_leg'),), direction=TransactionDirection.Exit),
            )
        },
        strategy=strategy(),
        additional_results=AdditionalResults(
            hedges={FIRST: (swap('hedge_0'),)},
            hedge_pnl={FIRST: 2.5},
            no_of_calculations=3,
            trade_events={FIRST: (TradeEvent(direction=TransactionDirection.Entry, price=1.5, trade_id='t1'),)},
            hedge_events={},
        ),
    )


def risk_response() -> RiskResponse:
    by_leg = {RefType.LEG_ID: 'leg_a', RefType.RISK_MEASURE: 'price'}
    return RiskResponse(
        legRefs={'leg_a': swap('swap_leg'), 'leg_b': option()},
        riskMeasureRefs={'price': Price, 'delta': IRDelta(currency='USD', aggregation_level='Type')},
        results=(
            RiskResultsByDate(
                refs=by_leg, result={FIRST: FloatWithData(unit='USD', result=1.5), SECOND: StringWithData(result='a')}
            ),
            RiskResultsByDate(
                refs={RefType.LEG_ID: 'leg_b', RefType.RISK_MEASURE: 'delta'},
                result={
                    dt.datetime(2025, 5, 1, 10, 30): VectorWithData(
                        result=pd.Series([1.0, 2.0], index=[FIRST, SECOND], name='delta')
                    ),
                    dt.datetime(2025, 5, 1, 11, 30): MatrixWithData(
                        result=pd.DataFrame([[1.0, 2.5]], index=['row'], columns=['a', 'b'])
                    ),
                },
            ),
            RiskResultsByDate(refs=by_leg, result={FIRST: DictsWithData(result={'a': 1.0})}),
            RiskResultsError(refs={RefType.LEG_ID: 'leg_b'}, error='failed', trace_id='trace'),
        ),
    )


def resolved_instrument_response() -> RiskResponse:
    return RiskResponse(
        legRefs={'leg_a': swap('swap_leg')},
        riskMeasureRefs={'resolved': Price},
        results=(
            RiskResultsByDate(
                refs={RefType.LEG_ID: 'leg_a', RefType.RISK_MEASURE: 'resolved'},
                result={FIRST: DefnValuesWithData(result=swap('swap_leg'))},
            ),
        ),
    )
