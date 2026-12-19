"""Argument checks shared by the fishes; private, not exported."""

from random_fish.base import RandomFishInterface


def _got(value: object) -> str:
    if isinstance(value, type):
        return f"the class {value.__name__}"
    return type(value).__name__


def check_fish(name: str, value: object) -> None:
    if isinstance(value, type) or not isinstance(value, RandomFishInterface):
        raise TypeError(
            f"{name} must be a fish (an object with __next__ and __anext__), "
            f"got {_got(value)}"
        )


def check_len(len: object) -> None:
    if isinstance(len, int):
        if len < 0:
            raise ValueError(f"len must not be negative, got {len}")
    elif isinstance(len, type) or not isinstance(len, RandomFishInterface):
        raise TypeError(f"len must be an int or a fish of int, got {_got(len)}")
