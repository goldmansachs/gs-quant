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

from typing import Annotated

from gs_quant.backtests.backtest_objects import CashAccrualModel
from gs_quant.backtests.backtest_utils import Listed, NamedPriceables, make_list
from gs_quant.backtests.triggers import Trigger
from gs_quant.base import Polymorphic, _KeepsNones, gs_dataclass


def _backtest_engines():
    from gs_quant.backtests.equity_vol_engine import EquityVolEngine
    from gs_quant.backtests.generic_engine import GenericEngine
    from gs_quant.backtests.predefined_asset_engine import PredefinedAssetEngine

    return [GenericEngine(), PredefinedAssetEngine(), EquityVolEngine()]


@gs_dataclass(alias_generator=None, repr=True)
class Strategy(_KeepsNones):
    """
    A strategy object on which one may run a backtest
    """

    initial_portfolio: NamedPriceables | None = None
    triggers: Annotated[tuple[Polymorphic[Trigger], ...], Listed] | None = None
    cash_accrual: Polymorphic[CashAccrualModel] | None = None
    risks = None

    def __post_init__(self):
        if not isinstance(self.initial_portfolio, dict):
            self.initial_portfolio = make_list(self.initial_portfolio)
        self.triggers = make_list(self.triggers)
        self.risks = self.get_risks()

    def get_risks(self):
        risk_list = []
        for t in self.triggers:
            risk_list += t.risks if t.risks is not None else []
        return risk_list

    def get_available_engines(self):
        return [engine for engine in _backtest_engines() if engine.supports_strategy(self)]
