__all__ = ("RandomDateTime",)

import datetime
import logging
import math
import typing as t

from random_fish.base import RandomFishInterface
from random_fish.scalar import RandomInt

if t.TYPE_CHECKING:
    ...


logger = logging.getLogger(__name__)


def _offset(dt: "datetime.datetime") -> int | None:
    delta = dt.utcoffset()
    return None if delta is None else int(delta.total_seconds())


def _zone(seconds: int) -> "datetime.timezone":
    return datetime.timezone(datetime.timedelta(seconds=seconds))


class RandomDateTime(RandomFishInterface["datetime.datetime"]):
    """A random whole second in ``[min, max]``, with a random UTC offset
    between the offsets of the bounds (naive bounds give naive values)."""

    def __init__(self, min: "datetime.datetime", max: "datetime.datetime"):
        for name, bound in (("min", min), ("max", max)):
            if not isinstance(bound, datetime.datetime):
                raise TypeError(
                    f"{name} must be a datetime, got {type(bound).__name__}"
                )
        lo = math.ceil(min.timestamp())
        hi = math.floor(max.timestamp())
        a, b = _offset(min), _offset(max)
        if (a is None) != (b is None):
            raise TypeError(
                "min and max must be both aware or both naive datetimes"
            )
        if max < min:
            raise ValueError(f"max must not be before min, got {max} < {min}")
        if lo > hi:
            raise ValueError(
                "min and max must have a whole second between them"
            )
        self._fish = RandomInt(lo, hi)
        self._zone = (
            None if a is None or b is None else RandomInt(*sorted((a, b)))
        )

    def __next__(self) -> "datetime.datetime":
        ts = next(self._fish)
        tz = None if self._zone is None else _zone(next(self._zone))
        val = datetime.datetime.fromtimestamp(ts, tz)
        if __debug__:
            logger.debug("instance: %r. value: %r.", self, val)
        return val

    async def __anext__(self) -> "datetime.datetime":
        ts = await anext(self._fish)
        tz = None if self._zone is None else _zone(await anext(self._zone))
        val = datetime.datetime.fromtimestamp(ts, tz)
        if __debug__:
            logger.debug("instance: %r. value: %r.", self, val)
        return val
