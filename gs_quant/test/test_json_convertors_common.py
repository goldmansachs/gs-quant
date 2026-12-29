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

import pytest

from gs_quant.common import CurrencyParameter, DoubleParameter
from gs_quant.json_convertors_common import decode_risk_measure


def test_parameters_decode_to_the_family_member_their_type_names():
    measure = decode_risk_measure(
        {
            'name': 'IRDelta',
            'assetClass': 'Rates',
            'measureType': 'Delta',
            'parameters': {'parameterType': 'Currency', 'value': 'EUR'},
        }
    )
    assert measure.parameters == CurrencyParameter(value='EUR')
    assert decode_risk_measure(
        {'measureType': 'Vega', 'parameters': {'parameterType': 'double', 'value': '2'}}
    ).parameters == DoubleParameter(value=2.0)


def test_an_unknown_parameter_type_raises():
    with pytest.raises(ValueError, match='No RiskMeasureParameter subclass'):
        decode_risk_measure({'measureType': 'Vega', 'parameters': {'parameterType': 'NotAType', 'value': 1}})
