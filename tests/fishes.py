"""Fishes that tell which protocol was used, shared by the tests."""

import typing as t

from random_fish.base import RandomFishInterface

ValueTypeVar = t.TypeVar("ValueTypeVar")


class AsyncOnlyFish(RandomFishInterface[ValueTypeVar]):
    """A constant fish that works only through ``anext()``."""

    def __init__(self, value: ValueTypeVar):
        self._value = value

    def __next__(self) -> ValueTypeVar:
        raise AssertionError("sync path used")

    async def __anext__(self) -> ValueTypeVar:
        return self._value


class SyncOnlyFish(RandomFishInterface[ValueTypeVar]):
    """A constant fish that works only through ``next()``."""

    def __init__(self, value: ValueTypeVar):
        self._value = value

    def __next__(self) -> ValueTypeVar:
        return self._value

    async def __anext__(self) -> ValueTypeVar:
        raise AssertionError("async path used")


class ForeignFish:
    """A constant fish of a third party: it does not inherit the interface."""

    def __init__(self, value):
        self._value = value

    def __next__(self):
        return self._value

    async def __anext__(self):
        return self._value


class HalfFish:
    """Only ``__next__``: not a fish."""

    def __init__(self, value):
        self._value = value

    def __next__(self):
        return self._value


class AsyncHalfFish:
    """Only ``__anext__``: not a fish."""

    def __init__(self, value):
        self._value = value

    async def __anext__(self):
        return self._value
