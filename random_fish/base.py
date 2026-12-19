__all__ = (
    "RandomFishInterface",
    "RandomSchoolOfFishInterface",
)

import typing as t

if t.TYPE_CHECKING:
    ...


_ValueCoTypeVar = t.TypeVar("_ValueCoTypeVar", covariant=True)


@t.runtime_checkable
class RandomFishInterface(t.Protocol[_ValueCoTypeVar]):
    """Anything with ``__next__`` and ``__anext__`` is a fish.

    A fish is an instance: a class is not one, give an instance.
    """

    def __next__(self) -> _ValueCoTypeVar:
        cls = self.__class__  # a real statement: the method is not abstract
        raise NotImplementedError(f"{cls}.__next__")

    async def __anext__(self) -> _ValueCoTypeVar:
        cls = self.__class__  # a real statement: the method is not abstract
        raise NotImplementedError(f"{cls}.__anext__")


ItemTypeVar = t.TypeVar("ItemTypeVar")


class RandomSchoolOfFishInterface(t.Generic[ItemTypeVar]):
    def __iter__(self) -> t.Iterator[ItemTypeVar]:
        raise NotImplementedError(f"{self.__class__}.__iter__")

    def __aiter__(self) -> t.AsyncIterator[ItemTypeVar]:
        raise NotImplementedError(f"{self.__class__}.__aiter__")
