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


def _check_span(name: str, value: object) -> None:
    if not isinstance(value, datetime.timedelta):
        raise TypeError(
            f"{name} must be a timedelta, got {type(value).__name__}"
        )
    if value < datetime.timedelta(seconds=1):
        raise ValueError(f"{name} must be at least one second, got {value}")


def _check_offset(offset: object) -> None:
    if not isinstance(offset, datetime.timedelta):
        raise TypeError(
            f"offset must be a timedelta, got {type(offset).__name__}"
        )


class RandomDateTime(RandomFishInterface["datetime.datetime"]):
    """A random whole second in ``[min, max]``, with a random UTC offset
    between the offsets of the bounds (naive bounds give naive values)."""

    @classmethod
    def past(
        cls,
        span: "datetime.timedelta",
        offset: "datetime.timedelta" = datetime.timedelta(0),
    ) -> t.Self:
        """The last ``span`` before now plus ``offset``, that moment excluded.

        The clock is read at this call, so the range is formed at the
        creation of the fish: as the process lives on, the range stays where
        it was formed and slides away from the present. The values are naive
        (local time) and the arithmetic is on wall-clock time, so a
        daylight-saving change may shift the range. Dates near the year 1
        or 9999 and a huge span or offset raise the OverflowError of
        datetime. The margin of one microsecond goes through float
        timestamps: far from 1970 (before about 1700 or after about 2250)
        it can round away and now itself can be drawn. For aware values
        build the class with aware bounds.
        """
        _check_span("span", span)
        _check_offset(offset)
        base = datetime.datetime.now() + offset
        return cls(base - span, base - datetime.timedelta(microseconds=1))

    @classmethod
    def future(
        cls,
        span: "datetime.timedelta",
        offset: "datetime.timedelta" = datetime.timedelta(0),
    ) -> t.Self:
        """The next ``span`` after now plus ``offset``, that moment excluded.

        The clock is read at this call and the values are naive, as for
        ``past``.
        """
        _check_span("span", span)
        _check_offset(offset)
        base = datetime.datetime.now() + offset
        return cls(base + datetime.timedelta(microseconds=1), base + span)

    @classmethod
    def between(
        cls, past: "datetime.timedelta", future: "datetime.timedelta"
    ) -> t.Self:
        """From ``past`` before now to ``future`` after it, ends included.

        The clock is read at this call and the values are naive, as for
        ``past``.
        """
        _check_span("past", past)
        _check_span("future", future)
        base = datetime.datetime.now()
        return cls(base - past, base + future)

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
