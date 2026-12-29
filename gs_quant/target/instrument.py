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

from __future__ import annotations

from gs_quant.common import *
from gs_quant.base import gs_dataclass, name_field, renamed, static
from gs_quant.instrument.core import Instrument
from gs_quant.json_convertors import Date, DateOrTenor, FloatOrStr


@gs_dataclass
class EqSyntheticDateInfo(Instrument):
    date: str | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.SyntheticDateInfo, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqSyntheticOETTerms(Instrument):
    client_fee: str | None = None
    client_notice: str | None = None
    client_terms: str | None = None
    client_fee_at: float | None = None
    firm_fee: str | None = None
    firm_notice: str | None = None
    firm_terms: str | None = None
    firm_fee_at: float | None = None
    oet_type: str | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.SyntheticOETTerms, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXCorrelationSwapLeg(Instrument):
    pair: str | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.CorrelationSwapLeg, alias='type')
    name: str | None = name_field()


@gs_dataclass
class AssetRef(Instrument):
    buy_sell: BuySell | None = None
    product_code: ProductCode | None = None
    size: float | None = None
    asset_id: str | None = None
    number_of_options: float | None = None
    asset_class: AssetClass | None = static(AssetClass.Cross_Asset)
    type_: AssetType | None = static(AssetType.Any, alias='type')
    name: str | None = name_field()


@gs_dataclass
class Bond(Instrument):
    buy_sell: BuySell | None = None
    identifier: str | None = None
    identifier_type: UnderlierType | None = None
    size: float | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    asset_class: AssetClass | None = static(AssetClass.Cross_Asset)
    type_: AssetType | None = static(AssetType.Bond, alias='type')
    name: str | None = name_field()


@gs_dataclass
class Cash(Instrument):
    currency: Currency | None = None
    payment_date: Date | None = None
    notional_amount: FloatOrStr | None = None
    asset_class: AssetClass | None = static(AssetClass.Cash)
    type_: AssetType | None = static(AssetType.Cash, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CommodIndexSwap(Instrument):
    index: str | None = None
    quantity: FloatOrStr | None = None
    quantity_unit: str | None = None
    settlement_days: int | None = None
    settlement_days_after: str | None = None
    settlement_days_type: str | None = None
    effective_date: DateOrTenor | None = None
    termination_date: DateOrTenor | None = None
    buy_sell: BuySell | None = None
    reset_frequency: str | None = None
    reset_day: int | None = None
    reset_frequency_multiplier: int | None = None
    index_name_source: str | None = None
    execution_method_name: str | None = None
    execution_method_start_time: str | None = None
    execution_method_end_time: str | None = None
    execution_method_location: str | None = None
    reinvestment_flag: YesNo | None = None
    asset_class: AssetClass | None = static(AssetClass.Commod)
    type_: AssetType | None = static(AssetType.IndexSwap, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CommodListedOptionPeriod(Instrument):
    contract: DateOrTenor | None = None
    quantity: FloatOrStr | None = None
    asset_class: AssetClass | None = static(AssetClass.Commod)
    type_: AssetType | None = static(AssetType.ListedOptionPeriod, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CommodListedSwapPeriod(Instrument):
    contract: DateOrTenor | None = None
    quantity: FloatOrStr | None = None
    asset_class: AssetClass | None = static(AssetClass.Commod)
    type_: AssetType | None = static(AssetType.ListedSwapPeriod, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CommodOTCOptionPeriod(Instrument):
    start: DateOrTenor | None = None
    end: DateOrTenor | None = None
    contract: str | None = None
    quantity: FloatOrStr | None = None
    asset_class: AssetClass | None = static(AssetClass.Commod)
    type_: AssetType | None = static(AssetType.OptionPeriod, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CommodOTCSwapLeg(Instrument):
    fixing_currency: CurrencyName | None = None
    leg_description: str | None = None
    contract: str | None = None
    fixing_currency_source: str | None = None
    underlier: str | None = None
    quantity_multiplier: int | None = None
    fixed_price: FloatOrStr | None = None
    asset_class: AssetClass | None = static(AssetClass.Commod)
    type_: AssetType | None = static(AssetType.SwapLeg, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CommodOTCSwapPeriod(Instrument):
    start: DateOrTenor | None = None
    end: DateOrTenor | None = None
    quantity: FloatOrStr | None = None
    asset_class: AssetClass | None = static(AssetClass.Commod)
    type_: AssetType | None = static(AssetType.SwapPeriod, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CommodPhysicalForwardSeries(Instrument):
    strategy: str | None = None
    delivery_dates: tuple[DateOrTenor | None, ...] | None = None
    delivery_locations: tuple[str | None, ...] | None = None
    fixing_dates: tuple[DateOrTenor | None, ...] | None = None
    forward_types: tuple[str | None, ...] | None = None
    fixing_sources: tuple[str | None, ...] | None = None
    underlier_short_names: tuple[str | None, ...] | None = None
    reference_quantity_unit: str | None = None
    quantity_units: tuple[str | None, ...] | None = None
    quantities: tuple[str | None, ...] | None = None
    fixed_price_currencies: tuple[str | None, ...] | None = None
    product_group: ProductGroup | None = None
    buy_sell: BuySell | None = None
    asset_class: AssetClass | None = static(AssetClass.Commod)
    type_: AssetType | None = static(AssetType.PhysicalForwardSeries, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CommodSwapData(Instrument):
    commodity: str | None = None
    quantity: FloatOrStr | None = None
    contract: str | None = None
    fixing_currency_source: str | None = None
    start: DateOrTenor | None = None
    floating_type: str | None = None
    number_of_periods: int | None = None
    quantity_unit: str | None = None
    fixed_price: FloatOrStr | None = None
    settlement: str | None = None
    fixing_currency: str | None = None
    fixed_price_unit: str | None = None
    commodity_reference_price: str | None = None
    end: DateOrTenor | None = None
    quantity_period: Period | None = None
    strategy: str | None = None
    buy_sell: BuySell | None = None
    buy_sells: tuple[str | None, ...] | None = None
    underlier_short_name: str | None = None
    settlement_days: FloatOrStr | None = None
    settlement_days_type: str | None = None
    settlement_days_from: str | None = None
    settlement_frequency: str | None = None
    currency_summary: CurrencyName | None = None
    native_quantity_unit: str | None = None
    asset_class: AssetClass | None = static(AssetClass.Commod)
    type_: AssetType | None = static(AssetType.SwapData, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqAsianOption(Instrument):
    underlier: FloatOrStr | None = None
    expiration_date: DateOrTenor | None = None
    strike_price: FloatOrStr | None = None
    option_style: OptionStyle | None = None
    number_of_options: FloatOrStr | None = None
    valuation_time: str | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    buy_sell: BuySell | None = None
    holiday_calendar: str | None = None
    premium_currency: Currency | None = None
    notional: FloatOrStr | None = None
    denominated: Currency | None = None
    payment_holidays: Currency | None = None
    composite_ccy: Currency | None = None
    accumstart_date: DateOrTenor | None = None
    margin_id: str | None = None
    fx_data_source: str | None = None
    termination_date_bdc: str | None = None
    observation_date_bdc: str | None = None
    averaging_date_disruption: str | None = None
    strike_adjust_type: str | None = None
    use_dividend_dates: str | None = None
    include_special_div: str | None = None
    strike_weights_customized: str | None = None
    asian_performance: str | None = None
    use_contract_div: str | None = None
    use_net_divs: str | None = None
    asian_dates_customized: str | None = None
    expiry_settlement_days: str | None = None
    strike_fixing_dates_customized: str | None = None
    fixed_share: str | None = None
    asian_weights_customized: str | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.AsianOption, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqAutoroll(Instrument):
    underlier: FloatOrStr | None = None
    expiration_date: DateOrTenor | None = None
    first_fixing_date: DateOrTenor | None = None
    last_fixing_date: DateOrTenor | None = None
    fixing_frequency: str | None = None
    trigger_level: float | None = None
    buffer_level: float | None = None
    local_return_cap: float | None = None
    upside_leverage: float | None = None
    initial_fixing_override: float | None = None
    apply_trigger_level_shift: str | None = None
    trigger_level_shift: float | None = None
    notional: FloatOrStr | None = None
    business_day_calendar: str | None = None
    payment_currency: Currency | None = None
    settlement_delay: str | None = None
    underlier_type: UnderlierType | None = None
    buy_sell: BuySell | None = None
    premium: float | None = None
    premium_payment_date: DateOrTenor | None = None
    premium_currency: Currency | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.Autoroll, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqBarrier(Instrument):
    underlier: FloatOrStr | None = None
    buy_sell: BuySell | None = None
    option_type: OptionType | None = None
    expiration_date: DateOrTenor | None = None
    strike_price: FloatOrStr | None = None
    barrier_start_date: DateOrTenor | None = None
    barrier_end_date: DateOrTenor | None = None
    barrier_level: FloatOrStr | None = None
    knock_up_or_down: UpDown | None = None
    barrier_frequency: str | None = None
    knock_in_or_out: InOut | None = None
    number_of_options: float | None = None
    multiplier: float | None = None
    premium: FloatOrStr | None = None
    premium_settlement_date: DateOrTenor | None = None
    currency: str | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.Barrier, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqBinary(Instrument):
    underlier: FloatOrStr | None = None
    underlier_type: UnderlierType | None = None
    buy_sell: BuySell | None = None
    option_type: OptionType | None = None
    expiration_date: DateOrTenor | None = None
    settlement_date: DateOrTenor | None = None
    strike_price: FloatOrStr | None = None
    notional_amount: FloatOrStr | None = None
    currency: str | None = None
    premium: FloatOrStr | None = None
    premium_settlement_date: DateOrTenor | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.Binary, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqCliquet(Instrument):
    return_style: ReturnStyle | None = ReturnStyle.Rate_of_Return
    last_valuation_date: Date | None = None
    notional_amount: FloatOrStr | None = None
    underlier_type: UnderlierType | None = None
    underlier: FloatOrStr | None = None
    payment_frequency: PaymentFrequency | None = PaymentFrequency.Maturity
    global_cap: float | None = 1000000.0
    first_valuation_date: Date | None = None
    currency: Currency | None = None
    global_floor: float | None = -1000000.0
    strike_price: float | None = None
    return_type: ReturnType | None = ReturnType.Sum
    valuation_period: str | None = None
    expiration_date: DateOrTenor | None = None
    premium: float | None = 0.0
    buy_sell: BuySell | None = None
    number_of_options: FloatOrStr | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.Cliquet, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqContractDivOption(Instrument):
    underlier: FloatOrStr | None = None
    expiration_date: DateOrTenor | None = None
    strike_price: FloatOrStr | None = None
    option_type: OptionType | None = None
    option_style: OptionStyle | None = None
    number_of_options: FloatOrStr | None = None
    exchange: str | None = None
    multiplier: float | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    premium: float | None = 0.0
    premium_payment_date: DateOrTenor | None = None
    valuation_time: ValuationTime | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    underlier_type: UnderlierType | None = None
    buy_sell: BuySell | None = None
    premium_currency: Currency | None = None
    trade_as: TradeAs | None = None
    future_contract: str | None = None
    underlier_currency: Currency | None = None
    premium_settlement_date: DateOrTenor | None = None
    expiry_settlement_days: str | None = None
    expiry_settle_date: str | None = None
    accum_start_date: DateOrTenor | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.ContractDivOption, alias='type')
    name: str | None = name_field()

    def scale_in_place(self, scaling: float | None = None, check_resolved: bool = True):
        if scaling is None or scaling == 1:
            return
        if self.unresolved is None:
            if check_resolved:
                raise RuntimeError('Can only scale resolved instruments')
            if self.number_of_options is None or self.buy_sell is None:
                raise RuntimeError('Can only scale unresolved instruments with the buysell and primary size fields set')
            if any(a is not None and not isinstance(a, (int, float)) for a in [self.number_of_options]):
                raise RuntimeError('All specified size fields must be numeric')
        self.number_of_options *= abs(scaling)

        if scaling < 0:
            flip_dict = {BuySell.Buy: BuySell.Sell, BuySell.Sell: BuySell.Buy}
            self.buy_sell = flip_dict[self.buy_sell]
            
        return


@gs_dataclass
class EqConvertibleBond(Instrument):
    underlier: FloatOrStr | None = None
    underlier_type: UnderlierType | None = None
    premium_settlement_date: DateOrTenor | None = None
    ref_currency: Currency | None = None
    buy_sell: BuySell | None = None
    quantity: float | None = None
    isin: str | None = None
    premium_currency: Currency | None = None
    denominated: Currency | None = None
    multiplier: float | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.Convertible, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqDigital(Instrument):
    underlier: FloatOrStr | None = None
    expiration_date: DateOrTenor | None = None
    strike_price: FloatOrStr | None = None
    option_type: OptionType | None = None
    option_style: OptionStyle | None = None
    number_of_options: FloatOrStr | None = None
    exchange: str | None = None
    multiplier: float | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    premium: float | None = 0.0
    premium_payment_date: DateOrTenor | None = None
    valuation_time: ValuationTime | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    underlier_type: UnderlierType | None = None
    buy_sell: BuySell | None = None
    premium_currency: Currency | None = None
    trade_as: TradeAs | None = None
    future_contract: str | None = None
    underlier_currency: Currency | None = None
    premium_settlement_date: DateOrTenor | None = None
    expiry_settlement_days: str | None = None
    expiry_settle_date: str | None = None
    binary_position: str | None = None
    binary_width_bps: float | None = None
    denominated: Currency | None = None
    payment_style: str | None = None
    strict_barrier: str | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.Digital, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqForward(Instrument):
    underlier: FloatOrStr | None = None
    underlier_type: UnderlierType | None = None
    expiration_date: DateOrTenor | None = None
    forward_price: float | None = None
    number_of_shares: int | None = 1
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.Forward, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqForwardVarianceSwap(Instrument):
    underlier: FloatOrStr | None = None
    underlier_type: UnderlierType | None = None
    expiration_date: DateOrTenor | None = None
    strike_price: FloatOrStr | None = None
    variance_cap: FloatOrStr | None = None
    settlement_date: DateOrTenor | None = None
    premium: FloatOrStr | None = None
    buy_sell: BuySell | None = None
    days_in_contract: float | None = None
    valuation_time: ValuationTime | None = None
    denominated: Currency | None = None
    fixing_schedule_dates: tuple[str | None, ...] | None = None
    holiday_calendar: str | None = None
    initial_date: DateOrTenor | None = None
    quantity: FloatOrStr | None = None
    initial_spot: float | None = None
    expiry_settlement_days: str | None = None
    initial_spot_valuation_time: ValuationTime | None = None
    force_forward_tradable: bool | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.ForwardVarianceSwap, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqFuture(Instrument):
    identifier: str | None = None
    identifier_type: UnderlierType | None = None
    underlier: str | None = None
    exchange: str | None = None
    premium_settlement_date: DateOrTenor | None = None
    strike_date: DateOrTenor | None = None
    multiplier: float | None = None
    expiration_date: DateOrTenor | None = None
    buy_sell: BuySell | None = None
    quantity: float | None = None
    currency: Currency | None = None
    traded_price: float | None = 0.0
    total_quantity: float | None = None
    trade_as: str | None = None
    denominated: Currency | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.Future, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqLockedLadder(Instrument):
    buy_sell: BuySell | None = None
    premium_payment_date: str | None = None
    premium_currency: Currency | None = None
    premium: float | None = 0.0
    underlier: FloatOrStr | None = None
    currency: Currency | None = None
    expiration_date: DateOrTenor | None = None
    notional_amount: FloatOrStr | None = None
    first_valuation_date: Date | None = None
    last_valuation_date: Date | None = None
    valuation_period: str | None = None
    strike_price: float | None = None
    payment_frequency: PaymentFrequency | None = PaymentFrequency.Maturity
    ladder_multipliers: tuple[float | None, ...] | None = None
    weights: tuple[float | None, ...] | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.LockedLadder, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqOption(Instrument):
    underlier: FloatOrStr | None = None
    expiration_date: DateOrTenor | None = None
    strike_price: FloatOrStr | None = None
    option_type: OptionType | None = None
    option_style: OptionStyle | None = None
    number_of_options: FloatOrStr | None = None
    exchange: str | None = None
    multiplier: float | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    premium: float | None = 0.0
    premium_payment_date: DateOrTenor | None = None
    valuation_time: ValuationTime | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    underlier_type: UnderlierType | None = None
    buy_sell: BuySell | None = None
    premium_currency: Currency | None = None
    trade_as: TradeAs | None = None
    future_contract: str | None = None
    underlier_currency: Currency | None = None
    premium_settlement_date: DateOrTenor | None = None
    expiry_settlement_days: str | None = None
    expiry_settle_date: str | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.Option, alias='type')
    name: str | None = name_field()

    def scale_in_place(self, scaling: float | None = None, check_resolved: bool = True):
        if scaling is None or scaling == 1:
            return
        if self.unresolved is None:
            if check_resolved:
                raise RuntimeError('Can only scale resolved instruments')
            if self.number_of_options is None or self.buy_sell is None:
                raise RuntimeError('Can only scale unresolved instruments with the buysell and primary size fields set')
            if any(a is not None and not isinstance(a, (int, float)) for a in [self.number_of_options]):
                raise RuntimeError('All specified size fields must be numeric')
        self.number_of_options *= abs(scaling)

        if scaling < 0:
            flip_dict = {BuySell.Buy: BuySell.Sell, BuySell.Sell: BuySell.Buy}
            self.buy_sell = flip_dict[self.buy_sell]
            
        return


@gs_dataclass
class EqOptionLeg(Instrument):
    method_of_settlement: OptionSettlementMethod | None = None
    premium_payment_date: DateOrTenor | None = None
    buy_sell: BuySell | None = None
    option_style: OptionStyle | None = None
    multiplier: float | None = None
    number_of_options: float | None = None
    settlement_date: DateOrTenor | None = None
    valuation_time: ValuationTime | None = None
    option_type: OptionType | None = None
    settlement_currency: Currency | None = None
    premium: float | None = None
    premium_currency: Currency | None = None
    trade_as: TradeAs | None = None
    exchange: str | None = None
    strike_price: FloatOrStr | None = None
    expiration_date: DateOrTenor | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.OptionLeg, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqQuantoOption(Instrument):
    underlier: FloatOrStr | None = None
    expiration_date: DateOrTenor | None = None
    strike_price: FloatOrStr | None = None
    option_type: OptionType | None = None
    number_of_options: FloatOrStr | None = None
    settlement_currency: Currency | None = None
    premium: float | None = 0.0
    valuation_time: ValuationTime | None = None
    underlier_type: UnderlierType | None = None
    buy_sell: BuySell | None = None
    premium_currency: Currency | None = None
    future_contract: str | None = None
    premium_settlement_date: DateOrTenor | None = None
    expiry_settlement_days: str | None = None
    denominated: Currency | None = None
    multiplier: float | None = None
    trade_as: TradeAs | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    exchange: str | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.QuantoOption, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqStock(Instrument):
    identifier: str | None = None
    identifier_type: UnderlierType | None = None
    buy_sell: BuySell | None = None
    traded_price: float | None = 0.0
    currency: Currency | None = None
    quantity: float | None = None
    settlement_date: Date | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.Single_Stock, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqSyntheticSchedule(Instrument):
    period: str | None = None
    delay: str | None = None
    date_rule: str | None = None
    dates: tuple[EqSyntheticDateInfo | None, ...] | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.SyntheticSchedule, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqVarianceSwap(Instrument):
    underlier: FloatOrStr | None = None
    underlier_type: UnderlierType | None = None
    expiration_date: DateOrTenor | None = None
    strike_price: FloatOrStr | None = None
    variance_cap: FloatOrStr | None = None
    settlement_date: DateOrTenor | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_settlement_date: DateOrTenor | None = None
    buy_sell: BuySell | None = None
    days_in_contract: float | None = None
    valuation_time: ValuationTime | None = None
    denominated: Currency | None = None
    fixing_schedule_dates: tuple[str | None, ...] | None = None
    holiday_calendar: str | None = None
    initial_date: DateOrTenor | None = None
    quantity: FloatOrStr | None = None
    initial_spot: float | None = None
    expiry_settlement_days: str | None = None
    initial_spot_source_flag: float | None = None
    force_forward_tradable: bool | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.VarianceSwap, alias='type')
    name: str | None = name_field()

    def scale_in_place(self, scaling: float | None = None, check_resolved: bool = True):
        if scaling is None or scaling == 1:
            return
        if self.unresolved is None:
            if check_resolved:
                raise RuntimeError('Can only scale resolved instruments')
            if self.quantity is None or self.buy_sell is None:
                raise RuntimeError('Can only scale unresolved instruments with the buysell and primary size fields set')
            if any(a is not None and not isinstance(a, (int, float)) for a in [self.quantity]):
                raise RuntimeError('All specified size fields must be numeric')
        self.quantity *= abs(scaling)

        if scaling < 0:
            flip_dict = {BuySell.Buy: BuySell.Sell, BuySell.Sell: BuySell.Buy}
            self.buy_sell = flip_dict[self.buy_sell]
            
        return


@gs_dataclass
class EqVolatilitySwap(Instrument):
    underlier: FloatOrStr | None = None
    underlier_type: UnderlierType | None = None
    expiration_date: DateOrTenor | None = None
    strike_price: FloatOrStr | None = None
    variance_cap: FloatOrStr | None = None
    settlement_date: DateOrTenor | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_settlement_date: DateOrTenor | None = None
    buy_sell: BuySell | None = None
    days_in_contract: float | None = None
    valuation_time: ValuationTime | None = None
    denominated: Currency | None = None
    fixing_schedule_dates: tuple[str | None, ...] | None = None
    holiday_calendar: str | None = None
    initial_date: DateOrTenor | None = None
    quantity: FloatOrStr | None = None
    initial_spot: float | None = None
    expiry_settlement_days: str | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.VolatilitySwap, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXAccumulatorScheduleLeg(Instrument):
    strike: FloatOrStr | None = None
    european_knock_in: FloatOrStr | None = None
    knock_out_level: FloatOrStr | None = None
    fixing_date: DateOrTenor | None = None
    payment_date: DateOrTenor | None = None
    notional_amount: FloatOrStr | None = None
    leverage_ratio: FloatOrStr | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.AccumulatorScheduleLeg, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXBinary(Instrument):
    pair: str | None = None
    buy_sell: BuySell | None = None
    option_type: OptionType | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    strike_price: FloatOrStr | None = None
    settlement_date: DateOrTenor | None = None
    expiration_date: DateOrTenor | None = None
    expiration_time: str | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    settlement_rate_option: str | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.Binary, alias='type')
    name: str | None = name_field()

    def scale_in_place(self, scaling: float | None = None, check_resolved: bool = True):
        if scaling is None or scaling == 1:
            return
        if self.unresolved is None:
            if check_resolved:
                raise RuntimeError('Can only scale resolved instruments')
            if self.notional_amount is None or self.buy_sell is None:
                raise RuntimeError('Can only scale unresolved instruments with the buysell and primary size fields set')
            if any(a is not None and not isinstance(a, (int, float)) for a in [self.notional_amount]):
                raise RuntimeError('All specified size fields must be numeric')
        self.notional_amount *= abs(scaling)

        if scaling < 0:
            flip_dict = {BuySell.Buy: BuySell.Sell, BuySell.Sell: BuySell.Buy}
            self.buy_sell = flip_dict[self.buy_sell]
            
        return


@gs_dataclass
class FXBinaryDoubleKnockout(Instrument):
    pair: str | None = None
    buy_sell: BuySell | None = None
    option_type: OptionType | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    strike_price: FloatOrStr | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    settlement_rate_option: str | None = None
    expiration_date: DateOrTenor | None = None
    expiration_time: str | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    knock_in_or_out: InOut | None = None
    lower_barrier_level: FloatOrStr | None = None
    upper_barrier_level: FloatOrStr | None = None
    knockout_convention: KnockoutConvention | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.BinaryDoubleKnockout, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXCorrelationSwap(Instrument):
    legs: tuple[FXCorrelationSwapLeg | None, ...] | None = None
    buy_sell: BuySell | None = None
    strike_corr: FloatOrStr | None = None
    notional_currency: Currency | None = None
    notional_amount: FloatOrStr | None = None
    first_fixing_date: DateOrTenor | None = None
    last_fixing_date: DateOrTenor | None = None
    settlement_date: DateOrTenor | None = None
    fixing_source: str | None = None
    fixing_frequency: str | None = None
    calculate_mean_return: float | None = 0.0
    premium: FloatOrStr | None = 0
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.CorrelationSwap, alias='type')
    name: str | None = name_field()

    def scale_in_place(self, scaling: float | None = None, check_resolved: bool = True):
        if scaling is None or scaling == 1:
            return
        if self.unresolved is None:
            if check_resolved:
                raise RuntimeError('Can only scale resolved instruments')
            if self.notional_amount is None or self.buy_sell is None:
                raise RuntimeError('Can only scale unresolved instruments with the buysell and primary size fields set')
            if any(a is not None and not isinstance(a, (int, float)) for a in [self.notional_amount]):
                raise RuntimeError('All specified size fields must be numeric')
        self.notional_amount *= abs(scaling)

        if scaling < 0:
            flip_dict = {BuySell.Buy: BuySell.Sell, BuySell.Sell: BuySell.Buy}
            self.buy_sell = flip_dict[self.buy_sell]
            
        return


@gs_dataclass
class FXDoubleKnockout(Instrument):
    pair: str | None = None
    buy_sell: BuySell | None = None
    option_type: OptionType | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    strike_price: FloatOrStr | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    settlement_rate_option: str | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    expiration_date: DateOrTenor | None = None
    expiration_time: str | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    knock_in_or_out: InOut | None = None
    lower_barrier_level: FloatOrStr | None = None
    upper_barrier_level: FloatOrStr | None = None
    knockout_convention: KnockoutConvention | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.DoubleKnockout, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXDoubleOneTouch(Instrument):
    pair: str | None = None
    buy_sell: BuySell | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    settlement_rate_option: str | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    expiration_date: DateOrTenor | None = None
    expiration_time: str | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    lower_barrier_level: FloatOrStr | None = None
    upper_barrier_level: FloatOrStr | None = None
    payout_type: PayoutType | None = None
    knockout_convention: KnockoutConvention | None = None
    touch_or_no_touch: TouchNoTouch | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.DoubleTouch, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXDualDoubleKnockoutLeg(Instrument):
    pair: str | None = None
    lower_barrier_level: FloatOrStr | None = None
    upper_barrier_level: FloatOrStr | None = None
    knockout_convention: KnockoutConvention | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.DualDoubleKnockoutLeg, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXEuropeanKnockout(Instrument):
    pair: str | None = None
    buy_sell: BuySell | None = None
    option_type: OptionType | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    strike_price: FloatOrStr | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    expiration_date: str | None = None
    expiration_time: str | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    settlement_rate_option: str | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    barrier_level: FloatOrStr | None = None
    knock_up_or_down: UpDown | None = None
    knock_in_or_out: InOut | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.EuropeanKnockout, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXForward(Instrument):
    pair: str | None = None
    settlement_date: DateOrTenor | None = None
    forward_rate: FloatOrStr | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    notional_amount_in_other_currency: FloatOrStr | None = None
    buy_sell: BuySell | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.Forward, alias='type')
    name: str | None = name_field()

    def scale_in_place(self, scaling: float | None = None, check_resolved: bool = True):
        if scaling is None or scaling == 1:
            return
        if self.unresolved is None:
            if check_resolved:
                raise RuntimeError('Can only scale resolved instruments')
            if self.notional_amount is None or self.buy_sell is None:
                raise RuntimeError('Can only scale unresolved instruments with the buysell and primary size fields set')
            if any(a is not None and not isinstance(a, (int, float)) for a in [self.notional_amount, self.notional_amount_in_other_currency]):
                raise RuntimeError('All specified size fields must be numeric')
        self.notional_amount *= abs(scaling)
        if check_resolved or self.notional_amount_in_other_currency is not None:
            self.notional_amount_in_other_currency *= abs(scaling)
        if scaling < 0:
            flip_dict = {BuySell.Buy: BuySell.Sell, BuySell.Sell: BuySell.Buy}
            self.buy_sell = flip_dict[self.buy_sell]
            
        return


@gs_dataclass
class FXForwardVolatilityAgreement(Instrument):
    pair: str | None = None
    buy_sell: BuySell | None = None
    strike_vol: FloatOrStr | None = None
    notional_amount: FloatOrStr | None = None
    expiration_date: DateOrTenor | None = None
    fixing_source: str | None = None
    settlement_date: DateOrTenor | None = None
    underlying_expiration_date: DateOrTenor | None = None
    underlying_settlement_date: DateOrTenor | None = None
    strike_type: FVAStrikeType | None = None
    underlying_payoff: FVAUnderlyingOptionType | None = None
    underlying_fixing_source: str | None = None
    underlying_premium_currency: Currency | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    premium: FloatOrStr | None = 0
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.ForwardVolatilityAgreement, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXKnockout(Instrument):
    pair: str | None = None
    buy_sell: BuySell | None = None
    option_type: OptionType | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    strike_price: FloatOrStr | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    settlement_rate_option: str | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    expiration_date: DateOrTenor | None = None
    expiration_time: str | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    knock_in_or_out: InOut | None = None
    knock_up_or_down: UpDown | None = None
    barrier_level: FloatOrStr | None = None
    knockout_convention: KnockoutConvention | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.Knockout, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXMultiCrossBinaryLeg(Instrument):
    pair: str | None = None
    option_type: OptionType | None = None
    strike_price: FloatOrStr | None = None
    fixing_source: str | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.MultiCrossBinaryLeg, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXMultiCrossDoubleBinaryLeg(Instrument):
    pair: str | None = None
    lower_barrier_level: FloatOrStr | None = None
    upper_barrier_level: FloatOrStr | None = None
    fixing_source: str | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.MultiCrossDoubleBinaryLeg, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXMultiCrossDoubleOneTouchLeg(Instrument):
    pair: str | None = None
    lower_barrier_level: FloatOrStr | None = None
    upper_barrier_level: FloatOrStr | None = None
    knockout_convention: KnockoutConvention | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.MultiCrossDoubleTouchLeg, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXNDFSwap(Instrument):
    pair: str | None = None
    buy_sell: BuySell | None = None
    notional_amount: FloatOrStr | None = None
    near_leg_notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    start_date: DateOrTenor | None = None
    end_date: DateOrTenor | None = None
    near_rate: FloatOrStr | None = None
    far_rate: FloatOrStr | None = None
    start_fixing_date: DateOrTenor | None = None
    end_fixing_date: DateOrTenor | None = None
    fixing_source: str | None = None
    settlement_currency: Currency | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.NDFSwap, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXNonDeliverableForward(Instrument):
    pair: str | None = None
    settlement_date: DateOrTenor | None = None
    forward_rate: FloatOrStr | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    notional_amount_in_other_currency: FloatOrStr | None = None
    buy_sell: BuySell | None = None
    fixing_date: DateOrTenor | None = None
    fixing_source: str | None = None
    settlement_currency: Currency | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.NonDeliverableForward, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXOneTouch(Instrument):
    pair: str | None = None
    buy_sell: BuySell | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    strike_price: FloatOrStr | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    settlement_rate_option: str | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    expiration_date: DateOrTenor | None = None
    expiration_time: str | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    knock_up_or_down: UpDown | None = None
    knockout_convention: KnockoutConvention | None = None
    touch_or_no_touch: TouchNoTouch | None = None
    payout_type: PayoutType | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.OneTouch, alias='type')
    name: str | None = name_field()

    def scale_in_place(self, scaling: float | None = None, check_resolved: bool = True):
        if scaling is None or scaling == 1:
            return
        if self.unresolved is None:
            if check_resolved:
                raise RuntimeError('Can only scale resolved instruments')
            if self.notional_amount is None or self.buy_sell is None:
                raise RuntimeError('Can only scale unresolved instruments with the buysell and primary size fields set')
            if any(a is not None and not isinstance(a, (int, float)) for a in [self.notional_amount]):
                raise RuntimeError('All specified size fields must be numeric')
        self.notional_amount *= abs(scaling)

        if scaling < 0:
            flip_dict = {BuySell.Buy: BuySell.Sell, BuySell.Sell: BuySell.Buy}
            self.buy_sell = flip_dict[self.buy_sell]
            
        return


@gs_dataclass
class FXOption(Instrument):
    pair: str | None = None
    buy_sell: BuySell | None = None
    option_type: OptionType | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    notional_amount_in_other_currency: FloatOrStr | None = None
    strike_price: FloatOrStr | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    settlement_rate_option: str | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    expiration_date: DateOrTenor | None = None
    expiration_time: str | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    exercise_style: OptionExerciseStyle | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.Option, alias='type')
    name: str | None = name_field()

    def scale_in_place(self, scaling: float | None = None, check_resolved: bool = True):
        if scaling is None or scaling == 1:
            return
        if self.unresolved is None:
            if check_resolved:
                raise RuntimeError('Can only scale resolved instruments')
            if self.notional_amount is None or self.buy_sell is None:
                raise RuntimeError('Can only scale unresolved instruments with the buysell and primary size fields set')
            if any(a is not None and not isinstance(a, (int, float)) for a in [self.notional_amount, self.notional_amount_in_other_currency]):
                raise RuntimeError('All specified size fields must be numeric')
        self.notional_amount *= abs(scaling)
        if check_resolved or self.notional_amount_in_other_currency is not None:
            self.notional_amount_in_other_currency *= abs(scaling)
        if scaling < 0:
            flip_dict = {BuySell.Buy: BuySell.Sell, BuySell.Sell: BuySell.Buy}
            self.buy_sell = flip_dict[self.buy_sell]
            
        return


@gs_dataclass
class FXOptionLeg(Instrument):
    buy_sell: BuySell | None = None
    option_type: OptionType | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    notional_amount_in_other_currency: FloatOrStr | None = None
    strike_price: FloatOrStr | None = None
    expiration_date: DateOrTenor | None = None
    settlement_date: DateOrTenor | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    settlement_currency: Currency | None = None
    settlement_rate_option: str | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    expiration_time: str | None = None
    exercise_style: OptionExerciseStyle | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.OptionLeg, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXPivotScheduleLeg(Instrument):
    notional_amount: FloatOrStr | None = None
    fixing_date: DateOrTenor | None = None
    payment_date: DateOrTenor | None = None
    lower_leverage_ratio: FloatOrStr | None = None
    lower_knock_in: FloatOrStr | None = None
    lower_strike: FloatOrStr | None = None
    pivot: FloatOrStr | None = None
    upper_strike: FloatOrStr | None = None
    upper_knock_in: FloatOrStr | None = None
    upper_leverage_ratio: FloatOrStr | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.PivotScheduleLeg, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXShiftingBermForward(Instrument):
    pair: str | None = None
    buy_sell: BuySell | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    notional_amount_in_other_currency: FloatOrStr | None = None
    strike_price: FloatOrStr | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    expiration_date: DateOrTenor | None = None
    window_start_date: str | None = None
    exercise_decision_freq: str | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.ShiftingBermForward, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXSwap(Instrument):
    pair: str | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    buy_sell: BuySell | None = None
    near_leg_notional_amount: FloatOrStr | None = None
    start_date: DateOrTenor | None = None
    end_date: DateOrTenor | None = None
    near_rate: FloatOrStr | None = None
    far_rate: FloatOrStr | None = None
    swap_points: FloatOrStr | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.Swap, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXTarfScheduleLeg(Instrument):
    profit_strike: FloatOrStr | None = None
    loss_strike: FloatOrStr | None = None
    fixing_date: DateOrTenor | None = None
    payment_date: DateOrTenor | None = None
    notional_amount: FloatOrStr | None = None
    european_knock_in: FloatOrStr | None = None
    leverage_ratio: FloatOrStr | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.TarfScheduleLeg, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXVarianceSwap(Instrument):
    pair: str | None = None
    buy_sell: BuySell | None = None
    strike_vol: FloatOrStr | None = None
    notional_currency: Currency | None = None
    notional_amount: FloatOrStr | None = None
    first_fixing_date: DateOrTenor | None = None
    last_fixing_date: DateOrTenor | None = None
    settlement_date: DateOrTenor | None = None
    fixing_source: str | None = None
    fixing_frequency: str | None = None
    annualization_factor: float | None = None
    calculate_mean_return: float | None = 0.0
    premium: FloatOrStr | None = 0
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.VarianceSwap, alias='type')
    name: str | None = name_field()

    def scale_in_place(self, scaling: float | None = None, check_resolved: bool = True):
        if scaling is None or scaling == 1:
            return
        if self.unresolved is None:
            if check_resolved:
                raise RuntimeError('Can only scale resolved instruments')
            if self.notional_amount is None or self.buy_sell is None:
                raise RuntimeError('Can only scale unresolved instruments with the buysell and primary size fields set')
            if any(a is not None and not isinstance(a, (int, float)) for a in [self.notional_amount]):
                raise RuntimeError('All specified size fields must be numeric')
        self.notional_amount *= abs(scaling)

        if scaling < 0:
            flip_dict = {BuySell.Buy: BuySell.Sell, BuySell.Sell: BuySell.Buy}
            self.buy_sell = flip_dict[self.buy_sell]
            
        return


@gs_dataclass
class FXVolatilityKnockout(Instrument):
    pair: str | None = None
    buy_sell: BuySell | None = None
    option_type: OptionType | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    strike_price: FloatOrStr | None = None
    first_fixing_date: DateOrTenor | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    settlement_rate_option: str | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    expiration_date: DateOrTenor | None = None
    expiration_time: str | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    knock_in_or_out: InOut | None = None
    barrier_level: FloatOrStr | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.VolatilityKnockout, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXVolatilitySwap(Instrument):
    pair: str | None = None
    buy_sell: BuySell | None = None
    strike_vol: FloatOrStr | None = None
    notional_currency: Currency | None = None
    notional_amount: FloatOrStr | None = None
    first_fixing_date: DateOrTenor | None = None
    last_fixing_date: DateOrTenor | None = None
    settlement_date: DateOrTenor | None = None
    fixing_source: str | None = None
    fixing_frequency: str | None = None
    annualization_factor: float | None = None
    calculate_mean_return: float | None = 0.0
    premium: FloatOrStr | None = 0
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.VolatilitySwap, alias='type')
    name: str | None = name_field()

    def scale_in_place(self, scaling: float | None = None, check_resolved: bool = True):
        if scaling is None or scaling == 1:
            return
        if self.unresolved is None:
            if check_resolved:
                raise RuntimeError('Can only scale resolved instruments')
            if self.notional_amount is None or self.buy_sell is None:
                raise RuntimeError('Can only scale unresolved instruments with the buysell and primary size fields set')
            if any(a is not None and not isinstance(a, (int, float)) for a in [self.notional_amount]):
                raise RuntimeError('All specified size fields must be numeric')
        self.notional_amount *= abs(scaling)

        if scaling < 0:
            flip_dict = {BuySell.Buy: BuySell.Sell, BuySell.Sell: BuySell.Buy}
            self.buy_sell = flip_dict[self.buy_sell]
            
        return


@gs_dataclass
class FXWindowDoubleKnockout(Instrument):
    pair: str | None = None
    buy_sell: BuySell | None = None
    option_type: OptionType | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    strike_price: FloatOrStr | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    settlement_rate_option: str | None = None
    expiration_date: DateOrTenor | None = None
    expiration_time: str | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    knock_in_or_out: InOut | None = None
    lower_barrier_level: FloatOrStr | None = None
    upper_barrier_level: FloatOrStr | None = None
    knockout_convention: KnockoutConvention | None = None
    upper_barrier_start_date: DateOrTenor | None = None
    upper_barrier_end_date: DateOrTenor | None = None
    lower_barrier_start_date: DateOrTenor | None = None
    lower_barrier_end_date: DateOrTenor | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.WindowDoubleKnockout, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXWindowKnockout(Instrument):
    pair: str | None = None
    buy_sell: BuySell | None = None
    option_type: OptionType | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    strike_price: FloatOrStr | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    settlement_rate_option: str | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    expiration_date: DateOrTenor | None = None
    expiration_time: str | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    knock_in_or_out: InOut | None = None
    knock_up_or_down: UpDown | None = None
    barrier_level: FloatOrStr | None = None
    knockout_convention: KnockoutConvention | None = None
    barrier_start_date: DateOrTenor | None = None
    barrier_end_date: DateOrTenor | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.WindowKnockout, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXWorstOfKOLeg(Instrument):
    pair: str | None = None
    option_type: OptionType | None = None
    strike_price: FloatOrStr | None = None
    knock_up_or_down: UpDown | None = None
    knock_in_or_out: InOut | None = None
    barrier_level: FloatOrStr | None = None
    knockout_convention: KnockoutConvention | None = None
    settlement_rate_option: str | None = None
    expiration_time: str | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.WorstOfKOLeg, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXWorstOfLeg(Instrument):
    pair: str | None = None
    notional_scale_factor: float | None = None
    option_type: OptionType | None = None
    strike_price: FloatOrStr | None = None
    expiration_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    settlement_rate_option: str | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    expiration_time: str | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.WorstOfLeg, alias='type')
    name: str | None = name_field()


@gs_dataclass
class Forward(Instrument):
    currency: Currency | None = None
    expiration_date: DateOrTenor | None = None
    notional_amount: FloatOrStr | None = None
    asset_class: AssetClass | None = static(AssetClass.Cash)
    type_: AssetType | None = static(AssetType.Forward, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRBondFuture(Instrument):
    identifier: str | None = None
    identifier_type: UnderlierType | None = None
    buy_sell: BuySell | None = None
    notional_amount: FloatOrStr | None = None
    underlier: FloatOrStr | None = None
    currency: Currency | None = None
    expiration_date: DateOrTenor | None = None
    exchange: str | None = None
    traded_price: float | None = None
    trade_settle: DateOrTenor | None = None
    description: str | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.BondFuture, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRCap(Instrument):
    termination_date: DateOrTenor | None = None
    notional_currency: Currency | None = None
    notional_amount: FloatOrStr | None = None
    effective_date: DateOrTenor | None = None
    floating_rate_option: str | None = None
    floating_rate_designated_maturity: str | None = None
    floating_rate_frequency: str | None = None
    floating_rate_day_count_fraction: DayCountFraction | None = None
    floating_rate_business_day_convention: BusinessDayConvention | None = None
    cap_rate: FloatOrStr | None = None
    premium: FloatOrStr | None = None
    premium_payment_date: DateOrTenor | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.Cap, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRCapFloor(Instrument):
    cap_floor: CapOrFloor | None = None
    termination_date: DateOrTenor | None = None
    notional_currency: Currency | None = None
    notional_amount: FloatOrStr | None = None
    effective_date: DateOrTenor | None = None
    floating_rate_option: str | None = None
    floating_rate_designated_maturity: str | None = None
    floating_rate_frequency: str | None = None
    floating_rate_day_count_fraction: DayCountFraction | None = None
    floating_rate_business_day_convention: BusinessDayConvention | None = None
    strike: FloatOrStr | None = None
    premium: FloatOrStr | None = None
    premium_payment_date: DateOrTenor | None = None
    fee: float | None = None
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.CapOrFloor, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRFloor(Instrument):
    termination_date: DateOrTenor | None = None
    notional_currency: Currency | None = None
    notional_amount: FloatOrStr | None = None
    effective_date: DateOrTenor | None = None
    floating_rate_option: str | None = None
    floating_rate_designated_maturity: str | None = None
    floating_rate_frequency: str | None = None
    floating_rate_day_count_fraction: DayCountFraction | None = None
    floating_rate_business_day_convention: BusinessDayConvention | None = None
    floor_rate: FloatOrStr | None = None
    premium: FloatOrStr | None = None
    premium_payment_date: DateOrTenor | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.Floor, alias='type')
    name: str | None = name_field()


@gs_dataclass
class InflationSwap(Instrument):
    pay_or_receive: PayReceive | None = None
    termination_date: DateOrTenor | None = None
    notional_currency: Currency | None = None
    effective_date: DateOrTenor | None = None
    notional_amount: FloatOrStr | None = None
    index: str | None = None
    floating_rate_business_day_convention: BusinessDayConvention | None = None
    fixed_rate: FloatOrStr | None = None
    fixed_rate_business_day_convention: BusinessDayConvention | None = None
    fee: float | None = 0.0
    base_cpi: float | None = None
    clearing_house: SwapClearingHouse | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.InflationSwap, alias='type')
    name: str | None = name_field()

    def scale_in_place(self, scaling: float | None = None, check_resolved: bool = True):
        if scaling is None or scaling == 1:
            return
        if self.unresolved is None:
            if check_resolved:
                raise RuntimeError('Can only scale resolved instruments')
            if self.notional_amount is None or self.pay_or_receive is None:
                raise RuntimeError('Can only scale unresolved instruments with the buysell and primary size fields set')
            if any(a is not None and not isinstance(a, (int, float)) for a in [self.notional_amount, self.fee]):
                raise RuntimeError('All specified size fields must be numeric')
        self.notional_amount *= abs(scaling)

        if scaling < 0:
            flip_dict = {PayReceive.Pay: PayReceive.Receive, PayReceive.Receive: PayReceive.Pay}
            self.pay_or_receive = flip_dict[self.pay_or_receive]
            if check_resolved or self.fee is not None:
                self.fee *= -1
        return


@gs_dataclass
class InstrumentsRepoIRDiscreteLock(Instrument):
    buy_sell: BuySell | None = None
    underlier: FloatOrStr | None = None
    underlier_type: UnderlierType | None = None
    settlement_date: DateOrTenor | None = None
    notional_amount: FloatOrStr | None = None
    currency: Currency | None = None
    spot_clean_price: float | None = None
    settlement: str | None = None
    repo_rate: float | None = None
    forward_clean_price: float | None = None
    asset_class: AssetClass | None = static(AssetClass.Repo)
    type_: AssetType | None = static(AssetType.Bond_Forward, alias='type')
    name: str | None = name_field()


@gs_dataclass
class MetalForward(Instrument):
    pair: str | None = None
    delivery_location: str | None = None
    settlement_date: DateOrTenor | None = None
    buy_sell: BuySell | None = None
    quantity: FloatOrStr | None = None
    quantity_unit: str | None = None
    asset_class: AssetClass | None = static(AssetClass.Commod)
    type_: AssetType | None = static(AssetType.Forward, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CDIndex(Instrument):
    buy_sell: BuySell | None = None
    clearinghouse: SwapClearingHouse | None = None
    effective_date: DateOrTenor | None = None
    settlement_date: DateOrTenor | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    first_payment_date: DateOrTenor | None = None
    first_roll_date: DateOrTenor | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    termination_date: DateOrTenor | None = None
    index_family: str | None = None
    index_for_basis: str | None = None
    index_series: float | None = None
    index_version: float | None = None
    isda_docs: str | None = renamed('ISDADocs', default='2014')
    asset_class: AssetClass | None = static(AssetClass.Credit)
    type_: AssetType | None = static(AssetType.Index, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CDIndexOption(Instrument):
    automatic_exercise: float | None = 0.0
    buy_sell: BuySell | None = None
    clearinghouse: SwapClearingHouse | None = None
    notional_currency: Currency | None = None
    earliest_exercise_time: str | None = None
    earliest_exercise_time_centre: str | None = None
    effective_date: DateOrTenor | None = None
    exercise_date_business_day_convention: BusinessDayConvention | None = 'Following'
    exercise_holidays: str | None = None
    expiration_date: DateOrTenor | None = None
    expiration_time: str | None = None
    expiration_time_centre: str | None = None
    premium: float | None = 0.0
    premium_currency: Currency | None = None
    premium_payment_date: DateOrTenor | None = None
    first_payment_date: DateOrTenor | None = None
    first_roll_date: DateOrTenor | None = None
    index_family: str | None = None
    index_for_basis: str | None = None
    index_series: float | None = None
    index_version: float | None = None
    isda_docs: str | None = renamed('ISDADocs', default='2014')
    termination_date: DateOrTenor | None = None
    option_type: CDOptionType | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    notional_amount: FloatOrStr | None = None
    fixed_rate: float | None = None
    strike: FloatOrStr | None = None
    strike_type: str | None = None
    settlement_date: DateOrTenor | None = None
    asset_class: AssetClass | None = static(AssetClass.Credit)
    type_: AssetType | None = static(AssetType.IndexOption, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CommodListedOption(Instrument):
    buy_sells: tuple[str | None, ...] | None = None
    venue: str | None = None
    underlier: str | None = None
    start: DateOrTenor | None = None
    end: DateOrTenor | None = None
    quantity: FloatOrStr | None = None
    native_quantity_unit: str | None = None
    premium: str | None = None
    premium_unit: str | None = None
    strategy: str | None = None
    strikes: tuple[str | None, ...] | None = None
    quantity_period: str | None = None
    option_types: tuple[str | None, ...] | None = None
    number_of_periods: int | None = None
    period_details: tuple[CommodListedOptionPeriod | None, ...] | None = None
    option_style: OptionStyle | None = None
    asset_class: AssetClass | None = static(AssetClass.Commod)
    type_: AssetType | None = static(AssetType.ListedOption, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CommodListedSwap(Instrument):
    buy_sells: tuple[str | None, ...] | None = None
    venue: str | None = None
    commodity: str | None = None
    start: DateOrTenor | None = None
    end: DateOrTenor | None = None
    quantity: FloatOrStr | None = None
    native_quantity_unit: str | None = None
    fixing_currency: str | None = None
    strategy: str | None = None
    number_of_periods: int | None = None
    period_details: tuple[CommodListedSwapPeriod | None, ...] | None = None
    asset_class: AssetClass | None = static(AssetClass.Commod)
    type_: AssetType | None = static(AssetType.ListedSwap, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CommodOTCOptionLeg(Instrument):
    option_type: OptionType | None = None
    fixing_currency: CurrencyName | None = None
    premium: CommodPrice | None = None
    leg_description: str | None = None
    contract: str | None = None
    fixing_currency_source: str | None = None
    strike: FloatOrStr | None = None
    underlier: str | None = None
    premium_settlement: str | None = None
    quantity_multiplier: int | None = None
    asset_class: AssetClass | None = static(AssetClass.Commod)
    type_: AssetType | None = static(AssetType.OptionLeg, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CommodOTCSwap(Instrument):
    quantity: FloatOrStr | None = None
    legs: tuple[CommodOTCSwapLeg | None, ...] | None = None
    start: DateOrTenor | None = None
    end: DateOrTenor | None = None
    number_of_periods: int | None = None
    quantity_unit: str | None = None
    quantity_period: Period | None = None
    strategy: str | None = None
    settlement: str | None = None
    asset_class: AssetClass | None = static(AssetClass.Commod)
    type_: AssetType | None = static(AssetType.SwapStrategy, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CommodOption(Instrument):
    commodity: str | None = None
    number_of_periods: int | None = None
    quantity_unit: str | None = None
    currency_summary: CurrencyName | None = None
    option_types: tuple[str | None, ...] | None = None
    option_type: str | None = None
    strike_unit: str | None = None
    strikes: tuple[str | None, ...] | None = None
    end: DateOrTenor | None = None
    buy_sells: tuple[str | None, ...] | None = None
    underlier_short_name: str | None = None
    settlement: str | None = None
    settlement_frequency: str | None = None
    settlement_days: FloatOrStr | None = None
    settlement_days_type: str | None = None
    settlement_days_from: str | None = None
    buy_sell: BuySell | None = None
    strike_currency: CurrencyName | None = None
    quantity: FloatOrStr | None = None
    contract: str | None = None
    fixing_currency_source: str | None = None
    strike: str | None = None
    start: DateOrTenor | None = None
    floating_type: str | None = None
    fixing_currency: str | None = None
    commodity_reference_price: str | None = None
    quantity_period: str | None = None
    strategy: str | None = None
    premium: str | None = None
    premium_unit: str | None = None
    premium_type: str | None = None
    period_details: tuple[CommodOTCOptionPeriod | None, ...] | None = None
    native_quantity_unit: str | None = None
    option_style: OptionStyle | None = None
    asset_class: AssetClass | None = static(AssetClass.Commod)
    type_: AssetType | None = static(AssetType.Option, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CommodSwap(Instrument):
    commodity: str | None = None
    quantity: FloatOrStr | None = None
    contract: str | None = None
    fixing_currency_source: str | None = None
    start: DateOrTenor | None = None
    floating_type: str | None = None
    number_of_periods: int | None = None
    quantity_unit: str | None = None
    fixed_price: FloatOrStr | None = None
    settlement: str | None = None
    fixing_currency: str | None = None
    fixed_price_unit: str | None = None
    commodity_reference_price: str | None = None
    end: DateOrTenor | None = None
    quantity_period: Period | None = None
    strategy: str | None = None
    buy_sell: BuySell | None = None
    buy_sells: tuple[str | None, ...] | None = None
    underlier_short_name: str | None = None
    settlement_days: FloatOrStr | None = None
    settlement_days_type: str | None = None
    settlement_days_from: str | None = None
    settlement_frequency: str | None = None
    currency_summary: CurrencyName | None = None
    period_details: tuple[CommodOTCSwapPeriod | None, ...] | None = None
    native_quantity_unit: str | None = None
    asset_class: AssetClass | None = static(AssetClass.Commod)
    type_: AssetType | None = static(AssetType.Swap, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CommodVolVarSwap(Instrument):
    notional_currency: CurrencyName | None = None
    notional: float | None = 1.0
    floating_rate_is_capped: str | None = None
    end_date: DateOrTenor | None = None
    margined: float | None = None
    market_disruption_agreement: str | None = None
    mean_rule: CommodMeanRule | None = None
    divisor: str | None = None
    fixed_mean: float | None = None
    first_fixing: FloatOrStr | None = None
    floating_rate_cap: float | None = None
    fx_fixing_source: str | None = None
    annualization_factor: float | None = None
    buy_sell: BuySell | None = None
    contract: str | None = None
    strike: FloatOrStr | None = None
    swap_type: str | None = None
    settlement_date: DateOrTenor | None = None
    fixing_currency: CurrencyName | None = None
    asset_fixing_source: str | None = None
    sampling_frequency: str | None = None
    variance_convention: VarianceConvention | None = None
    asset: str | None = None
    start_date: DateOrTenor | None = None
    asset_class: AssetClass | None = static(AssetClass.Commod)
    type_: AssetType | None = static(AssetType.VolVarSwap, alias='type')
    extra_sampling_calendars: str | None = static('--Blank--')
    name: str | None = name_field()


@gs_dataclass
class EqOptionStrategy(Instrument):
    underlier: FloatOrStr | None = None
    strategy: str | None = None
    legs: tuple[EqOptionLeg | None, ...] | None = None
    underlier_type: UnderlierType | None = None
    expiration_date: DateOrTenor | None = None
    strike_price: FloatOrStr | None = None
    option_type: OptionType | None = None
    option_style: OptionStyle | None = None
    number_of_options: float | None = None
    multiplier: float | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    premium: float | None = None
    premium_payment_date: DateOrTenor | None = None
    valuation_time: ValuationTime | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    buy_sell: BuySell | None = None
    premium_currency: Currency | None = None
    exchange: str | None = None
    trade_as: TradeAs | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.OptionStrategy, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqSyntheticLeg(Instrument):
    schedule_type: str | None = None
    first_roll_date: str | None = None
    first_roll_date_day_of_month: float | None = None
    payment_schedule: tuple[EqSyntheticSchedule | None, ...] | None = None
    reset_schedule: tuple[EqSyntheticSchedule | None, ...] | None = None
    valuation_schedule: tuple[EqSyntheticSchedule | None, ...] | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.SyntheticLeg, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FRA(Instrument):
    buy_sell: BuySell | None = None
    clearing_house: SwapClearingHouse | None = None
    clearing_legally_binding: float | None = None
    day_count_fraction: DayCountFraction | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    fixed_rate: FloatOrStr | None = None
    frequency: str | None = None
    calendar: str | None = None
    rate_option: str | None = None
    maturity: DateOrTenor | None = None
    notional_currency: Currency | None = None
    payment_delay: str | None = None
    roll_convention: str | None = None
    notional_amount: FloatOrStr | None = None
    spread: FloatOrStr | None = None
    effective_date: DateOrTenor | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.FRA, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXAccumulator(Instrument):
    pair: str | None = None
    new_or_unwind: NewOrUnwind | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    leverage_ratio: FloatOrStr | None = None
    european_knock_in: FloatOrStr | None = None
    strike: FloatOrStr | None = None
    knock_out_level: FloatOrStr | None = None
    accum_or_decum: AccumOrDecum | None = None
    accumulator_type: AccumulatorType | None = None
    expiration_date: DateOrTenor | None = None
    settlement_date: DateOrTenor | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    first_fixing_date: DateOrTenor | None = None
    coupon_frequency: str | None = None
    guaranteed_coupons: FloatOrStr | None = None
    number_of_expiry: FloatOrStr | None = None
    fixing_rate_option: str | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    settlement_currency: Currency | None = None
    settlement_rate_option: str | None = None
    schedules: tuple[FXAccumulatorScheduleLeg | None, ...] | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.Accumulator, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXDualDoubleKnockout(Instrument):
    legs: tuple[FXDualDoubleKnockoutLeg | None, ...] | None = None
    buy_sell: BuySell | None = None
    option_type: OptionType | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    strike_price: FloatOrStr | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    settlement_rate_option: str | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    expiration_date: DateOrTenor | None = None
    expiration_time: str | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.DualDoubleKnockout, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXMultiCrossBinary(Instrument):
    legs: tuple[FXMultiCrossBinaryLeg | None, ...] | None = None
    buy_sell: BuySell | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    settlement_date: DateOrTenor | None = None
    expiration_date: DateOrTenor | None = None
    expiration_time: str | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.MultiCrossBinary, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXMultiCrossDoubleBinary(Instrument):
    legs: tuple[FXMultiCrossDoubleBinaryLeg | None, ...] | None = None
    buy_sell: BuySell | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    settlement_date: DateOrTenor | None = None
    expiration_date: DateOrTenor | None = None
    expiration_time: str | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.MultiCrossDoubleBinary, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXMultiCrossDoubleOneTouch(Instrument):
    legs: tuple[FXMultiCrossDoubleOneTouchLeg | None, ...] | None = None
    buy_sell: BuySell | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    expiration_date: DateOrTenor | None = None
    expiration_time: str | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    payout_type: PayoutType | None = None
    touch_or_no_touch: TouchNoTouch | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.MultiCrossDoubleTouch, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXOptionStrategy(Instrument):
    pair: str | None = None
    buy_sell: BuySell | None = None
    strategy_name: str | None = None
    legs: tuple[FXOptionLeg | None, ...] | None = None
    option_type: OptionType | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    notional_amount_in_other_currency: FloatOrStr | None = None
    strike_price: FloatOrStr | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    settlement_rate_option: str | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    expiration_date: DateOrTenor | None = None
    expiration_time: str | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    exercise_style: OptionExerciseStyle | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.OptionStrategy, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXPivot(Instrument):
    pair: str | None = None
    new_or_unwind: NewOrUnwind | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    lower_leverage_ratio: FloatOrStr | None = None
    lower_knock_in: FloatOrStr | None = None
    lower_strike: FloatOrStr | None = None
    pivot: FloatOrStr | None = None
    upper_strike: FloatOrStr | None = None
    upper_knock_in: FloatOrStr | None = None
    upper_leverage_ratio: FloatOrStr | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    fixing_rate_option: str | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    expiration_date: DateOrTenor | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    number_of_expiry: FloatOrStr | None = None
    coupon_frequency: str | None = None
    first_fixing_date: DateOrTenor | None = None
    target_type: TargetType | None = None
    target: FloatOrStr | None = None
    schedules: tuple[FXPivotScheduleLeg | None, ...] | None = None
    target_adj_notional_or_strike: NotionalOrStrike | None = None
    payment_on_hitting_target: TargetPaymentType | None = None
    settlement_rate_option: str | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.Pivot, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXTarf(Instrument):
    pair: str | None = None
    new_or_unwind: NewOrUnwind | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    profit_strike: FloatOrStr | None = None
    loss_strike: FloatOrStr | None = None
    settlement_date: DateOrTenor | None = None
    settlement_currency: Currency | None = None
    fixing_rate_option: str | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    expiration_date: DateOrTenor | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    long_or_short: LongShort | None = None
    european_knock_in: FloatOrStr | None = None
    number_of_expiry: FloatOrStr | None = None
    coupon_frequency: str | None = None
    first_fixing_date: DateOrTenor | None = None
    leverage_ratio: FloatOrStr | None = None
    target_type: TargetType | None = None
    target: FloatOrStr | None = None
    schedules: tuple[FXTarfScheduleLeg | None, ...] | None = None
    target_adj_notional_or_strike: NotionalOrStrike | None = None
    payment_on_hitting_target: TargetPaymentType | None = None
    settlement_rate_option: str | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.Tarf, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXWorstOf(Instrument):
    legs: tuple[FXWorstOfLeg | None, ...] | None = None
    buy_sell: BuySell | None = None
    notional_amount: FloatOrStr | None = None
    best_or_worst: BestWorst | None = None
    settlement_date: DateOrTenor | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.WorstOf, alias='type')
    name: str | None = name_field()


@gs_dataclass
class FXWorstOfKO(Instrument):
    legs: tuple[FXWorstOfKOLeg | None, ...] | None = None
    buy_sell: BuySell | None = None
    best_or_worst: BestWorst | None = None
    expiration_date: DateOrTenor | None = None
    settlement_date: DateOrTenor | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    settlement_currency: Currency | None = None
    method_of_settlement: OptionSettlementMethod | None = None
    premium: FloatOrStr | None = None
    premium_currency: Currency | None = None
    premium_payment_date: str | None = None
    asset_class: AssetClass | None = static(AssetClass.FX)
    type_: AssetType | None = static(AssetType.WorstOfKO, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRAssetSwapFxdFlt(Instrument):
    asw_type: AswType | None = None
    clearing_house: SwapClearingHouse | None = None
    fee: float | None = None
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    fixed_rate_day_count_fraction: DayCountFraction | None = None
    fixed_first_stub: DateOrTenor | None = None
    fixed_rate_frequency: str | None = None
    fixed_holidays: str | None = None
    fixed_rate_business_day_convention: BusinessDayConvention | None = None
    fixed_rate: FloatOrStr | None = None
    floating_rate_currency: Currency | None = None
    floating_rate_day_count_fraction: DayCountFraction | None = None
    floating_first_stub: DateOrTenor | None = None
    floating_rate_frequency: str | None = None
    floating_rate_fx: float | None = None
    floating_holidays: str | None = None
    floating_maturity: DateOrTenor | None = None
    floating_rate_business_day_convention: BusinessDayConvention | None = None
    identifier: str | None = None
    identifier_type: str | None = None
    floating_rate_option: str | None = None
    floating_rate_designated_maturity: str | None = None
    termination_date: DateOrTenor | None = None
    pay_or_receive: PayReceive | None = None
    roll_convention: str | None = None
    notional_amount: FloatOrStr | None = None
    floating_rate_spread: FloatOrStr | None = None
    traded_clean_price: float | None = 100.0
    settlement_date: DateOrTenor | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.AssetSwapFxdFlt, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRAssetSwapFxdFxd(Instrument):
    asw_type: AswType | None = None
    buy_sell: BuySell | None = None
    fee: float | None = None
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    fixed_rate_day_count_fraction: DayCountFraction | None = None
    fixed_first_stub: DateOrTenor | None = None
    fixed_rate_frequency: str | None = None
    fixed_holidays: str | None = None
    fixed_rate_business_day_convention: BusinessDayConvention | None = None
    fixed_rate: FloatOrStr | None = None
    coupon: FloatOrStr | None = None
    fixed_rate_currency: Currency | None = None
    asset_day_count_fraction: DayCountFraction | None = None
    asset_first_stub: DateOrTenor | None = None
    asset_frequency: str | None = None
    asset_holidays: str | None = None
    asset_business_day_convention: BusinessDayConvention | None = None
    identifier: str | None = None
    identifier_type: str | None = None
    asset_maturity: DateOrTenor | None = None
    fixed_maturity: DateOrTenor | None = None
    roll_convention: str | None = None
    notional_amount: FloatOrStr | None = None
    fixed_amount: FloatOrStr | None = None
    clean_price: float | None = 100.0
    settlement_date: DateOrTenor | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.AssetSwapFxdFxd, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRBasisSwap(Instrument):
    termination_date: DateOrTenor | None = None
    notional_amount: FloatOrStr | None = None
    notional_currency: Currency | None = None
    effective_date: DateOrTenor | None = None
    principal_exchange: PrincipalExchange | None = None
    payer_spread: FloatOrStr | None = None
    payer_rate_option: str | None = None
    payer_designated_maturity: str | None = None
    payer_frequency: str | None = None
    payer_day_count_fraction: DayCountFraction | None = None
    payer_business_day_convention: BusinessDayConvention | None = None
    receiver_spread: FloatOrStr | None = None
    receiver_rate_option: str | None = None
    receiver_designated_maturity: str | None = None
    receiver_frequency: str | None = None
    receiver_day_count_fraction: DayCountFraction | None = None
    receiver_business_day_convention: BusinessDayConvention | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    clearing_house: SwapClearingHouse | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.BasisSwap, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRBondOption(Instrument):
    underlier: FloatOrStr | None = None
    notional_amount: FloatOrStr | None = None
    expiration_date: DateOrTenor | None = None
    option_type: OptionType | None = None
    effective_date: DateOrTenor | None = None
    strike: FloatOrStr | None = None
    strike_type: BondStrikeType | None = None
    premium: FloatOrStr | None = None
    premium_payment_date: DateOrTenor | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    settlement: SettlementType | None = None
    underlier_type: UnderlierType | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.BondOption, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRCMSOption(Instrument):
    cap_floor: str | None = None
    termination_date: DateOrTenor | None = None
    notional_currency: Currency | None = None
    notional_amount: FloatOrStr | None = None
    effective_date: DateOrTenor | None = None
    strike: FloatOrStr | None = None
    index: str | None = None
    rate_option: str | None = None
    multiplier: float | None = None
    premium: FloatOrStr | None = None
    premium_payment_date: DateOrTenor | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    start_date: DateOrTenor | None = None
    fee_payment_date: DateOrTenor | None = None
    buy_sell: BuySell | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.CMSOption, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRCMSOptionStrip(Instrument):
    cap_floor: str | None = None
    termination_date: DateOrTenor | None = None
    notional_currency: Currency | None = None
    notional_amount: FloatOrStr | None = None
    effective_date: DateOrTenor | None = None
    strike: FloatOrStr | None = None
    index: str | None = None
    floating_rate_frequency: str | None = None
    floating_rate_day_count_fraction: DayCountFraction | None = None
    floating_rate_business_day_convention: BusinessDayConvention | None = None
    reset_delay: str | None = None
    multiplier: float | None = None
    premium: FloatOrStr | None = None
    premium_payment_date: DateOrTenor | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    buy_sell: BuySell | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.CMSOptionStrip, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRCMSSpreadOption(Instrument):
    cap_floor: str | None = None
    termination_date: DateOrTenor | None = None
    notional_currency: Currency | None = None
    notional_amount: FloatOrStr | None = None
    effective_date: DateOrTenor | None = None
    strike: FloatOrStr | None = None
    index1_tenor: str | None = None
    index2_tenor: str | None = None
    premium: FloatOrStr | None = None
    premium_payment_date: DateOrTenor | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    buy_sell: BuySell | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.CMSSpreadOption, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRCMSSpreadOptionStrip(Instrument):
    cap_floor: str | None = None
    termination_date: DateOrTenor | None = None
    notional_currency: Currency | None = None
    notional_amount: FloatOrStr | None = None
    effective_date: DateOrTenor | None = None
    strike: FloatOrStr | None = None
    index1: str | None = None
    index2: str | None = None
    floating_rate_frequency: str | None = None
    floating_rate_day_count_fraction: DayCountFraction | None = None
    floating_rate_business_day_convention: BusinessDayConvention | None = None
    reset_delay: str | None = None
    premium: FloatOrStr | None = None
    premium_payment_date: DateOrTenor | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    buy_sell: BuySell | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.CMSSpreadOptionStrip, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRFixedLeg(Instrument):
    buy_sell: BuySell | None = None
    fixed_rate_day_count_fraction: DayCountFraction | None = None
    fixed_first_stub: DateOrTenor | None = None
    fixed_rate_frequency: str | None = None
    fixed_holidays: str | None = None
    fixed_last_stub: DateOrTenor | None = None
    fixed_rate_business_day_convention: BusinessDayConvention | None = None
    fixed_rate: FloatOrStr | None = None
    termination_date: DateOrTenor | None = None
    notional_currency: Currency | None = None
    principal_exchange: PrincipalExchange | None = None
    roll_convention: str | None = None
    notional_amount: FloatOrStr | None = None
    effective_date: DateOrTenor | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.FixedLeg, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRFloatLeg(Instrument):
    buy_sell: BuySell | None = None
    floating_rate_for_the_initial_calculation_period: float | None = None
    floating_rate_day_count_fraction: DayCountFraction | None = None
    floating_first_stub: DateOrTenor | None = None
    floating_rate_frequency: str | None = None
    floating_holidays: str | None = None
    floating_last_stub: DateOrTenor | None = None
    floating_rate_business_day_convention: BusinessDayConvention | None = None
    floating_rate_option: str | None = None
    floating_rate_designated_maturity: str | None = None
    termination_date: DateOrTenor | None = None
    notional_currency: Currency | None = None
    principal_exchange: PrincipalExchange | None = None
    roll_convention: str | None = None
    notional_amount: FloatOrStr | None = None
    floating_rate_spread: FloatOrStr | None = None
    effective_date: DateOrTenor | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.FloatLeg, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRSwap(Instrument):
    pay_or_receive: PayReceive | None = None
    termination_date: DateOrTenor | None = None
    notional_currency: Currency | None = None
    notional_amount: FloatOrStr | None = None
    effective_date: DateOrTenor | None = None
    principal_exchange: PrincipalExchange | None = None
    floating_rate_for_the_initial_calculation_period: float | None = None
    floating_rate_option: str | None = None
    floating_rate_designated_maturity: str | None = None
    floating_rate_spread: FloatOrStr | None = None
    floating_rate_frequency: str | None = None
    floating_rate_day_count_fraction: DayCountFraction | None = None
    floating_rate_business_day_convention: BusinessDayConvention | None = None
    fixed_rate: FloatOrStr | None = None
    fixed_rate_frequency: str | None = None
    fixed_rate_day_count_fraction: DayCountFraction | None = None
    fixed_rate_business_day_convention: BusinessDayConvention | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    clearing_house: SwapClearingHouse | None = None
    fixed_first_stub: DateOrTenor | None = None
    floating_first_stub: DateOrTenor | None = None
    fixed_last_stub: DateOrTenor | None = None
    floating_last_stub: DateOrTenor | None = None
    fixed_holidays: str | None = None
    floating_holidays: str | None = None
    roll_convention: str | None = None
    fixed_rate_accrual_convention: AccrualConvention | None = None
    floating_rate_accrual_convention: AccrualConvention | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.Swap, alias='type')
    name: str | None = name_field()

    def scale_in_place(self, scaling: float | None = None, check_resolved: bool = True):
        if scaling is None or scaling == 1:
            return
        if self.unresolved is None:
            if check_resolved:
                raise RuntimeError('Can only scale resolved instruments')
            if self.notional_amount is None or self.pay_or_receive is None:
                raise RuntimeError('Can only scale unresolved instruments with the buysell and primary size fields set')
            if any(a is not None and not isinstance(a, (int, float)) for a in [self.notional_amount, self.fee]):
                raise RuntimeError('All specified size fields must be numeric')
        self.notional_amount *= abs(scaling)

        if scaling < 0:
            flip_dict = {PayReceive.Pay: PayReceive.Receive, PayReceive.Receive: PayReceive.Pay}
            self.pay_or_receive = flip_dict[self.pay_or_receive]
            if check_resolved or self.fee is not None:
                self.fee *= -1
        return


@gs_dataclass
class IRSwaption(Instrument):
    pay_or_receive: PayReceive | None = None
    termination_date: DateOrTenor | None = None
    notional_currency: Currency | None = None
    effective_date: DateOrTenor | None = None
    notional_amount: FloatOrStr | None = None
    expiration_date: DateOrTenor | None = None
    floating_rate_option: str | None = None
    floating_rate_designated_maturity: str | None = None
    floating_rate_spread: float | None = None
    floating_rate_frequency: str | None = None
    floating_rate_day_count_fraction: DayCountFraction | None = None
    floating_rate_business_day_convention: BusinessDayConvention | None = None
    fixed_rate_frequency: str | None = None
    fixed_rate_day_count_fraction: DayCountFraction | None = None
    fixed_rate_business_day_convention: BusinessDayConvention | None = None
    strike: FloatOrStr | None = None
    premium: FloatOrStr | None = None
    premium_payment_date: DateOrTenor | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    clearing_house: SwapClearingHouse | None = None
    settlement: SwapSettlement | None = None
    buy_sell: BuySell | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.Swaption, alias='type')
    name: str | None = name_field()

    def scale_in_place(self, scaling: float | None = None, check_resolved: bool = True):
        if scaling is None or scaling == 1:
            return
        if self.unresolved is None:
            if check_resolved:
                raise RuntimeError('Can only scale resolved instruments')
            if self.notional_amount is None or self.buy_sell is None:
                raise RuntimeError('Can only scale unresolved instruments with the buysell and primary size fields set')
            if any(a is not None and not isinstance(a, (int, float)) for a in [self.notional_amount, self.fee]):
                raise RuntimeError('All specified size fields must be numeric')
        self.notional_amount *= abs(scaling)

        if scaling < 0:
            flip_dict = {BuySell.Buy: BuySell.Sell, BuySell.Sell: BuySell.Buy}
            self.buy_sell = flip_dict[self.buy_sell]
            if check_resolved or self.fee is not None:
                self.fee *= -1
        return


@gs_dataclass
class IRXccySwap(Instrument):
    termination_date: DateOrTenor | None = None
    notional_amount: FloatOrStr | None = None
    effective_date: DateOrTenor | None = None
    principal_exchange: PrincipalExchange | None = None
    payer_currency: Currency | None = None
    payer_spread: FloatOrStr | None = None
    payer_rate_option: str | None = None
    payer_designated_maturity: str | None = None
    payer_frequency: str | None = None
    payer_day_count_fraction: DayCountFraction | None = None
    payer_business_day_convention: BusinessDayConvention | None = None
    receiver_currency: Currency | None = None
    receiver_spread: FloatOrStr | None = None
    receiver_rate_option: str | None = None
    receiver_designated_maturity: str | None = None
    receiver_frequency: str | None = None
    receiver_day_count_fraction: DayCountFraction | None = None
    receiver_business_day_convention: BusinessDayConvention | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    initial_fx_rate: float | None = None
    payer_first_stub: DateOrTenor | None = None
    receiver_first_stub: DateOrTenor | None = None
    payer_last_stub: DateOrTenor | None = None
    receiver_last_stub: DateOrTenor | None = None
    payer_holidays: str | None = None
    receiver_holidays: str | None = None
    notional_reset_side: PayReceive | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.XccySwapMTM, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRXccySwapFixFix(Instrument):
    termination_date: DateOrTenor | None = None
    notional_amount: FloatOrStr | None = None
    receiver_notional_amount: FloatOrStr | None = None
    effective_date: DateOrTenor | None = None
    principal_exchange: PrincipalExchange | None = None
    payer_currency: Currency | None = None
    payer_rate: FloatOrStr | None = None
    payer_frequency: str | None = None
    payer_day_count_fraction: DayCountFraction | None = None
    payer_business_day_convention: BusinessDayConvention | None = None
    receiver_currency: Currency | None = None
    receiver_rate: FloatOrStr | None = None
    receiver_frequency: str | None = None
    receiver_day_count_fraction: DayCountFraction | None = None
    receiver_business_day_convention: BusinessDayConvention | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.XccySwapFixFix, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRXccySwapFixFlt(Instrument):
    pay_or_receive: PayReceive | None = None
    termination_date: DateOrTenor | None = None
    notional_amount: FloatOrStr | None = None
    effective_date: DateOrTenor | None = None
    principal_exchange: PrincipalExchange | None = None
    floating_rate_currency: Currency | None = None
    floating_rate_for_the_initial_calculation_period: float | None = None
    floating_rate_option: str | None = None
    floating_rate_designated_maturity: str | None = None
    floating_rate_spread: FloatOrStr | None = None
    floating_rate_frequency: str | None = None
    floating_rate_day_count_fraction: DayCountFraction | None = None
    floating_rate_business_day_convention: BusinessDayConvention | None = None
    fixed_rate_currency: Currency | None = None
    fixed_rate: FloatOrStr | None = None
    fixed_rate_frequency: str | None = None
    fixed_rate_day_count_fraction: DayCountFraction | None = None
    fixed_rate_business_day_convention: BusinessDayConvention | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    fixed_first_stub: DateOrTenor | None = None
    floating_first_stub: DateOrTenor | None = None
    fixed_last_stub: DateOrTenor | None = None
    floating_last_stub: DateOrTenor | None = None
    fixed_holidays: str | None = None
    floating_holidays: str | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.XccySwapFixFlt, alias='type')
    name: str | None = name_field()


@gs_dataclass
class IRXccySwapFltFlt(Instrument):
    termination_date: DateOrTenor | None = None
    notional_amount: FloatOrStr | None = None
    effective_date: DateOrTenor | None = None
    principal_exchange: PrincipalExchange | None = None
    payer_currency: Currency | None = None
    payer_spread: FloatOrStr | None = None
    payer_rate_option: str | None = None
    payer_designated_maturity: str | None = None
    payer_frequency: str | None = None
    payer_day_count_fraction: DayCountFraction | None = None
    payer_business_day_convention: BusinessDayConvention | None = None
    receiver_currency: Currency | None = None
    receiver_spread: FloatOrStr | None = None
    receiver_rate_option: str | None = None
    receiver_designated_maturity: str | None = None
    receiver_frequency: str | None = None
    receiver_day_count_fraction: DayCountFraction | None = None
    receiver_business_day_convention: BusinessDayConvention | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    fee_payment_date: DateOrTenor | None = None
    payer_first_stub: DateOrTenor | None = None
    receiver_first_stub: DateOrTenor | None = None
    payer_last_stub: DateOrTenor | None = None
    receiver_last_stub: DateOrTenor | None = None
    payer_holidays: str | None = None
    receiver_holidays: str | None = None
    receiver_amount: FloatOrStr | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.XccySwap, alias='type')
    name: str | None = name_field()


@gs_dataclass
class MacroBasket(Instrument):
    cap_floor: str | None = None
    termination_date: DateOrTenor | None = None
    notional_currency: Currency | None = None
    notional_amount: FloatOrStr | None = None
    effective_date: DateOrTenor | None = None
    strike: FloatOrStr | None = None
    index: str | None = None
    rate_option: str | None = None
    multiplier: float | None = None
    premium: FloatOrStr | None = None
    premium_payment_date: DateOrTenor | None = None
    fee: float | None = 0.0
    fee_currency: Currency | None = None
    start_date: DateOrTenor | None = None
    fee_payment_date: DateOrTenor | None = None
    buy_sell: BuySell | None = None
    asset_class: AssetClass | None = static(AssetClass.Cross_Asset)
    type_: AssetType | None = static(AssetType.MacroBasket, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CommodOTCOption(Instrument):
    buy_sell: BuySell | None = None
    quantity: FloatOrStr | None = None
    start: DateOrTenor | None = None
    number_of_periods: int | None = None
    quantity_unit: str | None = None
    settlement: str | None = None
    premium_summary: FloatOrStr | None = None
    legs: tuple[CommodOTCOptionLeg | None, ...] | None = None
    end: DateOrTenor | None = None
    quantity_period: Period | None = None
    strategy: str | None = None
    asset_class: AssetClass | None = static(AssetClass.Commod)
    type_: AssetType | None = static(AssetType.OptionStrategy, alias='type')
    name: str | None = name_field()


@gs_dataclass
class EqSynthetic(Instrument):
    underlier: FloatOrStr | None = None
    expiry: DateOrTenor | None = None
    currency: Currency | None = None
    swap_type: SwapType | None = SwapType.Eq_Synthetic_OET
    buy_sell: BuySell | None = None
    underlier_type: UnderlierType | None = None
    effective_date: Date | None = None
    num_of_underlyers: float | None = None
    rate_tenor: str | None = None
    forwardstartingfixednotional: float | None = None
    forwardstartingnotionalprecision: float | None = None
    forwardstartingtype: str | None = None
    commission: float | None = None
    commission_units: str | None = None
    quantity: str | None = None
    strike: float | None = None
    initial_valuation_date: str | None = None
    schedule_type: str | None = None
    oet_terms: tuple[EqSyntheticOETTerms | None, ...] | None = None
    dividend_pay_ratio: float | None = None
    trade_date: str | None = None
    strike_date: str | None = None
    fx_data_source: str | None = None
    rate_option: str | None = None
    settlement_currency: Currency | None = None
    settlement_delay: str | None = None
    eq_leg: tuple[EqSyntheticLeg | None, ...] | None = None
    funding_leg: tuple[EqSyntheticLeg | None, ...] | None = None
    valuation_bdc: float | None = None
    payment_bdc: float | None = None
    commission_type: str | None = None
    designated_maturity: str | None = None
    reset_delay: str | None = None
    payment_delay: str | None = None
    compounded_funding: float | None = None
    generate_programmed_dates: float | None = None
    asset_class: AssetClass | None = static(AssetClass.Equity)
    type_: AssetType | None = static(AssetType.Synthetic, alias='type')
    name: str | None = name_field()


@gs_dataclass
class InvoiceSpread(Instrument):
    buy_sell: BuySell | None = None
    notional_amount: FloatOrStr | None = None
    underlier: FloatOrStr | None = None
    swap: IRSwap | None = None
    future: IRBondFuture | None = None
    asset_class: AssetClass | None = static(AssetClass.Rates)
    type_: AssetType | None = static(AssetType.InvoiceSpread, alias='type')
    name: str | None = name_field()


@gs_dataclass
class CSLPython(Instrument):
    class_name: str | None = None
    denominated: Currency | None = None
    double_params: tuple[CSLDouble | None, ...] | None = None
    date_params: tuple[CSLDate | None, ...] | None = None
    string_params: tuple[CSLString | None, ...] | None = None
    simple_schedule_params: tuple[CSLSimpleSchedule | None, ...] | None = None
    schedule_params: tuple[CSLSchedule | None, ...] | None = None
    currency_params: tuple[CSLCurrency | None, ...] | None = None
    stock_params: tuple[CSLStock | None, ...] | None = None
    index_params: tuple[CSLIndex | None, ...] | None = None
    fx_cross_params: tuple[CSLFXCross | None, ...] | None = None
    double_array_params: tuple[CSLDoubleArray | None, ...] | None = None
    date_array_params: tuple[CSLDateArray | None, ...] | None = None
    string_array_params: tuple[CSLStringArray | None, ...] | None = None
    simple_schedule_array_params: tuple[CSLSimpleScheduleArray | None, ...] | None = None
    schedule_array_params: tuple[CSLScheduleArray | None, ...] | None = None
    currency_array_params: tuple[CSLCurrencyArray | None, ...] | None = None
    stock_array_params: tuple[CSLStockArray | None, ...] | None = None
    index_array_params: tuple[CSLIndexArray | None, ...] | None = None
    fx_cross_array_params: tuple[CSLFXCrossArray | None, ...] | None = None
    asset_class: AssetClass | None = static(AssetClass.Cross_Asset)
    type_: AssetType | None = static(AssetType.CSL, alias='type')
    name: str | None = name_field()
