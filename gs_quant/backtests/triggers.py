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
"""

import dataclasses
import datetime as dt
from enum import Enum
from typing import Annotated, ClassVar, Optional, Union

from pydantic import field_validator

from gs_quant.backtests.actions import (
    Action,
    AddScaledTradeAction,
    AddScaledTradeActionInfo,
    AddTradeAction,
    AddTradeActionInfo,
    HedgeAction,
    HedgeActionInfo,
)
from gs_quant.backtests.backtest_objects import BackTest, PredefinedAssetBacktest
from gs_quant.backtests.backtest_utils import (
    CalcType,
    DatesOrDateTimes,
    Listed,
    RiskMeasureCodec,
    TransformerCodec,
    _BacktestFamily,
    make_list,
)
from gs_quant.backtests.data_sources import DataSource, GsDataSource
from gs_quant.base import Polymorphic, _subclasses_breadth_first, gs_dataclass, static
from gs_quant.data import Dataset
from gs_quant.datetime.relative_date import RelativeDateSchedule
from gs_quant.json_convertors import Date, Time


class TriggerDirection(Enum):
    ABOVE = 1
    BELOW = 2
    EQUAL = 3


class AggType(Enum):
    ALL_OF = 1
    ANY_OF = 2


@gs_dataclass(alias_generator=None, repr=True)
class TriggerRequirements(_BacktestFamily):
    _discriminator = {'class_type': 'class_type'}

    @staticmethod
    def sub_classes():
        return tuple(_subclasses_breadth_first(TriggerRequirements))

    def get_trigger_times(self):
        return []

    @property
    def calc_type(self):
        return CalcType.simple


@dataclasses.dataclass
class TriggerInfo(object):
    triggered: bool
    info_dict: Optional[dict] = None

    def __eq__(self, other):
        return self.triggered is other

    def __bool__(self):
        return self.triggered


def check_barrier(direction, test_value, trigger_level) -> TriggerInfo:
    if direction == TriggerDirection.ABOVE:
        if test_value > trigger_level:
            return TriggerInfo(True)
    elif direction == TriggerDirection.BELOW:
        if test_value < trigger_level:
            return TriggerInfo(True)
    else:
        if test_value == trigger_level:
            return TriggerInfo(True)
    return TriggerInfo(False)


@gs_dataclass(alias_generator=None, repr=True)
class PeriodicTriggerRequirements(TriggerRequirements):
    _drops_none: ClassVar[frozenset[str]] = frozenset({'start_date', 'end_date', 'frequency', 'calendar'})
    start_date: Date | None = None
    end_date: Date | None = None
    frequency: str | None = None
    calendar: tuple[Date, ...] | None = None
    trigger_dates = []
    class_type: str | None = static('periodic_trigger_requirements')

    def get_trigger_times(self) -> [dt.date]:
        if not self.trigger_dates:
            self.trigger_dates = RelativeDateSchedule(
                self.frequency.lower(), self.start_date, self.end_date
            ).apply_rule(holiday_calendar=self.calendar)
        return self.trigger_dates

    def has_triggered(self, state: dt.date, backtest: BackTest = None) -> TriggerInfo:
        if not self.trigger_dates:
            self.get_trigger_times()
        if state in self.trigger_dates:
            next_state = None
            if self.trigger_dates.index(state) != len(self.trigger_dates) - 1:
                next_state = self.trigger_dates[self.trigger_dates.index(state) + 1]
            return TriggerInfo(
                True,
                {
                    AddTradeAction: AddTradeActionInfo(scaling=None, next_schedule=next_state),
                    AddScaledTradeAction: AddScaledTradeActionInfo(next_schedule=next_state),
                    HedgeAction: HedgeActionInfo(next_schedule=next_state),
                },
            )
        return TriggerInfo(False)


@gs_dataclass(alias_generator=None, repr=True)
class IntradayTriggerRequirements(TriggerRequirements):
    _drops_none: ClassVar[frozenset[str]] = frozenset({'start_time', 'end_time', 'frequency'})
    start_time: Time | None = None
    end_time: Time | None = None
    frequency: float | None = None
    class_type: str | None = static('intraday_trigger_requirements')

    def __post_init__(self):
        # generate all the trigger times
        self._trigger_times = []
        time = self.start_time
        while time <= self.end_time:
            self._trigger_times.append(time)
            time = (dt.datetime.combine(dt.date.today(), time) + dt.timedelta(minutes=self.frequency)).time()

    def get_trigger_times(self):
        return self._trigger_times

    def has_triggered(self, state: Union[dt.date, dt.datetime], backtest: BackTest = None) -> TriggerInfo:
        return TriggerInfo(state.time() in self._trigger_times)


@gs_dataclass(alias_generator=None, repr=True)
class MktTriggerRequirements(TriggerRequirements):
    _drops_none: ClassVar[frozenset[str]] = frozenset({'trigger_level', 'direction'})
    data_source: Polymorphic[DataSource] | None = None
    trigger_level: float | None = None
    direction: TriggerDirection | None = None
    class_type: str | None = static('mkt_trigger_requirements')

    def has_triggered(self, state: dt.date, backtest: BackTest = None) -> TriggerInfo:
        data_value = self.data_source.get_data(state)
        try:
            triggered = check_barrier(self.direction, data_value, self.trigger_level)
        except TypeError:
            raise RuntimeError(f'unable to determine trigger state on {str(state)}, data value was {data_value}')
        return triggered


@gs_dataclass(alias_generator=None, repr=True)
class RiskTriggerRequirements(TriggerRequirements):
    _drops_none: ClassVar[frozenset[str]] = frozenset({'trigger_level', 'direction', 'risk_transformation'})
    risk: RiskMeasureCodec | None = None
    trigger_level: float | None = None
    direction: TriggerDirection | None = None
    risk_transformation: TransformerCodec | None = None
    class_type: str | None = static('risk_trigger_requirements')

    def has_triggered(self, state: dt.date, backtest: BackTest = None) -> TriggerInfo:
        if state not in backtest.results:
            return TriggerInfo(False)
        if self.risk_transformation is None:
            risk_value = backtest.results[state][self.risk].aggregate()
        else:
            risk_value = (
                backtest.results[state][self.risk]
                .transform(risk_transformation=self.risk_transformation)
                .aggregate(allow_mismatch_risk_keys=True)
            )
        return check_barrier(self.direction, risk_value, self.trigger_level)

    @property
    def calc_type(self):
        return CalcType.path_dependent


@gs_dataclass(alias_generator=None, repr=True)
class AggregateTriggerRequirements(TriggerRequirements):
    _drops_none: ClassVar[frozenset[str]] = frozenset({'aggregate_type'})
    triggers: tuple[Polymorphic[TriggerRequirements], ...] | None = None
    aggregate_type: AggType | None = AggType.ALL_OF
    class_type: str | None = static('aggregate_trigger_requirements')

    @field_validator('triggers', mode='before')
    @classmethod
    def _requirements_of_triggers(cls, value):
        if value is not None and all(isinstance(v, Trigger) for v in value):
            return tuple(v.trigger_requirements for v in value)
        return value

    def has_triggered(self, state: dt.date, backtest: BackTest = None) -> TriggerInfo:
        info_dict = {}
        if self.aggregate_type == AggType.ALL_OF:
            for trigger in self.triggers:
                t_info = trigger.has_triggered(state, backtest)
                if not t_info:
                    return TriggerInfo(False)
                else:
                    if t_info.info_dict:
                        info_dict.update(t_info.info_dict)
            return TriggerInfo(True, info_dict)
        elif self.aggregate_type == AggType.ANY_OF:
            triggered = False
            for trigger in self.triggers:
                t_info = trigger.has_triggered(state, backtest)
                if t_info:
                    triggered = True
                    if t_info.info_dict:
                        info_dict.update(t_info.info_dict)
            return TriggerInfo(True, info_dict) if triggered else TriggerInfo(False)
        else:
            raise RuntimeError(f'Unrecognised aggregation type: {self.aggregate_type}')

    @property
    def calc_type(self):
        seen_types = set()
        for trigger in self.triggers:
            seen_types.add(trigger.calc_type)

        if CalcType.path_dependent in seen_types:
            return CalcType.path_dependent
        elif CalcType.semi_path_dependent in seen_types:
            return CalcType.semi_path_dependent
        else:
            return CalcType.simple


@gs_dataclass(alias_generator=None, repr=True)
class NotTriggerRequirements(TriggerRequirements):
    trigger: Polymorphic[TriggerRequirements] | None = None
    class_type: str | None = static('not_trigger_requirements')

    @field_validator('trigger', mode='before')
    @classmethod
    def _requirements_of_trigger(cls, value):
        return value.trigger_requirements if isinstance(value, Trigger) else value

    def has_triggered(self, state: dt.date, backtest: BackTest = None) -> TriggerInfo:
        t_info = self.trigger.has_triggered(state, backtest)
        if t_info:
            return TriggerInfo(False)
        else:
            return TriggerInfo(True)


@gs_dataclass(alias_generator=None, repr=True)
class DateTriggerRequirements(TriggerRequirements):
    _drops_none: ClassVar[frozenset[str]] = frozenset({'dates', 'entire_day'})
    dates: DatesOrDateTimes | None = None
    entire_day: bool | None = False
    class_type: str | None = static('date_trigger_requirements')
    dates_from_datetimes = []

    def __post_init__(self):
        self.dates_from_datetimes = (
            [d.date() if isinstance(d, dt.datetime) else d for d in self.dates] if self.entire_day else None
        )

    def has_triggered(self, state: Union[dt.date, dt.datetime], backtest: BackTest = None) -> TriggerInfo:
        if self.entire_day:
            dates = sorted(self.dates_from_datetimes)
            if isinstance(state, dt.datetime):
                state = state.date()
        else:
            dates = sorted(self.dates)
        if state in dates:
            next_state = None
            if dates.index(state) < len(dates) - 1:
                next_state = dates[dates.index(state) + 1]
            return TriggerInfo(
                True,
                {
                    AddTradeAction: AddTradeActionInfo(scaling=None, next_schedule=next_state),
                    AddScaledTradeAction: AddScaledTradeActionInfo(next_schedule=next_state),
                    HedgeAction: HedgeActionInfo(next_schedule=next_state),
                },
            )
        return TriggerInfo(False)

    def get_trigger_times(self):
        return self.dates_from_datetimes or self.dates


@gs_dataclass(alias_generator=None, repr=True)
class PortfolioTriggerRequirements(TriggerRequirements):
    _drops_none: ClassVar[frozenset[str]] = frozenset({'data_source', 'trigger_level', 'direction'})
    data_source: str | None = None
    trigger_level: float | None = None
    direction: TriggerDirection | None = None
    class_type: str | None = static('portfolio_trigger_requirements')

    def has_triggered(self, state: dt.date, backtest: BackTest = None) -> TriggerInfo:
        if self.data_source == 'len':
            value = len(backtest.portfolio_dict)
            if self.direction == TriggerDirection.ABOVE:
                if value > self.trigger_level:
                    return TriggerInfo(True)
            elif self.direction == TriggerDirection.BELOW:
                if value < self.trigger_level:
                    return TriggerInfo(True)
            else:
                if value == self.trigger_level:
                    return TriggerInfo(True)
        return TriggerInfo(False)


@gs_dataclass(alias_generator=None, repr=True)
class MeanReversionTriggerRequirements(TriggerRequirements):
    _drops_none: ClassVar[frozenset[str]] = frozenset({'z_score_bound', 'rolling_mean_window', 'rolling_std_window'})
    data_source: Polymorphic[DataSource] | None = None
    z_score_bound: float | None = None
    rolling_mean_window: int | None = None
    rolling_std_window: int | None = None
    current_position = 0
    class_type: str | None = static('mean_reversion_trigger_requirements')

    def has_triggered(self, state: dt.date, backtest: BackTest = None) -> TriggerInfo:
        rolling_mean = self.data_source.get_data_range(state, self.rolling_mean_window).mean()
        rolling_std = self.data_source.get_data_range(state, self.rolling_std_window).std()
        current_price = self.data_source.get_data(state)
        if self.current_position == 0:
            if abs((current_price - rolling_mean) / rolling_std) > self.z_score_bound:
                if current_price > rolling_mean:
                    self.current_position = -1
                    return TriggerInfo(True, {AddTradeAction: AddTradeActionInfo(scaling=-1, next_schedule=None)})
                else:
                    self.current_position = 1
                    return TriggerInfo(True, {AddTradeAction: AddTradeActionInfo(scaling=1, next_schedule=None)})
        elif self.current_position == 1:
            if current_price > rolling_mean:
                self.current_position = 0
                return TriggerInfo(True, {AddTradeAction: AddTradeActionInfo(scaling=-1, next_schedule=None)})
        elif self.current_position == -1:
            if current_price < rolling_mean:
                self.current_position = 0
                return TriggerInfo(True, {AddTradeAction: AddTradeActionInfo(scaling=1, next_schedule=None)})
        else:
            raise RuntimeWarning(f'unexpected current position: {self.current_position}')
        return TriggerInfo(False)


@gs_dataclass(alias_generator=None, repr=True)
class TradeCountTriggerRequirements(TriggerRequirements):
    _drops_none: ClassVar[frozenset[str]] = frozenset({'trade_count', 'direction'})
    trade_count: float | None = None
    direction: TriggerDirection | None = None
    class_type: str | None = static('trade_count_requirements')

    def has_triggered(self, state: dt.date, backtest: BackTest = None) -> TriggerInfo:
        value = len(backtest.portfolio_dict.get(state, []))
        if self.direction == TriggerDirection.ABOVE:
            if value > self.trade_count:
                return TriggerInfo(True)
        elif self.direction == TriggerDirection.BELOW:
            if value < self.trade_count:
                return TriggerInfo(True)
        else:
            if value == self.trade_count:
                return TriggerInfo(True)
        return TriggerInfo(False)

    @property
    def calc_type(self):
        return CalcType.path_dependent


@gs_dataclass(alias_generator=None, repr=True)
class EventTriggerRequirements(TriggerRequirements):
    _drops_none: ClassVar[frozenset[str]] = frozenset({'event_name', 'country', 'currency', 'source', 'start', 'end'})
    event_name: str | None = None
    offset_days: int | None = 0
    # Calendar filters. All optional so historical single-arg callers still
    # work, but strongly recommended: shared eventNames like 'CPI' or
    # 'Interest Rate Decision' repeat across regions/sources, and an
    # unfiltered scan of MACRO_EVENTS_CALENDAR from 2000-01-01 times out.
    country: str | None = None
    currency: str | None = None
    source: str | tuple[str, ...] | None = None
    start: Date | None = None
    end: Date | None = None
    data_source: Polymorphic[DataSource] | None = None
    class_type: str | None = static('event_requirements')
    trigger_dates = []

    def __post_init__(self):
        if self.data_source is None:
            self.data_source = GsDataSource(data_set='MACRO_EVENTS_CALENDAR', asset_id=None, value_header='eventName')

    def get_trigger_times(self) -> [dt.date]:
        if not self.trigger_dates:
            kwargs = {'eventName': self.event_name}
            if self.country:
                kwargs['country'] = self.country
            if self.currency:
                kwargs['currency'] = self.currency
            if self.source:
                kwargs['source'] = [self.source] if isinstance(self.source, str) else self.source
            # Window bounds go through get_data's positional (start, end) via
            # the GsDataSource wrapper. When either bound is set we pass both
            # so the dataset query is fully constrained.
            if self.start is not None or self.end is not None:
                kwargs['start'] = self.start
                kwargs['end'] = self.end
            self.trigger_dates = [
                d.date() + dt.timedelta(days=self.offset_days) for d in self.data_source.get_data(None, **kwargs).index
            ]
        return self.trigger_dates

    def has_triggered(self, state: dt.date, backtest: BackTest = None) -> TriggerInfo:
        dates = sorted(self.trigger_dates)
        if state in dates:
            next_state = None
            if dates.index(state) < len(dates) - 1:
                next_state = dates[dates.index(state) + 1]
            return TriggerInfo(
                True,
                {
                    AddTradeAction: AddTradeActionInfo(scaling=None, next_schedule=next_state),
                    AddScaledTradeAction: AddScaledTradeActionInfo(next_schedule=next_state),
                    HedgeAction: HedgeActionInfo(next_schedule=next_state),
                },
            )
        return TriggerInfo(False)

    @staticmethod
    def list_events(currency: str, start=Optional[dt.datetime], end=Optional[dt.datetime], **kwargs):
        kwargs['currency'] = currency
        dataset = Dataset('MACRO_EVENTS_CALENDAR')
        return dataset.get_data(start, end, **kwargs)['eventName'].unique()


@gs_dataclass(alias_generator=None, repr=True)
class Trigger(_BacktestFamily):
    _discriminator = {'class_type': 'class_type'}
    _drops_none: ClassVar[frozenset[str]] = frozenset({'trigger_requirements'})
    trigger_requirements: Polymorphic[TriggerRequirements] | None = None
    actions: Annotated[tuple[Polymorphic[Action], ...], Listed] | None = None

    @staticmethod
    def sub_classes():
        return tuple(_subclasses_breadth_first(Trigger))

    def __post_init__(self):
        self.actions = make_list(self.actions)

    def has_triggered(self, state: dt.date, backtest: BackTest = None) -> TriggerInfo:
        """
        implemented by sub classes
        :param state:
        :param backtest:
        :return:
            TriggerInfo containing a bool indication of whether the trigger has triggered and optionally info
            in the form of a dictionary of action type to object info understood by that action.
        """
        return self.trigger_requirements.has_triggered(state, backtest)

    def get_trigger_times(self):
        return self.trigger_requirements.get_trigger_times()

    @property
    def calc_type(self):
        return self.trigger_requirements.calc_type

    @property
    def risks(self):
        return [x.risk for x in make_list(self.actions) if x.risk is not None]


@gs_dataclass(alias_generator=None, repr=True)
class PeriodicTrigger(Trigger):
    trigger_requirements: PeriodicTriggerRequirements | None = None
    _trigger_dates = None
    class_type: str | None = static('periodic_trigger')


@gs_dataclass(alias_generator=None, repr=True)
class IntradayPeriodicTrigger(Trigger):
    trigger_requirements: IntradayTriggerRequirements | None = None
    class_type: str | None = static('intraday_periodic_trigger')


@gs_dataclass(alias_generator=None, repr=True)
class MktTrigger(Trigger):
    trigger_requirements: MktTriggerRequirements | None = None
    class_type: str | None = static('mkt_trigger')


@gs_dataclass(alias_generator=None, repr=True)
class StrategyRiskTrigger(Trigger):
    trigger_requirements: RiskTriggerRequirements | None = None
    class_type: str | None = static('strategy_risk_trigger')

    @property
    def risks(self):
        return [x.risk for x in make_list(self.actions) if x.risk is not None] + [self.trigger_requirements.risk]


@gs_dataclass(alias_generator=None, repr=True)
class AggregateTrigger(Trigger):
    trigger_requirements: AggregateTriggerRequirements | None = None
    class_type: str | None = static('aggregate_trigger')


@gs_dataclass(alias_generator=None, repr=True)
class NotTrigger(Trigger):
    trigger_requirements: NotTriggerRequirements | None = None
    class_type: str | None = static('not_trigger')


@gs_dataclass(alias_generator=None, repr=True)
class DateTrigger(Trigger):
    trigger_requirements: DateTriggerRequirements | None = None
    class_type: str | None = static('date_trigger')


@gs_dataclass(alias_generator=None, repr=True)
class PortfolioTrigger(Trigger):
    trigger_requirements: PortfolioTriggerRequirements | None = None
    class_type: str | None = static('portfolio_trigger')


@gs_dataclass(alias_generator=None, repr=True)
class MeanReversionTrigger(Trigger):
    trigger_requirements: MeanReversionTriggerRequirements | None = None
    class_type: str | None = static('mean_reversion_trigger')


@gs_dataclass(alias_generator=None, repr=True)
class TradeCountTrigger(Trigger):
    trigger_requirements: TradeCountTriggerRequirements | None = None
    class_type: str | None = static('trade_count_trigger')


@gs_dataclass(alias_generator=None, repr=True)
class EventTrigger(Trigger):
    trigger_requirements: EventTriggerRequirements | None = None
    class_type: str | None = static('event_trigger')


@gs_dataclass(alias_generator=None, repr=True)
class OrdersGeneratorTrigger(Trigger):
    """Base class for triggers used with the PredefinedAssetEngine."""

    def __post_init__(self):
        if not self.actions:
            self.actions = [Action()]
        super().__post_init__()

    def get_trigger_times(self) -> list:
        """
        Returns the set of times when orders can be generated e.g. every 30 min
        :return: list
        """
        raise RuntimeError('get_trigger_times must be implemented by subclass')

    def generate_orders(self, state: dt.datetime, backtest: PredefinedAssetBacktest = None) -> list:
        """
        Returns the orders generated at state
        :param state: the time when orders are generated
        :param backtest: the backtest, used to access the holdings and orders generated so far
        :return: list
        """
        raise RuntimeError('generate_orders must be implemented by subclass')

    def has_triggered(self, state: dt.datetime, backtest: PredefinedAssetBacktest = None) -> TriggerInfo:
        """
        Calls generate_orders if state is among the trigger times
        :param state: the time of the trigger
        :param backtest: the backtest, used to access the holdings and orders generated so far
        :return: list
        """
        if state.time() not in self.get_trigger_times():
            return TriggerInfo(False)
        else:
            orders = self.generate_orders(state, backtest)
            return TriggerInfo(True, {type(a): orders for a in self.actions}) if len(orders) else TriggerInfo(False)
