"""
Copyright 2019 Goldman Sachs.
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

Portions copyright Russlan Ramdowar. Licensed under Apache 2.0 license
"""

import datetime as dt
from abc import ABC
from collections import defaultdict
from copy import deepcopy
from dataclasses import dataclass
from enum import Enum
from queue import Queue as FifoQueue
from typing import Callable, ClassVar, Iterable, Optional, TypeVar, Union

import numpy as np
import pandas as pd

from gs_quant.backtests.backtest_utils import RiskMeasureCodec, StrOrRiskMeasure, _BacktestFamily, make_list
from gs_quant.backtests.core import ValuationMethod
from gs_quant.backtests.data_handler import DataHandler
from gs_quant.backtests.data_sources import DataSource, GenericDataSource, MissingDataStrategy
from gs_quant.backtests.event import FillEvent
from gs_quant.backtests.order import OrderBase, OrderCost
from gs_quant.base import Polymorphic, _KeepsNones, gs_dataclass, static
from gs_quant.common import RiskMeasure
from gs_quant.datetime.relative_date import RelativeDate
from gs_quant.instrument import Cash, Instrument, IRSwap
from gs_quant.json_convertors import DateOrTenor
from gs_quant.markets import PricingContext
from gs_quant.markets.portfolio import Portfolio
from gs_quant.risk import (
    Cashflows,
    ErrorValue,
    FXAnnualImpliedVol,
    FXDeltaLocalCcy,
    FXGammaLocalCcy,
    FXSpot,
    FXVegaLocalCcy,
)
from gs_quant.risk.results import PortfolioRiskResult, PricingFuture
from gs_quant.risk.transform import Transformer


class BaseBacktest(ABC):
    pass


TBaseBacktest = TypeVar('TBaseBacktest', bound='BaseBacktest')


class TransactionAggType(Enum):
    SUM = 'sum'
    MAX = 'max'
    MIN = 'min'


_LEGACY_CASH_ACCRUAL_TAG = 'cash_accrual_model'


@gs_dataclass(alias_generator=None, repr=True)
class PnlAttribute(_KeepsNones):
    attribute_name: str | None
    attribute_metric: RiskMeasureCodec | None
    market_data_metric: RiskMeasureCodec | None
    scaling_factor: float | None
    second_order: bool | None = False

    def get_risks(self):
        return [self.attribute_metric, self.market_data_metric]


@gs_dataclass(alias_generator=None, repr=True)
class PnlDefinition(_KeepsNones):
    attributes: tuple[PnlAttribute, ...] | None

    def get_risks(self):
        return [risk for attribute in self.attributes for risk in attribute.get_risks()]


@dataclass
class BackTest(BaseBacktest):
    CUMULATIVE_CASH_COLUMN: ClassVar[str] = "Cumulative Cash"
    TRANSACTION_COSTS_COLUMN: ClassVar[str] = "Transaction Costs"
    TOTAL_COLUMN: ClassVar[str] = "Total"

    strategy: object
    states: Iterable
    risks: Iterable[RiskMeasure]
    price_measure: RiskMeasure
    holiday_calendar: Iterable[dt.date] = None
    pnl_explain_def: Optional[PnlDefinition] = None

    def __post_init__(self):
        self._portfolio_dict = defaultdict(Portfolio)  # portfolio by state
        self._cash_dict = {}  # cash by state
        self._hedges = defaultdict(list)  # list of Hedge by date
        self._weighted_trades = defaultdict(list)  # list of WeightedTrade by date
        self._cash_payments = defaultdict(list)  # list of cash payments (entry, unwind)
        self._transaction_costs = defaultdict(int)  # list of transaction costs by date
        self._transaction_cost_entries = defaultdict(list)  # entries tracking transaction costs by state
        self.strategy = deepcopy(self.strategy)  # the strategy definition
        self._results = defaultdict(list)
        self._trade_exit_risk_results = defaultdict(list)
        self.risks = make_list(self.risks)  # list of risks to calculate
        self._risk_summary_dict = None  # Summary dict shared between output views, only initialized once
        self._calc_calls = 0
        self._calculations = 0

    @property
    def cash_dict(self):
        return self._cash_dict

    @property
    def portfolio_dict(self):
        return self._portfolio_dict

    @portfolio_dict.setter
    def portfolio_dict(self, portfolio_dict):
        self._portfolio_dict = portfolio_dict

    @property
    def cash_payments(self):
        return self._cash_payments

    @cash_payments.setter
    def cash_payments(self, cash_payments):
        self._cash_payments = cash_payments

    @property
    def transaction_costs(self):
        return self._transaction_costs

    @transaction_costs.setter
    def transaction_costs(self, transaction_costs):
        self._transaction_costs = transaction_costs

    @property
    def transaction_cost_entries(self):
        return self._transaction_cost_entries

    @property
    def hedges(self):
        return self._hedges

    @hedges.setter
    def hedges(self, hedges):
        self._hedges = hedges

    @property
    def weighted_trades(self):
        return self._weighted_trades

    @weighted_trades.setter
    def weighted_trades(self, weighted_trades):
        self._weighted_trades = weighted_trades

    @property
    def results(self):
        return self._results

    def set_results(self, date, results):
        self._results[date] = results

    def add_results(self, date, results, replace=False):
        if date in self._results and len(self._results[date]) and not replace:
            self._results[date] += results
        else:
            self._results[date] = results

    @property
    def trade_exit_risk_results(self):
        return self._trade_exit_risk_results

    @property
    def calc_calls(self):
        return self._calc_calls

    @calc_calls.setter
    def calc_calls(self, calc_calls):
        self._calc_calls = calc_calls

    @property
    def calculations(self):
        return self._calculations

    @calculations.setter
    def calculations(self, calculations):
        self._calculations = calculations

    def get_risk_summary_df(self, zero_on_empty_dates=False):
        if self._risk_summary_dict is not None:
            summary_dict = self._risk_summary_dict
        else:
            if not self._results:
                return pd.DataFrame(columns=self.risks)
            dates_with_results = list(filter(lambda x: len(x[1]), self._results.items()))
            summary_dict = defaultdict(dict)
            for date, results in dates_with_results:
                for risk in results.risk_measures:
                    try:
                        value = results[risk].aggregate(True, True)
                    except TypeError:
                        value = ErrorValue(None, error='Could not aggregate risk results')
                    summary_dict[date][risk] = value
            self._risk_summary_dict = summary_dict
        zero_risk_sd_copy = summary_dict.copy()
        if zero_on_empty_dates:
            for cash_only_date in set(self._cash_dict.keys()).difference(zero_risk_sd_copy.keys()):
                for risk in self.risks:
                    zero_risk_sd_copy[cash_only_date][risk] = 0
        result = pd.DataFrame(zero_risk_sd_copy).T.sort_index()
        return result

    @property
    def result_summary(self):
        """
        Get a dataframe showing the PV and other risks and cash on each day in the backtest
        """
        summary = self.get_risk_summary_df()
        cash_summary = defaultdict(dict)
        for date, results in self._cash_dict.items():
            for ccy, value in results.items():
                cash_summary[f'Cumulative Cash {ccy}'][date] = value
        if len(cash_summary) > 1:
            raise RuntimeError('Cannot aggregate cash in multiple currencies')
        elif len(cash_summary) == 1:
            cash = pd.concat(
                [pd.Series(cash_dict, name=self.CUMULATIVE_CASH_COLUMN) for name, cash_dict in cash_summary.items()],
                axis=1,
                sort=True,
            )
        else:
            cash = pd.DataFrame(columns=[self.CUMULATIVE_CASH_COLUMN])
        transaction_costs = pd.Series(self.transaction_costs, name=self.TRANSACTION_COSTS_COLUMN)
        transaction_costs = transaction_costs.sort_index().cumsum()
        df = pd.concat([summary, cash, transaction_costs], axis=1, sort=True).ffill().fillna(0)
        df[self.TOTAL_COLUMN] = (
            df[self.price_measure] + df[self.CUMULATIVE_CASH_COLUMN] + df[self.TRANSACTION_COSTS_COLUMN]
        )
        if df.empty:
            result = df
        else:
            result = df.loc[: self.states[-1]]
        return result

    @property
    def risk_summary(self):
        """
        Get a dataframe showing the risks in the backtest with zero values for days with no instruments held
        """
        return self.get_risk_summary_df(zero_on_empty_dates=True)

    def trade_ledger(self):
        # this is a ledger of each instrument when it was entered and when it was closed out.  The cash associated
        # with the entry and exit are used in the open value and close value and PnL calc.  If the PnL is None it
        # means the instrument is still live and therefore will show up in the PV
        ledger = {}
        names = []
        for date in sorted(self.cash_payments.keys()):
            cash_list = self.cash_payments[date]
            for cash in cash_list:
                if cash.direction == 0:
                    ledger[cash.trade.name] = {
                        'Open': date,
                        'Close': date,
                        'Open Value': 0,
                        'Close Value': 0,
                        'Long Short': cash.direction,
                        'Status': 'closed',
                        'Trade PnL': 0,
                    }
                elif cash.trade.name in names:
                    if len(cash.cash_paid) > 0:
                        ledger[cash.trade.name]['Close'] = date
                        ledger[cash.trade.name]['Close Value'] += sum(cash.cash_paid.values())
                        open_value = ledger[cash.trade.name]['Open Value']
                        ledger[cash.trade.name]['Trade PnL'] = ledger[cash.trade.name]['Close Value'] + open_value
                        ledger[cash.trade.name]['Status'] = 'closed'
                else:
                    names.append(cash.trade.name)
                    ledger[cash.trade.name] = {
                        'Open': date,
                        'Close': None,
                        'Open Value': sum(cash.cash_paid.values()),
                        'Close Value': 0,
                        'Long Short': cash.direction,
                        'Status': 'open',
                        'Trade PnL': None,
                    }
        return pd.DataFrame(ledger).T.sort_index()

    def strategy_as_time_series(self):
        """
        Get a dataframe indexed by strategy dates and instruments present on the respective dates
        For each tradable, displays calculated risk measures, cash payment amount and ccy (if any) and static data.
        """
        # Construct a table of cash payments for each date and concat them in a single table of all cash payments
        cp_table = pd.concat(
            [pd.concat([cp.to_frame() for cp in date_payments]) for _, date_payments in self.cash_payments.items()]
        )
        cp_table = cp_table.set_index(['Pricing Date', 'Instrument Name']).sort_index()
        cp_table.columns = pd.MultiIndex.from_product([['Cash Payments'], cp_table.columns])

        risk_measure_dict = {
            date: risk_res.to_frame(values='value', index='instrument_name', columns='risk_measure').assign(
                pricing_date=[date] * len(risk_res)
            )
            for date, risk_res in self.results.items()
        }
        risk_measure_table = pd.concat(risk_measure_dict.values())
        risk_measure_table = risk_measure_table.reset_index()
        risk_measure_table = risk_measure_table.rename(
            columns={'pricing_date': 'Pricing Date', 'instrument_name': 'Instrument Name'}
        )
        risk_measure_table = risk_measure_table.set_index(['Pricing Date', 'Instrument Name'])
        risk_measure_table.columns = pd.MultiIndex.from_product(
            [['Risk Measures'], [str(col) for col in risk_measure_table.columns]]
        )

        risk_and_cp_joined = risk_measure_table.join(cp_table, how='outer')

        static_inst_info = pd.concat([info.portfolio.to_frame() for info in self.results.values()])
        static_inst_info = static_inst_info.rename(columns={'name': 'Instrument Name'})
        static_inst_info = static_inst_info.set_index(['Instrument Name'])
        static_inst_info = static_inst_info[~static_inst_info.index.duplicated(keep='first')]
        static_inst_info.columns = pd.MultiIndex.from_product([['Static Instrument Data'], static_inst_info.columns])

        result = static_inst_info.join(risk_and_cp_joined, how='outer')

        return result.sort_index()

    def pnl_explain(self):
        """
        Get a dictionary of risk attributions which explain the pnl
        """
        if self.pnl_explain_def is None:
            return None

        risk_results = self.results
        exit_risk_results = self.trade_exit_risk_results
        dates = sorted(set(risk_results.keys()).union(exit_risk_results.keys()))

        pnl_explain_results = {}

        for attribute in self.pnl_explain_def.attributes:
            result = {}
            cum_total = 0.0
            for idx in range(1, len(dates)):
                metric_pnl = 0.0
                cur_date = dates[idx]
                prev_date = dates[idx - 1]
                if prev_date not in risk_results:
                    result[cur_date] = cum_total
                    continue
                for prev_date_inst in risk_results[prev_date].portfolio.all_instruments:
                    prev_date_risk = risk_results[prev_date][prev_date_inst][attribute.attribute_metric]
                    if prev_date_risk == 0:
                        continue
                    prev_date_mkt_data = risk_results[prev_date][prev_date_inst][attribute.market_data_metric]
                    if cur_date in risk_results and prev_date_inst in risk_results[cur_date].portfolio:
                        cur_date_mkt_data = risk_results[cur_date][prev_date_inst][attribute.market_data_metric]
                    else:
                        cur_date_mkt_data = exit_risk_results[cur_date][prev_date_inst][attribute.market_data_metric]
                    if attribute.second_order:
                        metric_pnl += (
                            0.5
                            * attribute.scaling_factor
                            * prev_date_risk
                            * (cur_date_mkt_data - prev_date_mkt_data)
                            * (cur_date_mkt_data - prev_date_mkt_data)
                        )
                    else:
                        metric_pnl += (
                            attribute.scaling_factor * prev_date_risk * (cur_date_mkt_data - prev_date_mkt_data)
                        )
                cum_total += metric_pnl
                result[cur_date] = cum_total
            pnl_explain_results[attribute.attribute_name] = result
        return pnl_explain_results

    def summary_stats(self, annualisation_factor: int = 252) -> pd.Series:
        """
        Compute summary statistics for the backtest useful for evaluating and comparing strategies.

        Returns a pandas Series with the following metrics:

        - **Total PnL**: final value of the Total performance series less initial capital
        - **Total Transaction Costs**: cumulative transaction costs (always negative or zero)
        - **Total Trades**: number of trades entered during the backtest
        - **Start Date / End Date**: backtest date range
        - **Duration (days)**: calendar days in the backtest
        - **Annualised Return**: total return annualised assuming the given annualisation_factor
        - **Annualised Volatility**: standard deviation of daily P&L changes, annualised
        - **Sharpe Ratio**: annualised return / annualised volatility (assumes zero risk-free rate)
        - **Sortino Ratio**: annualised return / annualised downside deviation
        - **Max Drawdown**: largest peak-to-trough decline, including the initial capital baseline
        - **Max Drawdown Duration (days)**: longest period (calendar days) spent in drawdown
        - **Calmar Ratio**: annualised return / |max drawdown|
        - **Average Daily PnL**: mean of daily PnL changes
        - **Daily PnL Std Dev**: standard deviation of daily PnL changes
        - **Best Day**: largest single-day gain
        - **Worst Day**: largest single-day loss
        - **% Positive Days**: proportion of days with positive PnL change
        - **Skewness**: skewness of daily PnL changes
        - **Kurtosis**: excess kurtosis of daily PnL changes
        - **Peak PnL**: highest cumulative PnL reached, including the zero baseline
        - **Current Drawdown**: drawdown at the end of the backtest

        Daily changes retain N-1 observations, with opening transaction costs included in the
        first change. A single-row backtest has no daily observations but still reports its opening PnL.

        :param annualisation_factor: number of business days per year (default 252)
        :return: pandas Series of summary statistics
        """
        summary = self.result_summary
        if summary.empty:
            return pd.Series(dtype=float)

        total = summary[self.TOTAL_COLUMN]
        opening_cost = summary[self.TRANSACTION_COSTS_COLUMN].iloc[0] if self.TRANSACTION_COSTS_COLUMN in summary else 0
        initial_value = total.iloc[0] - opening_cost
        pnl = total - initial_value
        # Fold the opening cost into the first change without adding a period to cost-free backtests.
        daily_pnl = pnl.copy()
        daily_pnl.iloc[0] = 0
        daily_pnl = daily_pnl.diff().dropna()

        # Basic info
        start_date = total.index[0]
        end_date = total.index[-1]
        duration_days = (end_date - start_date).days
        num_periods = len(daily_pnl)

        # Total PnL and transaction costs
        total_pnl = pnl.iloc[-1]
        total_tc = summary[self.TRANSACTION_COSTS_COLUMN].iloc[-1] if self.TRANSACTION_COSTS_COLUMN in summary else 0

        # Trade count
        try:
            ledger = self.trade_ledger()
            num_trades = len(ledger)
        except Exception:
            num_trades = np.nan

        # Annualised return and volatility
        avg_daily = daily_pnl.mean()
        std_daily = daily_pnl.std()
        ann_return = avg_daily * annualisation_factor
        ann_vol = std_daily * np.sqrt(annualisation_factor)

        # Sharpe ratio (excess return over zero risk-free rate)
        sharpe = ann_return / ann_vol if ann_vol != 0 else np.nan

        # Sortino ratio (downside deviation)
        downside = daily_pnl[daily_pnl < 0]
        downside_std = np.sqrt((downside**2).mean()) if len(downside) > 0 else 0.0
        ann_downside = downside_std * np.sqrt(annualisation_factor)
        sortino = ann_return / ann_downside if ann_downside != 0 else np.nan

        # Drawdown analysis
        running_max = pnl.cummax().clip(lower=0)
        drawdown = pnl - running_max
        max_drawdown = drawdown.min()

        # Calmar ratio
        calmar = ann_return / abs(max_drawdown) if max_drawdown != 0 else np.nan

        # Current drawdown
        current_drawdown = drawdown.iloc[-1]

        # Peak PnL
        peak_pnl = running_max.iloc[-1]

        # Max drawdown duration (longest streak below the running max)
        in_drawdown = drawdown < 0
        if in_drawdown.any():
            dd_groups = (~in_drawdown).cumsum()
            dd_durations = in_drawdown.groupby(dd_groups).apply(
                lambda g: (g.index[-1] - g.index[0]).days if g.any() else 0
            )
            max_dd_duration = dd_durations.max()
        else:
            max_dd_duration = 0

        # Best / worst day
        best_day = daily_pnl.max()
        worst_day = daily_pnl.min()

        # Percentage of positive days
        pct_positive = (daily_pnl > 0).sum() / num_periods * 100 if num_periods > 0 else np.nan

        # Higher moments
        skewness = daily_pnl.skew()
        kurtosis = daily_pnl.kurtosis()  # excess kurtosis

        stats = pd.Series(
            {
                'Start Date': start_date,
                'End Date': end_date,
                'Duration (days)': duration_days,
                'Total PnL': total_pnl,
                'Total Transaction Costs': total_tc,
                'Total Trades': num_trades,
                'Peak PnL': peak_pnl,
                'Annualised Return': ann_return,
                'Annualised Volatility': ann_vol,
                'Sharpe Ratio': sharpe,
                'Sortino Ratio': sortino,
                'Max Drawdown': max_drawdown,
                'Max Drawdown Duration (days)': max_dd_duration,
                'Calmar Ratio': calmar,
                'Current Drawdown': current_drawdown,
                'Average Daily PnL': avg_daily,
                'Daily PnL Std Dev': std_daily,
                'Best Day': best_day,
                'Worst Day': worst_day,
                '% Positive Days': pct_positive,
                'Skewness': skewness,
                'Kurtosis': kurtosis,
            }
        )

        return stats


class ScalingPortfolio:
    def __init__(
        self, trade, dates, risk, csa_term=None, risk_transformation: Transformer = None, risk_percentage: float = 100
    ):
        self.trade = trade
        self.dates = dates
        self.risk = risk
        self.csa_term = csa_term
        self.risk_transformation = risk_transformation
        self.risk_percentage = risk_percentage
        self.results = None


@gs_dataclass(alias_generator=None, frozen=True, repr=True)
class TransactionModel(_BacktestFamily):
    _discriminator = {'class_type': 'class_type'}

    def get_unit_cost(self, state, info, instrument) -> float:
        pass


@gs_dataclass(alias_generator=None, frozen=True, repr=True)
class ConstantTransactionModel(TransactionModel):
    cost: float | int | None = 0
    class_type: str | None = static('constant_transaction_model')

    def get_unit_cost(self, state, info, instrument) -> float:
        return self.cost


@gs_dataclass(alias_generator=None, frozen=True, repr=True)
class ScaledTransactionModel(TransactionModel):
    scaling_type: StrOrRiskMeasure | None = 'notional_amount'
    scaling_level: float | int | None = 0.0001
    class_type: str | None = static('scaled_transaction_model')

    def get_unit_cost(self, state, info, instrument) -> Union[float, PricingFuture]:
        if isinstance(self.scaling_type, str):
            try:
                return getattr(instrument, self.scaling_type)
            except AttributeError:
                raise RuntimeError(f'{self.scaling_type} not recognised for instrument {instrument.type}')
        if state > dt.date.today():
            return np.nan
        with PricingContext(state):
            risk = instrument.calc(self.scaling_type)
        return risk


@gs_dataclass(alias_generator=None, frozen=True, repr=True)
class AggregateTransactionModel(TransactionModel):
    _drops_none: ClassVar[frozenset[str]] = frozenset({'aggregate_type'})
    transaction_models: tuple[Polymorphic[TransactionModel], ...] | None = ()
    aggregate_type: TransactionAggType | None = TransactionAggType.SUM
    class_type: str | None = static('aggregate_transaction_model')

    def get_unit_cost(self, state, info, instrument) -> float:
        if not self.transaction_models:
            return 0
        if self.aggregate_type == TransactionAggType.SUM:
            return sum(model.get_unit_cost(state, info, instrument) for model in self.transaction_models)
        elif self.aggregate_type == TransactionAggType.MAX:
            return max(model.get_unit_cost(state, info, instrument) for model in self.transaction_models)
        elif self.aggregate_type == TransactionAggType.MIN:
            return min(model.get_unit_cost(state, info, instrument) for model in self.transaction_models)
        else:
            raise RuntimeError(f'unrecognised aggregation type:{str(self.aggregation_type)}')


class TransactionCostEntry:
    """
    Stateful wrapper around TransactionModel used in the Generic Engine.
    Used to link costs to CashPayments, which can be scaled throughout the backtest (e.g. hedges), and
    to resolve risk-based costs under the same PricingContext for efficiency.
    """

    def __init__(self, date: dt.date, instrument: Instrument, transaction_model: TransactionModel):
        self._date = date
        self._instrument = instrument
        self._transaction_model = transaction_model
        self._unit_cost_by_model_by_inst = {}
        self._additional_scaling = 1

    @property
    def all_instruments(self) -> tuple[Instrument, ...]:
        return self._instrument.all_instruments if isinstance(self._instrument, Portfolio) else (self._instrument,)

    @property
    def all_transaction_models(self):
        return (
            self._transaction_model.transaction_models
            if isinstance(self._transaction_model, AggregateTransactionModel)
            else (self._transaction_model,)
        )

    @property
    def cost_aggregation_func(self) -> Callable:
        if isinstance(self._transaction_model, AggregateTransactionModel):
            if self._transaction_model.aggregate_type is TransactionAggType.SUM:
                return sum
            if self._transaction_model.aggregate_type is TransactionAggType.MAX:
                return max
            if self._transaction_model.aggregate_type is TransactionAggType.MIN:
                return min
        return sum

    @property
    def additional_scaling(self):
        return self._additional_scaling

    @additional_scaling.setter
    def additional_scaling(self, value: float):
        self._additional_scaling = value

    @property
    def date(self):
        return self._date

    @date.setter
    def date(self, value: dt.date):
        self._date = value

    @property
    def no_of_risk_calcs(self) -> int:
        return len(
            [
                m
                for m in self.all_transaction_models
                if isinstance(m, ScaledTransactionModel) and isinstance(m.scaling_type, RiskMeasure)
            ]
        )

    def calculate_unit_cost(self):
        for m in self.all_transaction_models:
            self._unit_cost_by_model_by_inst[m] = {}
            for i in self.all_instruments:
                self._unit_cost_by_model_by_inst[m][i] = m.get_unit_cost(self._date, None, i)

    @staticmethod
    def __resolved_cost(cost: Union[float, PricingFuture]) -> float:
        if isinstance(cost, PortfolioRiskResult):
            return cost.aggregate()
        elif isinstance(cost, PricingFuture):
            return cost.result()
        return cost

    def get_final_cost(self):
        final_costs = []
        for m in self.all_transaction_models:
            # charges may net out for portfolios
            cost = sum(self.__resolved_cost(self._unit_cost_by_model_by_inst[m][i]) for i in self.all_instruments)
            if isinstance(m, ScaledTransactionModel):
                cost = m.scaling_level * abs(cost * self._additional_scaling)
            final_costs.append(cost)
        return self.cost_aggregation_func(final_costs) if final_costs else 0

    def get_cost_by_component(self) -> tuple[float, float]:
        fixed_costs = []
        scaled_costs = []
        for m in self.all_transaction_models:
            # charges may net out for portfolios
            cost = sum(self.__resolved_cost(self._unit_cost_by_model_by_inst[m][i]) for i in self.all_instruments)
            if isinstance(m, ScaledTransactionModel):
                cost = abs(cost * m.scaling_level * self._additional_scaling)
                scaled_costs.append(cost)
            else:
                fixed_costs.append(cost)
        fixed_cost = self.cost_aggregation_func(fixed_costs) if fixed_costs else None
        scaled_cost = self.cost_aggregation_func(scaled_costs) if scaled_costs else None
        if scaled_cost is None:
            return fixed_cost, 0
        elif fixed_cost is None:
            return 0, scaled_cost

        if self.cost_aggregation_func is sum:
            return fixed_cost, scaled_cost
        else:
            # min or max
            if self.cost_aggregation_func([fixed_cost, scaled_cost]) == fixed_cost:
                return fixed_cost, 0
            elif self.cost_aggregation_func([fixed_cost, scaled_cost]) == scaled_cost:
                return 0, scaled_cost
            else:
                raise ValueError(f"Unable to split cost for aggregation function {self.cost_aggregation_func}")


class CashPayment:
    def __init__(
        self, trade, effective_date=None, direction=1, transaction_cost_entry: Optional[TransactionCostEntry] = None
    ):
        self.trade = trade
        self.effective_date = effective_date
        self.direction = direction
        self.cash_paid = defaultdict(float)
        self.transaction_cost_entry = transaction_cost_entry

    def to_frame(self):
        df = pd.DataFrame(self.cash_paid.items(), columns=['Cash Ccy', 'Cash Amount'])
        df['Instrument Name'] = self.trade.name
        df['Pricing Date'] = self.effective_date
        return df


class Hedge:
    def __init__(
        self, scaling_portfolio: ScalingPortfolio, entry_payment: CashPayment, exit_payment: Optional[CashPayment]
    ):
        self.scaling_portfolio = scaling_portfolio
        self.entry_payment = entry_payment
        self.exit_payment = exit_payment


class WeightedScalingPortfolio:
    """
    Similar to ScalingPortfolio but for weighted trade actions where each instrument
    in the portfolio is scaled to have equal risk contribution.
    """

    def __init__(
        self,
        trades: Portfolio,
        dates: list,
        risk: RiskMeasure,
        total_size: float,
        csa_term=None,
    ):
        self.trades = trades  # Portfolio of instruments to be weighted
        self.dates = dates
        self.risk = risk  # The risk measure used for weighting
        self.total_size = total_size  # Total notional to distribute equally by risk
        self.csa_term = csa_term
        self.results = None  # Will store risk calculation results


class WeightedTrade:
    """
    Represents a weighted trade entry containing the scaling portfolio and cash payments.
    Similar to Hedge but for weighted trade actions.
    """

    def __init__(
        self,
        scaling_portfolio: WeightedScalingPortfolio,
        entry_payments: list,  # List of CashPayment for each instrument
        exit_payments: list,  # List of CashPayment for each instrument (or None)
    ):
        self.scaling_portfolio = scaling_portfolio
        self.entry_payments = entry_payments
        self.exit_payments = exit_payments


@dataclass
class PredefinedAssetBacktest(BaseBacktest):
    data_handler: DataHandler
    initial_value: float

    def __post_init__(self):
        self.performance = pd.Series(dtype=float)
        self.cash_asset = Cash('USD')
        self.holdings = defaultdict(float)
        self.historical_holdings = pd.Series(dtype=float)
        self.historical_weights = pd.Series(dtype=float)
        self.orders = []
        self.results = {}

    def set_start_date(self, start: dt.date):
        self.performance[start] = self.initial_value
        self.holdings[self.cash_asset] = self.initial_value

    def record_orders(self, orders: Iterable[OrderBase]):
        self.orders.extend(orders)

    def update_fill(self, fill: FillEvent):
        inst = fill.order.instrument
        self.holdings[self.cash_asset] -= fill.filled_price * fill.filled_units
        self.holdings[inst] += fill.filled_units

    def trade_ledger(self):
        instrument_queues = {}
        order_pairs = {}
        for o in self.orders:
            if o.instrument not in instrument_queues:
                instrument_queues[o.instrument] = (FifoQueue(), FifoQueue())  # (longs, shorts)
            longs, shorts = instrument_queues[o.instrument]
            if o.quantity < 0:
                shorts.put(o)
            else:
                longs.put(o)

        # match up the longs and shorts
        for inst in instrument_queues.keys():
            longs, shorts = instrument_queues[inst]
            open_close_order_pairs = []
            while not longs.empty() and not shorts.empty():
                long, short = longs.get(), shorts.get()
                open_order, close_order = (
                    (long, short) if long.execution_end_time() < short.execution_end_time() else (short, long)
                )
                open_close_order_pairs.append((open_order, close_order))

            # handle unmatched longs or shorts i.e. positions currently open
            while not longs.empty() or not shorts.empty():
                unclosed_open_order = longs.get() if not longs.empty() else shorts.get()
                open_close_order_pairs.append((unclosed_open_order, None))
            order_pairs[inst] = open_close_order_pairs

        trade_df = []
        for inst in order_pairs.keys():
            for open_order, close_order in [(o, c) for o, c in order_pairs[inst]]:
                if close_order:
                    end_dt = close_order.execution_end_time()
                    end_value = close_order.executed_price
                    status = 'closed'
                else:
                    end_dt = None
                    end_value = None
                    status = 'open'
                start_dt, open_value = open_order.execution_end_time(), open_order.executed_price
                long_or_short = np.sign(open_order.quantity)
                trade_df.append(
                    (
                        inst,
                        start_dt,
                        end_dt,
                        open_value,
                        end_value,
                        status,
                        (end_value - open_value) * long_or_short if status == 'closed' else None,
                    )
                )
        return pd.DataFrame(
            trade_df, columns=['Instrument', 'Open', 'Close', 'Open Value', 'Close Value', 'Status', 'Trade PnL']
        )

    def mark_to_market(self, state: dt.datetime, valuation_method: ValuationMethod):
        epsilon = 1e-12
        date = state.date()
        mtm = 0
        self.historical_holdings[date] = {}
        self.historical_weights[date] = {}
        for instrument, units in self.holdings.items():
            if abs(units) > epsilon:
                self.historical_holdings[date][instrument] = units

                if isinstance(instrument, Cash):
                    fixing = 1
                else:
                    tag, window = valuation_method.data_tag, valuation_method.window
                    if window:
                        start = dt.datetime.combine(state.date(), window.start)
                        end = dt.datetime.combine(state.date(), window.end)
                        fixings = self.data_handler.get_data_range(start, end, instrument, tag)
                        fixing = np.mean(fixings) if len(fixings) else np.nan
                    else:  # no time window specified, use daily fixing
                        fixing = self.data_handler.get_data(state.date(), instrument, tag)

                notional = fixing * units
                self.historical_weights[date][instrument] = notional
                mtm += notional

        self.performance[date] = mtm

        for instrument, notional in self.historical_weights[date].items():
            self.historical_weights[date][instrument] = notional / mtm

    def get_level(self, date: dt.date) -> float:
        return self.performance[date]

    def get_costs(self) -> pd.Series(dtype=float):
        costs = defaultdict(float)
        for order in self.orders:
            if isinstance(order, OrderCost):
                costs[order.execution_end_time().date()] += order.execution_quantity(self.data_handler)

        return pd.Series(costs)

    def get_orders_for_date(self, date: dt.date) -> pd.DataFrame():
        return pd.DataFrame(
            [order.to_dict(self.data_handler) for order in self.orders if order.execution_end_time().date() == date]
        )


@gs_dataclass(alias_generator=None, repr=True)
class CashAccrualModel(_BacktestFamily):
    _discriminator = {'class_type': 'class_type'}

    @classmethod
    def _resolve(cls, values):
        if str(values.get('class_type')).lower() == _LEGACY_CASH_ACCRUAL_TAG:
            return DataCashAccrualModel if 'data_source' in values else ConstantCashAccrualModel
        return super()._resolve(values)

    def get_accrued_value(self, current_value, to_state) -> dict:
        pass


@gs_dataclass(alias_generator=None, repr=True)
class ConstantCashAccrualModel(CashAccrualModel):
    rate: float | None = 0
    annual: bool | None = True
    class_type: str | None = static('constant_cash_accrual_model')

    def get_accrued_value(self, current_value, to_state) -> dict:
        new_value = {}
        from_state = current_value[1]
        days = (to_state - from_state).days
        for currency, value in current_value[0].items():
            new_value[currency] = value * (1 + (self.rate / (365 if self.annual else 1))) ** days

        return new_value


@gs_dataclass(alias_generator=None, repr=True)
class DataCashAccrualModel(CashAccrualModel):
    data_source: Polymorphic[DataSource] | None = None
    annual: bool | None = True
    class_type: str | None = static('data_cash_accrual_model')

    def get_accrued_value(self, current_value, to_state) -> dict:
        new_value = {}
        from_state = current_value[1]
        days = (to_state - from_state).days
        rate = self.data_source.get_data(from_state)
        for currency, value in current_value[0].items():
            new_value[currency] = value * (1 + (rate / (365 if self.annual else 1))) ** days
        return new_value


ois_fixings = {}


@gs_dataclass(alias_generator=None, repr=True)
class OisFixingCashAccrualModel(CashAccrualModel):
    start_date: DateOrTenor | None = '-1y'
    end_date: DateOrTenor | None = dt.date.today()
    class_type: str | None = static('ois_fixing_cash_accrual_model')

    def get_accrued_value(self, current_value, to_state) -> dict:
        for currency in current_value[0].keys():
            if currency not in ois_fixings:
                start_date = (
                    self.start_date
                    if isinstance(self.start_date, dt.date)
                    else RelativeDate(self.start_date.lower()).apply_rule()
                )
                start_date = start_date - dt.timedelta(days=7)
                swap = IRSwap(
                    notional_currency=currency,
                    floating_rate_frequency='1b',
                    effective_date=start_date,
                    termination_date=self.end_date
                    if isinstance(self.end_date, dt.date)
                    else RelativeDate(self.end_date.lower()).apply_rule(),
                    floating_rate_option='OIS',
                )
                with PricingContext():
                    result = swap.calc(Cashflows)

                ois_fixings[currency] = GenericDataSource(
                    result.result()[result.result()['payment_type'] == 'Flt'].set_index(['accrual_start_date'])['rate'],
                    MissingDataStrategy.fill_forward,
                )
            ds_accrual_model = DataCashAccrualModel(ois_fixings[currency], True)
            return ds_accrual_model.get_accrued_value(current_value, to_state)


def fx_pnl_definition() -> PnlDefinition:
    """PnlDefinition for FX options that matches BasicBacktestRequest PnL measures.

    Produces cumulative PNL_delta, PNL_gamma, and VegaPnL series equivalent to
    the hardcoded formulas in GenericEngineBasicBacktestRunner.
    """
    return PnlDefinition(
        attributes=[
            PnlAttribute(
                attribute_name='PNL_delta',
                attribute_metric=FXDeltaLocalCcy,
                market_data_metric=FXSpot,
                scaling_factor=1.0,
                second_order=False,
            ),
            PnlAttribute(
                attribute_name='PNL_gamma',
                attribute_metric=FXGammaLocalCcy,
                market_data_metric=FXSpot,
                scaling_factor=1.0,
                second_order=True,
            ),
            PnlAttribute(
                attribute_name='VegaPnL',
                attribute_metric=FXVegaLocalCcy,
                market_data_metric=FXAnnualImpliedVol,
                scaling_factor=100.0,
                second_order=False,
            ),
        ]
    )
