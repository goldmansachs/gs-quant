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

import copy
import dataclasses
import functools
import inspect
import json
import logging
import re
import sys
import threading
from abc import ABC, ABCMeta, abstractmethod
from collections import namedtuple
from collections.abc import Iterable, Mapping
from dataclasses import MISSING, dataclass
from enum import Enum, EnumMeta
from types import MappingProxyType
from typing import Annotated, Any, Callable, ClassVar, Optional, Union, get_args, get_origin

import pydantic_core
from inflection import camelize, underscore
from pydantic import (
    AfterValidator,
    BeforeValidator,
    ConfigDict,
    Discriminator,
    PlainSerializer,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    Tag,
    TypeAdapter,
    WrapValidator,
    model_serializer,
)
from pydantic.dataclasses import dataclass as pydantic_dataclass, rebuild_dataclass

from gs_quant.context_base import ContextBase, ContextMeta

_logger = logging.getLogger(__name__)


def _exclude_none(o):
    return o is None


def _exclude_always(_o):
    return True


def is_iterable(o, t):
    return isinstance(o, Iterable) and all(isinstance(it, t) for it in o)


def is_instance_or_iterable(o, t):
    return isinstance(o, t) or is_iterable(o, t)


def camelcase(name: str) -> str:
    name = re.sub(r'^[\-_.]', '', name)
    if not name:
        return name
    return name[0].lower() + re.sub(r'[\-_.\s]([a-z0-9])', lambda m: m.group(1).upper(), name[1:])


GS_CONFIG = ConfigDict(
    alias_generator=camelcase,
    validate_by_name=True,
    validate_by_alias=True,
    extra='ignore',
    # Base.__setattr__ validates; pydantic's own validating setter would bypass the static-field check
    validate_assignment=False,
    coerce_numbers_to_str=True,
    arbitrary_types_allowed=True,
    defer_build=True,
    validate_default=True,
)


def gs_dataclass(
    cls=None,
    /,
    *,
    order: bool = False,
    frozen: bool = False,
    repr: bool = False,
    alias_generator: Callable[[str], str] | None = camelcase,
):
    def wrap(c):
        config = GS_CONFIG if alias_generator is camelcase else ConfigDict(GS_CONFIG, alias_generator=alias_generator)
        c = pydantic_dataclass(c, config=config, unsafe_hash=True, repr=repr, order=order, frozen=frozen)
        _route_lazy_build_through_lock(c)
        _copy_inherited_fields(c)
        _add_dataclasses_json_metadata(c)
        return c

    return wrap if cls is None else wrap(cls)


def static(default: Any, alias: str | None = None) -> Any:
    return dataclasses.field(init=False, default=default, metadata={'alias': alias} if alias else {})


static_field = static


def renamed(alias: str, default: Any = None) -> Any:
    return dataclasses.field(default=default, metadata={'alias': alias})


def name_field() -> Any:
    return dataclasses.field(default=None, metadata={'exclude': True})


_registry_version = [0]
_adapter = functools.lru_cache(maxsize=None)(TypeAdapter)
_underscore = functools.lru_cache(maxsize=None)(underscore)
if sys.version_info >= (3, 14):
    from annotationlib import Format

    _UNEVALUATED_ANNOTATIONS = {'annotation_format': Format.FORWARDREF}
else:
    _UNEVALUATED_ANNOTATIONS = {}


def _pydantic_owner(cls: type) -> type | None:
    for c in cls.__mro__:
        if '__pydantic_fields__' in c.__dict__:
            return c
    return None


def _init_owner(cls: type) -> type:
    return next(c for c in cls.__mro__ if '__init__' in c.__dict__)


# Two threads building one class at once can leave it with a validator that cannot validate assignment
_build_lock = threading.RLock()
_LAZILY_BUILT = ('__pydantic_core_schema__', '__pydantic_validator__', '__pydantic_serializer__')


def _ensure_built(cls: type) -> bool:
    if getattr(cls, '__pydantic_complete__', True):
        return True
    with _build_lock:
        owner = _pydantic_owner(cls)
        if not owner.__pydantic_complete__:
            # Depth 0 resolves annotations in the class's own module, never in whichever frame happened to call
            rebuild_dataclass(owner, raise_errors=False, _parent_namespace_depth=0)
            _route_lazy_build_through_lock(owner)
        return bool(owner.__pydantic_complete__)


def _route_lazy_build_through_lock(cls: type) -> None:
    for name in _LAZILY_BUILT:
        placeholder = cls.__dict__.get(name)
        if '_attempt_rebuild' in getattr(type(placeholder), '__slots__', ()):
            placeholder._attempt_rebuild = functools.partial(_built_attribute, cls, name)


def _built_attribute(cls: type, name: str, **_: Any) -> Any:
    return getattr(cls, name) if _ensure_built(cls) else None


def _expect_mapping(cls: type, values: Any) -> None:
    if not isinstance(values, Mapping):
        raise TypeError(f'{cls.__name__}.from_dict expects a mapping, not {type(values).__name__}')


def _lists(value: Any) -> Any:
    if isinstance(value, (tuple, list)):
        return [_lists(v) for v in value]
    if isinstance(value, dict):
        return {k: _lists(v) for k, v in value.items()}
    return value


def _tag(value: Any) -> str:
    return str(value.value).lower() if isinstance(value, Enum) else str(value).lower()


def _subclasses_breadth_first(cls: type) -> list:
    ordered, seen = [cls], {cls}
    for c in ordered:
        for sub in type.__subclasses__(c):
            if sub not in seen:
                seen.add(sub)
                ordered.append(sub)
    return ordered[1:]


class RiskKey(namedtuple('RiskKey', ('provider', 'date', 'market', 'params', 'scenario', 'risk_measure'))):
    @property
    def ex_measure(self):
        from gs_quant.target.common import RiskRequestParameters  # noqa

        return RiskKey(
            self.provider,
            self.date,
            self.market,
            RiskRequestParameters(self.params.csa_term, self.params.raw_results, False, self.params.market_behaviour),
            self.scenario,
            None,
        )

    @property
    def ex_historical_diddle(self):
        from gs_quant.target.common import RiskRequestParameters  # noqa

        return RiskKey(
            self.provider,
            self.date,
            self.market,
            RiskRequestParameters(self.params.csa_term, self.params.raw_results, False, self.params.market_behaviour),
            self.scenario,
            self.risk_measure,
        )

    @property
    def fields(self):
        return self._fields


class EnumBase:
    @classmethod
    def _missing_(cls: EnumMeta, key):
        if not isinstance(key, str):
            key = str(key)
        return next((m for m in cls.__members__.values() if m.value.lower() == key.lower()), None)

    def __reduce_ex__(self, protocol):
        return self.__class__, (self.value,)

    def __lt__(self: EnumMeta, other):
        return self.value < other.value

    def __repr__(self):
        return str(self)

    def __str__(self):
        return self.value


class HashableDict(dict):
    @staticmethod
    def hashables(in_dict) -> tuple:
        hashables = []
        for it in in_dict.items():
            if isinstance(it[1], dict):
                hashables.append((it[0], frozenset(HashableDict.hashables(it[1]))))
            else:
                hashables.append(it)
        return tuple(hashables)

    def __hash__(self):
        return hash(frozenset(HashableDict.hashables(self)))


class DictBase(HashableDict):
    _PROPERTIES = set()

    def __init__(self, *args, **kwargs):
        if self._PROPERTIES:
            invalid_arg = next((k for k in kwargs.keys() if k not in self._PROPERTIES), None)
            if invalid_arg is not None:
                raise AttributeError(f"'{self.__class__.__name__}' has no attribute '{invalid_arg}'")

        super().__init__(
            *args, **{camelize(k, uppercase_first_letter=False): v for k, v in kwargs.items() if v is not None}
        )

    def __getitem__(self, item):
        return super().__getitem__(camelize(item, uppercase_first_letter=False))

    def __setitem__(self, key, value):
        if value is not None:
            return super().__setitem__(camelize(key, uppercase_first_letter=False), value)

    def __getattr__(self, item):
        if self._PROPERTIES:
            if _underscore(item) in self._PROPERTIES:
                return self.get(item)
        elif item in self:
            return self[item]

        raise AttributeError(f"'{self.__class__.__name__}' has no attribute '{item}'")

    def __setattr__(self, key, value):
        if key in dir(self):
            return super().__setattr__(key, value)
        elif self._PROPERTIES and _underscore(key) not in self._PROPERTIES:
            raise AttributeError(f"'{self.__class__.__name__}' has no attribute '{key}'")

        self[key] = value

    @classmethod
    def properties(cls) -> set:
        return cls._PROPERTIES


@dataclass
class Market(ABC):
    def __hash__(self):
        return hash(self.market or self.location)

    def __eq__(self, other):
        return (self.market or self.location) == (other.market or other.location)

    def __lt__(self, other):
        return repr(self) < repr(other)

    @property
    @abstractmethod
    def market(self): ...

    @property
    @abstractmethod
    def location(self): ...

    def to_dict(self):
        return self.market.to_dict()

    def clone(self, **kwargs):
        clone_kwargs = {k: getattr(self, k, None) for k in inspect.signature(self.__init__).parameters.keys()}
        clone_kwargs.update(kwargs)
        return self.__class__(**clone_kwargs)


class _BaseMeta(ABCMeta):
    # pydantic reassigns __init__ whenever a deferred class builds, so a per-class wrapper would be lost
    def __call__(cls, *args, **kwargs):
        _ensure_built(cls)
        if (args or kwargs) and cls._normalises_init():
            kwargs = cls._normalise_kwargs(kwargs, strict=True)
            if args:
                names = cls._init_field_names()
                if len(args) > len(names):
                    raise TypeError(
                        f'{cls.__name__}() takes {len(names)} positional arguments but {len(args)} were given'
                    )
                for name, value in zip(names, args):
                    if name in kwargs:
                        raise TypeError(f"{cls.__name__}() got multiple values for argument '{name}'")
                    kwargs[name] = value
                args = ()
        return super().__call__(*args, **kwargs)

    @property
    def __signature__(cls) -> inspect.Signature | None:
        cached = cls.__dict__.get('_signature_cache')
        if cached is not None:
            return cached
        init_owner = _init_owner(cls)
        if init_owner is object:
            return None
        if init_owner is not _pydantic_owner(cls):
            sig = inspect.signature(init_owner.__init__, **_UNEVALUATED_ANNOTATIONS)
            return sig.replace(parameters=tuple(sig.parameters.values())[1:])
        cls._signature_cache = inspect.Signature(
            [
                inspect.Parameter(
                    f.name,
                    inspect.Parameter.POSITIONAL_OR_KEYWORD,
                    default=None if f.default is MISSING else f.default,
                    annotation=f.type,
                )
                for f in dataclasses.fields(cls)
                if f.init
            ]
        )
        return cls._signature_cache

    # pydantic assigns its own signature when a class builds; this property must keep winning
    @__signature__.setter
    def __signature__(cls, value):
        pass


class Base(metaclass=_BaseMeta):
    _discriminator: ClassVar[Mapping[str, str]] = {}
    _tag_aliases: ClassVar[Mapping[str, str]] = {}
    _overlay: ClassVar[bool] = False
    _no_dispatch: ClassVar[bool] = False

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        _registry_version[0] += 1

    @classmethod
    def _fields_by_name(cls) -> Mapping[str, dataclasses.Field]:
        cached = cls.__dict__.get('_fields_by_name_cache')
        if cached is None:
            fields = dataclasses.fields(cls) if dataclasses.is_dataclass(cls) else ()
            cached = cls._fields_by_name_cache = MappingProxyType({f.name: f for f in fields})
        return cached

    @classmethod
    def _init_field_names(cls) -> tuple:
        cached = cls.__dict__.get('_init_field_names_cache')
        if cached is None:
            cached = cls._init_field_names_cache = tuple(n for n, f in cls._fields_by_name().items() if f.init)
        return cached

    @classmethod
    def _normalises_init(cls) -> bool:
        cached = cls.__dict__.get('_normalises_init_cache')
        if cached is None:
            owner = _pydantic_owner(cls)
            cached = cls._normalises_init_cache = owner is not None and _init_owner(cls) is owner
        return cached

    def __setattr__(self, key, value):
        cls = type(self)
        if key.startswith('_') or not dataclasses.is_dataclass(cls):
            return object.__setattr__(self, key, value)
        fields = cls._fields_by_name()
        field_ = fields.get(key) or fields.get(cls._names_by_wire().get(key) or cls._field_name(key))
        if field_ is None:
            return object.__setattr__(self, key, value)
        if not field_.init:
            raise ValueError(f'{key} cannot be set')
        owned = getattr(cls, '__pydantic_fields__', None)
        if owned is None or field_.name not in owned:
            return object.__setattr__(self, field_.name, value)
        state = self.__dict__
        if len(state) < len(owned):
            # validate_assignment reads every field, and one without a class default has none until __init__ sets it
            for name in owned.keys() - state.keys():
                if not hasattr(cls, name):
                    state[name] = None
        # validate_assignment rebuilds __dict__ from the owner's fields alone, dropping any other instance state
        extras = None if state.keys() <= owned.keys() else {k: v for k, v in state.items() if k not in owned}
        _ensure_built(cls)
        cls.__pydantic_validator__.validate_assignment(self, field_.name, value)
        if extras:
            self.__dict__.update(extras)

    @classmethod
    def _wire_names(cls) -> Mapping[str, str]:
        cached = cls.__dict__.get('_wire_names_cache')
        if cached is not None:
            return cached
        if not dataclasses.is_dataclass(cls):
            return {}
        if _pydantic_owner(cls) is None:
            cls._wire_names_cache = {f.name: f.name for f in dataclasses.fields(cls)}
            return cls._wire_names_cache
        complete = _ensure_built(cls)
        generator = cls.__pydantic_config__.get('alias_generator')
        names = {n: i.alias or (generator(n) if generator else n) for n, i in cls.__pydantic_fields__.items()}
        if complete:
            cls._wire_names_cache = names
        return names

    @classmethod
    def _names_by_wire(cls) -> Mapping[str, str]:
        cached = cls.__dict__.get('_names_by_wire_cache')
        if cached is not None:
            return cached
        by_wire = {wire: name for name, wire in cls._wire_names().items()}
        if '_wire_names_cache' in cls.__dict__:
            cls._names_by_wire_cache = by_wire
        return by_wire

    @classmethod
    def _is_renamed(cls, name: str) -> bool:
        info = getattr(cls, '__pydantic_fields__', {}).get(name)
        return info is not None and (info.alias_priority or 0) > 1

    @classmethod
    def _field_name(cls, key: str) -> str:
        if key in cls._fields_by_name():
            return key
        by_wire = cls._names_by_wire()
        if key in by_wire:
            return by_wire[key]
        snake = key if key.isupper() else _underscore(key)
        return by_wire.get(snake, snake)

    @classmethod
    def _normalise_kwargs(cls, kwargs: Mapping[str, Any], strict: bool) -> dict:
        fields = cls._fields_by_name()
        out = {}
        for key, value in kwargs.items():
            name = cls._field_name(key)
            field_ = fields.get(name)
            unknown = field_ is None or not field_.init
            if unknown and not strict:
                continue
            if name != key and name in kwargs:
                raise ValueError(f'{key} and {name} both specified')
            if unknown:
                raise TypeError(f"{cls.__name__}.__init__() got an unexpected keyword argument '{key}'")
            out[name] = value
        return out

    def __getattr__(self, item):
        if not item.startswith('_'):
            cls = type(self)
            name = cls._field_name(item)
            if name != item and name in cls._fields_by_name():
                return getattr(self, name)
        raise AttributeError(f"'{type(self).__name__}' object has no attribute '{item}'")

    def __repr__(self):
        name = getattr(self, 'name', None)
        return f'{name} ({type(self).__name__})' if name is not None else object.__repr__(self)

    def to_dict(self, encode_json: bool = False) -> dict:
        if not dataclasses.is_dataclass(type(self)):
            return {}
        _ensure_built(type(self))
        dumped = _adapter(type(self)).dump_python(
            self, mode='json' if encode_json else 'python', by_alias=True, exclude_none=True
        )
        return _lists(dumped)

    def to_json(self, **json_kwargs) -> str:
        return json.dumps(self.to_dict(encode_json=True), **json_kwargs)

    @classmethod
    def from_dict(cls, values: Mapping[str, Any], infer_missing: bool = False):
        if isinstance(values, cls):
            return values
        _expect_mapping(cls, values)
        if cls._is_family_base():
            member = cls._resolve(values)
            if member is not cls:
                return member.from_dict(values)
        _ensure_built(cls)
        return _adapter(cls).validate_python(cls._normalise_kwargs(values, strict=False))

    @classmethod
    def from_json(cls, s: str, **kwargs):
        return cls.from_dict(json.loads(s, **kwargs))

    def as_dict(self, as_camel_case: bool = False) -> dict:
        """Dictionary of the public, non-null properties and values"""
        cls = type(self)
        ret = {}
        for name, wire in cls._wire_names().items():
            value = getattr(self, name)
            if value is not None:
                key = wire if cls._is_renamed(name) else name
                ret[camelize(key, uppercase_first_letter=False) if as_camel_case else key] = value
        return ret

    def clone(self, **kwargs):
        """
        Clone this object, overriding specified values

        :param kwargs: property names and values, e.g. swap.clone(fixed_rate=0.01)

        **Examples**

        To change the market data location of the default context:

        >>> from gs_quant.instrument import IRCap
        >>> cap = IRCap('5y', 'GBP')
        >>>
        >>> new_cap = cap.clone(cap_rate=0.01)
        """
        return dataclasses.replace(self, **self._normalise_kwargs(kwargs, strict=True))

    @classmethod
    def properties(cls) -> set:
        """The public property names of this class"""
        return {f[:-1] if f[-1] == '_' else f for f in cls._fields_by_name()}

    @classmethod
    def properties_init(cls) -> set:
        """The public property names of this class"""
        return {f[:-1] if f[-1] == '_' else f for f, v in cls._fields_by_name().items() if v.init}

    @classmethod
    def default_instance(cls):
        """
        Construct a default instance of this type
        """
        return cls(**{f.name: None if f.default is MISSING else f.default for f in dataclasses.fields(cls) if f.init})

    def from_instance(self, instance):
        """
        Copy the values from an existing instance of the same type to our self
        :param instance: from which to copy:
        :return:
        """
        if not isinstance(instance, type(self)):
            raise ValueError('Can only use from_instance with an object of the same type')
        for field_ in dataclasses.fields(type(self)):
            if field_.init:
                object.__setattr__(self, field_.name, getattr(instance, field_.name))

    @classmethod
    def _decode_member(cls, value):
        if value is None or isinstance(value, cls) or not isinstance(value, Mapping):
            return value
        return cls.from_dict(value)

    @classmethod
    def _validate_member(cls, value, handler):
        decoded = cls._decode_member(value)
        # A null input still goes through the type's own check, so a null array element keeps raising
        return None if decoded is None and value is not None else handler(decoded)

    @classmethod
    def _discriminator_key(cls) -> tuple | None:
        fields = cls._fields_by_name()
        key = []
        for name in cls._discriminator:
            field_ = fields.get(name)
            if field_ is None or field_.init or field_.default is MISSING:
                return None
            key.append(_tag(field_.default))
        return tuple(key)

    @classmethod
    def _is_family_base(cls) -> bool:
        return '_discriminator' in cls.__dict__ and cls._discriminator_key() is None

    @classmethod
    def _members(cls) -> Mapping[tuple, type]:
        cached = cls.__dict__.get('_members_cache')
        if cached is None or cached[0] != _registry_version[0]:
            members = {}
            candidates = [sub for sub in _subclasses_breadth_first(cls) if not sub.__dict__.get('_no_dispatch')]
            for sub in candidates:
                key = sub._discriminator_key()
                if key is not None:
                    members.setdefault(key, sub)
            overlays = {}
            for sub in candidates:
                if sub.__dict__.get('_overlay'):
                    key = sub._discriminator_key()
                    if key in overlays:
                        raise TypeError(f'{overlays[key].__name__} and {sub.__name__} both overlay {key}')
                    overlays[key] = members[key] = sub
            cached = (_registry_version[0], MappingProxyType(members))
            cls._members_cache = cached
        return cached[1]

    @classmethod
    def _resolve(cls, values: Mapping[str, Any]) -> type:
        key = tuple(
            _tag(cls._tag_aliases.get(v, v) if isinstance(v, str) else v)
            for v in (values.get(wire, values.get(name)) for name, wire in cls._discriminator.items())
        )
        member = cls._members().get(key)
        if member is None:
            raise ValueError(f'No {cls.__name__} subclass for {dict(zip(cls._discriminator.values(), key))}')
        return member


def _unvalidated(cls: type, **values: Any):
    state = {}
    for field_ in dataclasses.fields(cls):
        if field_.name in values:
            state[field_.name] = values[field_.name]
        elif field_.default is not MISSING:
            state[field_.name] = field_.default
        elif field_.default_factory is not MISSING:
            state[field_.name] = field_.default_factory()
        else:
            raise TypeError(f"{cls.__name__}() missing required argument: '{field_.name}'")
    instance = object.__new__(cls)
    instance.__dict__.update(state)
    return instance


class _KeepsNones(Base):
    _drops_none: ClassVar[frozenset[str]] = frozenset()

    @classmethod
    def _keeps_none(cls, name: str) -> bool:
        return name not in cls._drops_none and not cls.__pydantic_fields__[name].exclude

    @model_serializer(mode='wrap')
    def _serialize_with_nones(self, handler: SerializerFunctionWrapHandler, info: SerializationInfo) -> Any:
        out = handler(self)
        if not info.exclude_none or not isinstance(out, dict):
            return out
        cls = type(self)
        ordered = {}
        for name, wire in cls._wire_names().items():
            key = wire if info.by_alias else name
            if key in out:
                ordered[key] = out.pop(key)
            elif getattr(self, name) is None and cls._keeps_none(name):
                ordered[key] = None
        ordered.update(out)
        return ordered


def _dump_to_dict(value: Any, info: SerializationInfo) -> Any:
    out = value.to_dict()
    return pydantic_core.to_jsonable_python(out) if info.mode == 'json' else out


def _dump_runtime_type(value: Any, info: SerializationInfo) -> Any:
    cls = type(value)
    if dataclasses.is_dataclass(cls) and _pydantic_owner(cls) is not None:
        _ensure_built(cls)
        return _adapter(cls).dump_python(value, mode=info.mode, by_alias=True, exclude_none=True)
    if isinstance(value, Mapping):
        return {k: _dump_runtime_type(v, info) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return type(value)(_dump_runtime_type(v, info) for v in value)
    if hasattr(value, 'to_dict'):
        return _dump_to_dict(value, info)
    return pydantic_core.to_jsonable_python(value) if info.mode == 'json' else value


class Polymorphic:
    def __class_getitem__(cls, base: type) -> Any:
        return Annotated[
            base, WrapValidator(base._validate_member), PlainSerializer(_dump_runtime_type, when_used='unless-none')
        ]


def _statics(cls: type) -> dict:
    generator = (getattr(cls, '__pydantic_config__', None) or {}).get('alias_generator')
    return {
        f.name: (f.metadata.get('alias') or (generator(f.name) if generator else f.name), _tag(f.default))
        for f in dataclasses.fields(cls)
        if not f.init and f.default is not MISSING and f.default is not None
    }


def _static_discriminator(members: tuple) -> tuple:
    statics = [_statics(m) for m in members]
    for name, (wire, _) in statics[0].items():
        found = [s.get(name) for s in statics]
        if all(f is not None and f[0] == wire for f in found):
            tags = [f[1] for f in found]
            if len(set(tags)) == len(tags):
                return name, wire, tags
    raise TypeError(f'No static field tells {", ".join(m.__name__ for m in members)} apart')


def _schema_class(schema: Mapping) -> type | None:
    while schema is not None:
        if 'cls' in schema:
            return schema['cls']
        schema = schema.get('schema')
    return None


def _union_member(member: Any, handler) -> type:
    if isinstance(member, type):
        return member
    cls = _schema_class(handler.resolve_ref_schema(handler.generate_schema(member)))
    if cls is None:
        raise TypeError(f'{member} is not a dataclass that a StaticUnion can tell apart')
    return cls


class _StaticTags:
    def __get_pydantic_core_schema__(self, source: Any, handler) -> Any:
        members = tuple(_union_member(m, handler) for m in get_args(source))
        name, wire, tags = _static_discriminator(members)

        def static_tag(value: Any) -> str | None:
            tag = value.get(wire, value.get(name)) if isinstance(value, Mapping) else getattr(value, name, None)
            return None if tag is None else _tag(tag)

        tagged = tuple(Annotated[m, Tag(t)] for m, t in zip(members, tags))
        return handler.generate_schema(Annotated[Union[tagged], Discriminator(static_tag)])


class StaticUnion:
    def __class_getitem__(cls, members: Any) -> Any:
        return Annotated[members, _StaticTags()]


class HashableMap:
    def __class_getitem__(cls, params: tuple) -> Any:
        key, value = params
        return Annotated[dict[key, value], AfterValidator(HashableDict)]


def _dict_like(value: Any) -> Any:
    if value is None or isinstance(value, DictBase):
        return value
    if isinstance(value, Base):
        return DictBase(value.to_dict())
    if isinstance(value, Mapping):
        return DictBase(value)
    raise ValueError(f'Cannot convert {type(value).__name__} to DictBase')


DictLike = Annotated[DictBase, BeforeValidator(_dict_like)]


def _market_instance(value: Any) -> Any:
    if value is None or isinstance(value, Market):
        return value
    raise ValueError(f'Cannot decode a Market from {type(value).__name__}; construct one from gs_quant.markets')


AnyMarket = Annotated[
    Market, BeforeValidator(_market_instance), PlainSerializer(_dump_to_dict, when_used='unless-none')
]


def _has_codec(tp: Any) -> bool:
    return get_origin(tp) is Annotated or any(_has_codec(arg) for arg in get_args(tp))


def _codec_for(cls: type, name: str) -> dict:
    info = cls.__pydantic_fields__[name]
    if not (info.metadata or _has_codec(info.annotation)):
        return {}
    tp = Annotated[(info.annotation, *info.metadata)] if info.metadata else info.annotation
    # Optional lets the class's config apply even when the field type is itself a dataclass
    adapter = functools.cache(lambda: TypeAdapter(Optional[tp], config=cls.__pydantic_config__))
    return {
        'encoder': lambda value: (
            value if value is None else adapter().dump_python(value, by_alias=True, exclude_none=True)
        ),
        'decoder': lambda value: adapter().validate_python(value),
    }


def _dataclasses_json_exclude(cls: type, name: str) -> dict:
    if cls.__pydantic_fields__[name].exclude:
        return {'exclude': _exclude_always}
    if issubclass(cls, _KeepsNones) and cls._keeps_none(name):
        return {}
    return {'exclude': _exclude_none}


def _dataclasses_json_metadata(cls: type, name: str) -> dict:
    wire = cls._wire_names()[name]
    return {'letter_case': lambda _: wire, **_dataclasses_json_exclude(cls, name), **_codec_for(cls, name)}


class _LazyDcjMetadata(Mapping):
    # Computed on first read: resolving at decoration would build every referenced class during import
    def __init__(self, cls: type, name: str):
        self._cls, self._name, self._resolved = cls, name, None

    def _metadata(self) -> dict:
        if self._resolved is not None:
            return self._resolved
        metadata = _dataclasses_json_metadata(self._cls, self._name)
        if _ensure_built(self._cls):
            self._resolved = metadata
        return metadata

    def __getitem__(self, key):
        return self._metadata()[key]

    def __iter__(self):
        return iter(self._metadata())

    def __len__(self):
        return len(self._metadata())


def _copy_inherited_fields(cls: type) -> None:
    # The stdlib shares a parent's Field objects with its subclasses, and the metadata set below is per class
    inherited = {id(f) for base in cls.__mro__[1:] for f in getattr(base, '__dataclass_fields__', {}).values()}
    fields = cls.__dataclass_fields__
    for name, field_ in fields.items():
        if id(field_) in inherited:
            fields[name] = copy.copy(field_)


def _add_dataclasses_json_metadata(cls: type) -> None:
    for field_ in dataclasses.fields(cls):
        field_.metadata = MappingProxyType({**field_.metadata, 'dataclasses_json': _LazyDcjMetadata(cls, field_.name)})


_INSTRUMENT_TAGS = ('assetClass', 'asset_class', 'type', '$type', 'builder', 'defn')


def _decode_instrument_member(cls: type, value: Any) -> Any:
    if value is None or isinstance(value, cls) or not isinstance(value, Mapping):
        return value
    from gs_quant.common import AssetIdPriceable

    if (
        issubclass(AssetIdPriceable, cls)
        and ('assetId' in value or 'asset_id' in value)
        and not any(tag in value for tag in _INSTRUMENT_TAGS)
    ):
        return AssetIdPriceable.from_dict(value)
    from gs_quant.instrument import Instrument

    return Instrument.from_dict(value)


class Priceable(Base):
    @classmethod
    def _decode_member(cls, value):
        return _decode_instrument_member(cls, value)

    @classmethod
    def from_dict(cls, values: Mapping[str, Any], infer_missing: bool = False):
        if dataclasses.is_dataclass(cls):
            return super().from_dict(values)
        if not (values is None or isinstance(values, cls)):
            _expect_mapping(cls, values)
        return _decode_instrument_member(cls, values)

    def resolve(self, in_place: bool = True):
        """
        Resolve non-supplied properties of an instrument

        **Examples**

        >>> from gs_quant.instrument import IRSwap
        >>>
        >>> swap = IRSwap('Pay', '10y', 'USD')
        >>> rate = swap.fixedRate

        rate is None

        >>> swap.resolve()
        >>> rate = swap.fixedRate

        rates is now the solved fixed rate
        """
        raise NotImplementedError

    def dollar_price(self):
        """
        Present value in USD

        :return:  a float or a future, depending on whether the current PricingContext is async, or has been entered

        **Examples**

        >>> from gs_quant.instrument import IRCap
        >>>
        >>> cap = IRCap('1y', 'EUR')
        >>> price = cap.dollar_price()

        price is the present value in USD (a float)

        >>> cap_usd = IRCap('1y', 'USD')
        >>> cap_eur = IRCap('1y', 'EUR')
        >>>
        >>> from gs_quant.markets import PricingContext
        >>>
        >>> with PricingContext():
        >>>     price_usd_f = cap_usd.dollar_price()
        >>>     price_eur_f = cap_eur.dollar_price()
        >>>
        >>> price_usd = price_usd_f.result()
        >>> price_eur = price_eur_f.result()

        price_usd_f and price_eur_f are futures, price_usd and price_eur are floats
        """
        raise NotImplementedError

    def price(self):
        """
        Present value in local currency. Note that this is not yet supported on all instruments

        ***Examples**

        >>> from gs_quant.instrument import IRSwap
        >>>
        >>> swap = IRSwap('Pay', '10y', 'EUR')
        >>> price = swap.price()

        price is the present value in EUR (a float)
        """
        raise NotImplementedError

    def calc(self, risk_measure, fn=None):
        """
        Calculate the value of the risk_measure

        :param risk_measure: the risk measure to compute, e.g. IRDelta (from gs_quant.risk)
        :param fn: a function for post-processing results
        :return: a float or dataframe, depending on whether the value is scalar or structured, or a future thereof
        (depending on how PricingContext is being used)

        **Examples**

        >>> from gs_quant.instrument import IRCap
        >>> from gs_quant.risk import IRDelta
        >>>
        >>> cap = IRCap('1y', 'USD')
        >>> delta = cap.calc(IRDelta)

        delta is a dataframe

        >>> from gs_quant.instrument import EqOption
        >>> from gs_quant.risk import EqDelta
        >>>
        >>> option = EqOption('.SPX', '3m', 'ATMF', 'Call', 'European')
        >>> delta = option.calc(EqDelta)

        delta is a float

        >>> from gs_quant.markets import PricingContext
        >>>
        >>> cap_usd = IRCap('1y', 'USD')
        >>> cap_eur = IRCap('1y', 'EUR')

        >>> with PricingContext():
        >>>     usd_delta_f = cap_usd.calc(IRDelta)
        >>>     eur_delta_f = cap_eur.calc(IRDelta)
        >>>
        >>> usd_delta = usd_delta_f.result()
        >>> eur_delta = eur_delta_f.result()

        usd_delta_f and eur_delta_f are futures, usd_delta and eur_delta are dataframes
        """
        raise NotImplementedError


class _ScenarioMeta(_BaseMeta, ContextMeta):
    pass


class Scenario(Base, ContextBase, metaclass=_ScenarioMeta):
    _discriminator = {'scenario_type': 'scenarioType'}

    def __lt__(self, other):
        if self.__repr__ != other.__repr__:
            return self.name < other.name
        return False

    def __repr__(self):
        if self.name:
            return self.name
        else:
            params = self.as_dict()
            sorted_keys = sorted(params.keys(), key=lambda x: x.lower())
            params = ', '.join(
                [f'{k}:{params[k].__repr__ if isinstance(params[k], Base) else params[k]}' for k in sorted_keys]
            )
            return self.scenario_type + '(' + params + ')'


class RiskMeasureParameter(Base):
    _discriminator = {'parameter_type': 'parameterType'}

    def __repr__(self):
        params = self.as_dict()
        params.pop("parameter_type", None)
        sorted_keys = sorted(params.keys(), key=lambda x: x.lower())
        params = ", ".join(
            [f"{k}:{params[k].value if isinstance(params[k], EnumBase) else params[k]}" for k in sorted_keys]
        )
        return f"{self.parameter_type}({params})"


class InstrumentBase(Base):
    quantity_: ClassVar[float] = 1

    @classmethod
    def _decode_member(cls, value):
        return _decode_instrument_member(cls, value)

    @classmethod
    def from_dict(cls, values: Mapping[str, Any], infer_missing: bool = False):
        if dataclasses.is_dataclass(cls):
            return super().from_dict(values)
        if not (values is None or isinstance(values, cls)):
            _expect_mapping(cls, values)
        return _decode_instrument_member(cls, values)

    @property
    @abstractmethod
    def provider(self): ...

    @property
    def instrument_quantity(self) -> float:
        return self.quantity_

    @property
    def resolution_key(self) -> Optional[RiskKey]:
        try:
            return self.__resolution_key
        except AttributeError:
            return None

    @property
    def unresolved(self):
        try:
            return self.__unresolved
        except AttributeError:
            return None

    @property
    def metadata(self):
        try:
            return self.__metadata
        except AttributeError:
            return None

    @metadata.setter
    def metadata(self, value):
        self.__metadata = value

    def from_instance(self, instance):
        self.__resolution_key = None
        super().from_instance(instance)
        self.__unresolved = instance.__unresolved
        self.__resolution_key = instance.__resolution_key

    def resolved(self, values: dict, resolution_key: RiskKey):
        all_values = self.as_dict(True)
        all_values.update(values)
        new_instrument = self.from_dict(all_values)
        new_instrument.name = self.name
        new_instrument.__unresolved = copy.copy(self)
        new_instrument.__resolution_key = resolution_key
        return new_instrument

    def clone(self, **kwargs):
        new_instrument = super().clone(**kwargs)
        new_instrument.__unresolved = self.unresolved
        new_instrument.metadata = self.metadata
        new_instrument.__resolution_key = self.resolution_key
        return new_instrument


class Sentinel:
    def __init__(self, name: str):
        self.__name = name

    def __eq__(self, other):
        return self.__name == other.__name


class QuoteReport(Base):
    _discriminator = {'report_type': 'reportType'}


class CustomComments(Base):
    _discriminator = {'comment_type': 'commentType'}


def get_enum_value(enum_type: EnumMeta, value: Union[EnumBase, str]):
    if value in (None,):
        return None

    if isinstance(value, enum_type):
        return value

    try:
        enum_value = enum_type(value)
    except ValueError:
        _logger.warning('Setting value to {}, which is not a valid entry in {}'.format(value, enum_type))
        enum_value = value

    return enum_value


@gs_dataclass
class MarketDataScenario(Base):
    scenario: Polymorphic[Scenario] | None = None
    subtract_base: bool | None = False
    name: str | None = name_field()
