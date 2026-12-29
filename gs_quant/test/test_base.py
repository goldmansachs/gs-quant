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

from enum import Enum

import pytest
from pydantic import ValidationError

from gs_quant.base import Base, EnumBase, HashableDict, gs_dataclass
from gs_quant.instrument.core import Security


class TestEnum(EnumBase, Enum):
    Enum_1 = 'Enum_1'
    Enum_2 = 'Enum_2'


@gs_dataclass
class BaseSubclass(Base):
    instance_attr: str | None = None
    attr_1: str | None = None
    attr_2: tuple[float | str, ...] | None = ()
    attr_3: tuple[str | None, ...] | str | None = None
    attr_4: tuple[int] | None = None
    attr_5: tuple[int, str] | None = None
    attr_6: TestEnum | None = None


def test_camel_case_args():
    obj = BaseSubclass(instanceAttr="test")
    assert obj.instance_attr == "test"


def test_hashable_dict_keys_ignore_item_order():
    first = HashableDict({'shocks': {'1y': 5.0, '5y': -2.0}, 'currency': 'USD'})
    reordered = HashableDict({'currency': 'USD', 'shocks': {'5y': -2.0, '1y': 5.0}})

    assert first == reordered
    assert {first: 'price'}[reordered] == 'price'


def test_base_getter():
    obj = BaseSubclass(instance_attr="test")

    assert obj.instanceAttr == "test"


def test_base_setter():
    obj = BaseSubclass()

    obj.instanceAttr = "test"
    assert obj.instance_attr == "test"


def test_setter_coercion():
    obj = BaseSubclass(
        instance_attr='test',
        attr_1=None,
        attr_2=('test', 1.0, 1),
        attr_3='test',
        attr_4=(1,),
        attr_5=(3, 'test'),
        attr_6=TestEnum.Enum_1,
    )
    assert obj.attr_2 == ('test', 1.0, 1.0)
    obj.attr_1 = 'Enum_1'
    assert isinstance(obj.attr_1, str)
    obj.attr_1 = TestEnum.Enum_1
    assert obj.attr_1 == 'Enum_1' and isinstance(obj.attr_1, str)
    obj.attr_2 = [1, 2, 3]
    assert obj.attr_2 == (1.0, 2.0, 3.0)
    obj.attr_3 = [None, 'test', None]
    assert obj.attr_3 == (None, 'test', None)
    obj.attr_5 = [0, 'test']
    assert obj.attr_5 == (0, 'test')
    obj.attr_6 = TestEnum.Enum_2
    assert obj.attr_6 is TestEnum.Enum_2
    obj.attr_6 = 'enum_1'
    assert obj.attr_6 is TestEnum.Enum_1
    with pytest.raises(ValidationError):
        obj.attr_4 = (1, 1, 1)


def test_security_from_dict():
    # Input dictionary
    input_dict = {
        '$type': 'LegDefinition',
        'bbid': 'TYU5 Comdty',
        'calculationTime': 13379,
        'properties': {'buysell': 'Buy', 'identifier': 'TYU5 Comdty', 'identifiertype': 'BloombergID', 'quantity': 1.0},
        'queueingTime': 157,
    }

    # Construct Security object
    security = Security.from_dict(input_dict)

    # Assertions
    assert security.bbid == 'TYU5 Comdty'
