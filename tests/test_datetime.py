import contextlib
import datetime
import inspect
import types
import typing as t
from unittest import IsolatedAsyncioTestCase, skipUnless
from unittest.mock import patch

import random_fish.datetime as rf_datetime
from random_fish.base import RandomFishInterface
from random_fish.datetime import RandomDateTime
from random_fish.structural import RandomDict

try:
    from zoneinfo import ZoneInfo

    NEW_YORK: datetime.tzinfo | None = ZoneInfo("America/New_York")
except Exception:  # no zoneinfo module or no zone database on the host
    NEW_YORK = None

needs_zone_database = skipUnless(
    NEW_YORK is not None, "the zone database (tzdata) is not available"
)


MIN = datetime.datetime(2023, 1, 1)
MAX = datetime.datetime(2023, 1, 10)

UTC = datetime.timezone.utc
PLUS_0530 = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
MINUS_0300 = datetime.timezone(datetime.timedelta(hours=-3))
ZONES = {"utc": UTC, "plus_0530": PLUS_0530}


def offset_seconds(value: datetime.datetime) -> int:
    offset = value.utcoffset()
    if offset is None:
        raise AssertionError("the value is naive")
    return int(offset.total_seconds())


class RandomDateTimeNaiveTestCase(IsolatedAsyncioTestCase):
    def test_next_of_a_naive_range_is_naive_and_within_the_range(self):
        fish = RandomDateTime(MIN, MAX)

        for _ in range(100):
            value = next(fish)
            self.assertIsInstance(value, datetime.datetime)
            self.assertIsNone(value.tzinfo)
            self.assertLessEqual(MIN, value)
            self.assertLessEqual(value, MAX)
            self.assertEqual(value.microsecond, 0)

    async def test_anext_of_a_naive_range_is_naive_and_within_the_range(self):
        fish = RandomDateTime(MIN, MAX)

        for _ in range(100):
            value = await anext(fish)
            self.assertIsInstance(value, datetime.datetime)
            self.assertIsNone(value.tzinfo)
            self.assertLessEqual(MIN, value)
            self.assertLessEqual(value, MAX)
            self.assertEqual(value.microsecond, 0)


class RandomDateTimeSameZoneTestCase(IsolatedAsyncioTestCase):
    def test_next_with_one_fixed_zone_on_both_bounds_has_that_offset(self):
        for name, zone in ZONES.items():
            with self.subTest(zone=name):
                low = MIN.replace(tzinfo=zone)
                high = MAX.replace(tzinfo=zone)
                fish = RandomDateTime(low, high)

                for _ in range(100):
                    value = next(fish)
                    self.assertEqual(value.utcoffset(), low.utcoffset())
                    self.assertLessEqual(low, value)
                    self.assertLessEqual(value, high)
                    self.assertEqual(value.microsecond, 0)

    async def test_anext_with_one_fixed_zone_on_both_bounds_has_that_offset(
        self,
    ):
        for name, zone in ZONES.items():
            with self.subTest(zone=name):
                low = MIN.replace(tzinfo=zone)
                high = MAX.replace(tzinfo=zone)
                fish = RandomDateTime(low, high)

                for _ in range(100):
                    value = await anext(fish)
                    self.assertEqual(value.utcoffset(), low.utcoffset())
                    self.assertLessEqual(low, value)
                    self.assertLessEqual(value, high)
                    self.assertEqual(value.microsecond, 0)


class RandomDateTimeOffsetRangeTestCase(IsolatedAsyncioTestCase):
    def test_next_with_different_offsets_draws_an_offset_between_them(self):
        pairs = {
            "plus_first": (PLUS_0530, MINUS_0300),
            "minus_first": (MINUS_0300, PLUS_0530),
        }
        for name, (zone_min, zone_max) in pairs.items():
            with self.subTest(order=name):
                low = datetime.datetime(2026, 1, 1, 0, 0, tzinfo=zone_min)
                high = datetime.datetime(2026, 1, 2, 0, 0, tzinfo=zone_max)
                lo, hi = -3 * 3600, 5 * 3600 + 30 * 60
                fish = RandomDateTime(low, high)

                values = [next(fish) for _ in range(300)]

                for value in values:
                    self.assertIsInstance(value.tzinfo, datetime.timezone)
                    self.assertTrue(lo <= offset_seconds(value) <= hi)
                    self.assertLessEqual(low, value)
                    self.assertLessEqual(value, high)
                offsets = {offset_seconds(value) for value in values}
                self.assertGreaterEqual(len(offsets), 2)

    async def test_anext_with_different_offsets_draws_an_offset_between_them(
        self,
    ):
        pairs = {
            "plus_first": (PLUS_0530, MINUS_0300),
            "minus_first": (MINUS_0300, PLUS_0530),
        }
        for name, (zone_min, zone_max) in pairs.items():
            with self.subTest(order=name):
                low = datetime.datetime(2026, 1, 1, 0, 0, tzinfo=zone_min)
                high = datetime.datetime(2026, 1, 2, 0, 0, tzinfo=zone_max)
                lo, hi = -3 * 3600, 5 * 3600 + 30 * 60
                fish = RandomDateTime(low, high)

                values = [await anext(fish) for _ in range(300)]

                for value in values:
                    self.assertIsInstance(value.tzinfo, datetime.timezone)
                    self.assertTrue(lo <= offset_seconds(value) <= hi)
                    self.assertLessEqual(low, value)
                    self.assertLessEqual(value, high)
                offsets = {offset_seconds(value) for value in values}
                self.assertGreaterEqual(len(offsets), 2)


@needs_zone_database
class RandomDateTimeNamedZoneTestCase(IsolatedAsyncioTestCase):
    def _cases(
        self,
    ) -> dict[str, tuple[datetime.datetime, datetime.datetime]]:
        return {
            "dst_end_to_utc": (
                datetime.datetime(2026, 11, 1, 0, 0, tzinfo=NEW_YORK),
                datetime.datetime(2026, 11, 1, 10, 0, tzinfo=UTC),
            ),
            "utc_to_dst_end": (
                datetime.datetime(2026, 11, 1, 0, 0, tzinfo=UTC),
                datetime.datetime(2026, 11, 1, 10, 0, tzinfo=NEW_YORK),
            ),
            "spring_forward": (
                datetime.datetime(2026, 3, 8, 0, 0, tzinfo=NEW_YORK),
                datetime.datetime(2026, 3, 8, 6, 0, tzinfo=NEW_YORK),
            ),
        }

    def test_next_with_named_zones_is_within_the_bounds_and_offsets(self):
        for name, (low, high) in self._cases().items():
            with self.subTest(case=name):
                offsets = [offset_seconds(low), offset_seconds(high)]
                fish = RandomDateTime(low, high)

                for _ in range(300):
                    value = next(fish)
                    self.assertLessEqual(low, value)
                    self.assertLessEqual(value, high)
                    self.assertTrue(
                        min(offsets) <= offset_seconds(value) <= max(offsets)
                    )

    async def test_anext_with_named_zones_is_within_the_bounds_and_offsets(
        self,
    ):
        for name, (low, high) in self._cases().items():
            with self.subTest(case=name):
                offsets = [offset_seconds(low), offset_seconds(high)]
                fish = RandomDateTime(low, high)

                for _ in range(300):
                    value = await anext(fish)
                    self.assertLessEqual(low, value)
                    self.assertLessEqual(value, high)
                    self.assertTrue(
                        min(offsets) <= offset_seconds(value) <= max(offsets)
                    )


class RandomDateTimeWholeSecondsTestCase(IsolatedAsyncioTestCase):
    def test_next_draws_only_whole_seconds_inside_microsecond_bounds(self):
        low = datetime.datetime(2026, 1, 1, 12, 0, 0, 900000)
        high = datetime.datetime(2026, 1, 1, 12, 0, 3, 100000)
        fish = RandomDateTime(low, high)

        seen = {next(fish) for _ in range(200)}

        self.assertEqual(
            seen,
            {datetime.datetime(2026, 1, 1, 12, 0, s) for s in (1, 2, 3)},
        )

    async def test_anext_draws_only_whole_seconds_inside_microsecond_bounds(
        self,
    ):
        low = datetime.datetime(2026, 1, 1, 12, 0, 0, 900000)
        high = datetime.datetime(2026, 1, 1, 12, 0, 3, 100000)
        fish = RandomDateTime(low, high)

        seen = {await anext(fish) for _ in range(200)}

        self.assertEqual(
            seen,
            {datetime.datetime(2026, 1, 1, 12, 0, s) for s in (1, 2, 3)},
        )

    def test_next_can_draw_both_whole_second_bounds(self):
        low = datetime.datetime(2026, 1, 1, 12, 0, 1)
        high = datetime.datetime(2026, 1, 1, 12, 0, 3)
        fish = RandomDateTime(low, high)

        seen = {next(fish) for _ in range(200)}

        self.assertEqual(
            seen,
            {datetime.datetime(2026, 1, 1, 12, 0, s) for s in (1, 2, 3)},
        )

    async def test_anext_can_draw_both_whole_second_bounds(self):
        low = datetime.datetime(2026, 1, 1, 12, 0, 1)
        high = datetime.datetime(2026, 1, 1, 12, 0, 3)
        fish = RandomDateTime(low, high)

        seen = {await anext(fish) for _ in range(200)}

        self.assertEqual(
            seen,
            {datetime.datetime(2026, 1, 1, 12, 0, s) for s in (1, 2, 3)},
        )


class RandomDateTimeEdgesTestCase(IsolatedAsyncioTestCase):
    def test_next_with_min_equal_to_max_gives_that_instant(self):
        cases = {"naive": None, **ZONES}
        for name, zone in cases.items():
            with self.subTest(zone=name):
                x = datetime.datetime(2026, 1, 1, 12, 0, 5, tzinfo=zone)
                fish = RandomDateTime(x, x)

                for _ in range(20):
                    self.assertEqual(next(fish), x)

    async def test_anext_with_min_equal_to_max_gives_that_instant(self):
        cases = {"naive": None, **ZONES}
        for name, zone in cases.items():
            with self.subTest(zone=name):
                x = datetime.datetime(2026, 1, 1, 12, 0, 5, tzinfo=zone)
                fish = RandomDateTime(x, x)

                for _ in range(20):
                    self.assertEqual(await anext(fish), x)

    def test_utc_bounds_give_utc_values(self):
        low = MIN.replace(tzinfo=UTC)
        high = MAX.replace(tzinfo=UTC)
        fish = RandomDateTime(low, high)

        for _ in range(20):
            self.assertEqual(next(fish).tzinfo, UTC)

    def test_an_aware_min_with_a_naive_max_raises_type_error(self):
        with self.assertRaisesRegex(TypeError, "both aware or both naive"):
            RandomDateTime(MIN.replace(tzinfo=UTC), MAX)

    def test_a_naive_min_with_an_aware_max_raises_type_error(self):
        with self.assertRaisesRegex(TypeError, "both aware or both naive"):
            RandomDateTime(MIN, MAX.replace(tzinfo=UTC))


class RandomDateTimeValidationTestCase(IsolatedAsyncioTestCase):
    def test_a_bound_that_is_not_a_datetime_is_a_type_error(self):
        for bad in (datetime.date(2023, 1, 1), "2023-01-01", 5, None):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(TypeError, "min"):
                    RandomDateTime(bad, MAX)  # type: ignore[arg-type]
                with self.assertRaisesRegex(TypeError, "max"):
                    RandomDateTime(MIN, bad)  # type: ignore[arg-type]

    def test_max_before_min_is_a_value_error(self):
        with self.assertRaisesRegex(ValueError, "before"):
            RandomDateTime(MAX, MIN)

    def test_no_whole_second_between_the_bounds_is_a_value_error(self):
        lo = datetime.datetime(2023, 1, 1, 12, 0, 0, 200_000)
        hi = datetime.datetime(2023, 1, 1, 12, 0, 0, 800_000)

        with self.assertRaisesRegex(ValueError, "second"):
            RandomDateTime(lo, hi)

    def test_min_equal_to_max_on_a_whole_second_is_valid(self):
        fish = RandomDateTime(MIN, MIN)

        self.assertEqual(next(fish), MIN)


# The builders of RandomDateTime relative to the clock. The exact sets need a
# pinned clock: pinned() replaces the module attribute `datetime` of
# random_fish.datetime (the stdlib module) by a copy whose datetime class has
# a now() that counts its calls. NOW has 0.5 s of microseconds, WHOLE none.

DRAWS = 500
NOW = datetime.datetime(2026, 12, 20, 10, 30, 15, 500000)
WHOLE = datetime.datetime(2026, 12, 20, 10, 30, 15)
SEC = datetime.timedelta(seconds=1)
DAY = datetime.timedelta(days=1)
HOUR = datetime.timedelta(hours=1)
ZERO = datetime.timedelta(0)


@contextlib.contextmanager
def pinned(
    value: datetime.datetime, step: datetime.timedelta = ZERO
) -> t.Iterator[list[datetime.datetime]]:
    """The clock of the builders returns `value`, plus `step` at each next
    read; yields the list of the values it returned."""
    reads: list[datetime.datetime] = []

    class Clock(datetime.datetime):
        @classmethod
        def now(cls, tz=None):
            reads.append(
                cls.combine(value.date(), value.time()) + step * len(reads)
            )
            return reads[-1]

    names = {k: v for k, v in vars(datetime).items() if k[:2] != "__"}
    names["datetime"] = Clock
    with patch.object(rf_datetime, "datetime", types.SimpleNamespace(**names)):
        yield reads


def at(*seconds: int, day: int = 20, hour: int = 10) -> set[datetime.datetime]:
    return {datetime.datetime(2026, 12, day, hour, 30, s) for s in seconds}


def draws(fish, count=DRAWS):
    return [next(fish) for _ in range(count)]


async def adraws(fish, count=DRAWS):
    return [await anext(fish) for _ in range(count)]


class RandomDateTimeBuildersTestCase(IsolatedAsyncioTestCase):
    # Exact sets. Clock 10:30:15.5: past(3 s) is [12.5, 15.499999] -> 13, 14,
    # 15; future(3 s) is [15.500001, 18.5] -> 16, 17, 18; between(2 s, 2 s)
    # is [13.5, 17.5] -> 14 to 17. Clock 10:30:15.0: past(3 s) is
    # [12, 14.999999] -> 12, 13, 14; future(3 s) is [15.000001, 18] -> 16..18.

    def test_next_past_gives_exactly_the_seconds_before_the_clock(self):
        with pinned(NOW):
            values = draws(RandomDateTime.past(3 * SEC))
        self.assertEqual(set(values), at(13, 14, 15))
        for v in values:
            self.assertLess(v, NOW)

    async def test_anext_past_gives_exactly_the_seconds_before_the_clock(self):
        with pinned(NOW):
            values = await adraws(RandomDateTime.past(3 * SEC))
        self.assertEqual(set(values), at(13, 14, 15))
        for v in values:
            self.assertLess(v, NOW)

    def test_next_future_gives_exactly_the_seconds_after_the_clock(self):
        with pinned(NOW):
            values = draws(RandomDateTime.future(3 * SEC))
        self.assertEqual(set(values), at(16, 17, 18))
        for v in values:
            self.assertGreater(v, NOW)

    async def test_anext_future_gives_exactly_the_seconds_after_the_clock(
        self,
    ):
        with pinned(NOW):
            values = await adraws(RandomDateTime.future(3 * SEC))
        self.assertEqual(set(values), at(16, 17, 18))
        for v in values:
            self.assertGreater(v, NOW)

    def test_next_past_and_future_with_a_whole_second_clock(self):
        with pinned(WHOLE):
            past = draws(RandomDateTime.past(3 * SEC))
            future = draws(RandomDateTime.future(3 * SEC))
        self.assertEqual(set(past), at(12, 13, 14))
        self.assertEqual(set(future), at(16, 17, 18))

    async def test_anext_past_and_future_with_a_whole_second_clock(self):
        with pinned(WHOLE):
            past = await adraws(RandomDateTime.past(3 * SEC))
            future = await adraws(RandomDateTime.future(3 * SEC))
        self.assertEqual(set(past), at(12, 13, 14))
        self.assertEqual(set(future), at(16, 17, 18))

    def test_next_a_span_of_one_second_is_valid_at_any_phase(self):
        for clock, past, future in ((NOW, 15, 16), (WHOLE, 14, 16)):
            with self.subTest(clock=clock), pinned(clock):
                p = draws(RandomDateTime.past(SEC))
                f = draws(RandomDateTime.future(SEC))
                self.assertEqual(set(p), at(past))
                self.assertEqual(set(f), at(future))

    async def test_anext_a_span_of_one_second_is_valid_at_any_phase(self):
        for clock, past, future in ((NOW, 15, 16), (WHOLE, 14, 16)):
            with self.subTest(clock=clock), pinned(clock):
                p = await adraws(RandomDateTime.past(SEC))
                f = await adraws(RandomDateTime.future(SEC))
                self.assertEqual(set(p), at(past))
                self.assertEqual(set(f), at(future))

    def test_next_between_gives_exactly_the_seconds_around_the_clock(self):
        with pinned(NOW):
            values = draws(RandomDateTime.between(2 * SEC, 2 * SEC))
        self.assertEqual(set(values), at(14, 15, 16, 17))

    async def test_anext_between_gives_exactly_the_seconds_around_the_clock(
        self,
    ):
        with pinned(NOW):
            values = await adraws(RandomDateTime.between(2 * SEC, 2 * SEC))
        self.assertEqual(set(values), at(14, 15, 16, 17))

    def test_next_the_values_are_naive_whole_seconds(self):
        with pinned(NOW):
            fishes = (
                RandomDateTime.past(3 * SEC),
                RandomDateTime.future(3 * SEC),
                RandomDateTime.between(2 * SEC, 2 * SEC),
            )
            for i, fish in enumerate(fishes):
                with self.subTest(builder=i):
                    for v in draws(fish):
                        self.assertEqual(v.microsecond, 0)
                        self.assertIsNone(v.tzinfo)

    async def test_anext_the_values_are_naive_whole_seconds(self):
        with pinned(NOW):
            fishes = (
                RandomDateTime.past(3 * SEC),
                RandomDateTime.future(3 * SEC),
                RandomDateTime.between(2 * SEC, 2 * SEC),
            )
            for i, fish in enumerate(fishes):
                with self.subTest(builder=i):
                    for v in await adraws(fish):
                        self.assertEqual(v.microsecond, 0)
                        self.assertIsNone(v.tzinfo)

    def test_next_past_of_thirty_days_stays_in_its_range(self):
        with pinned(NOW):
            values = draws(RandomDateTime.past(30 * DAY))
        for v in values:
            self.assertGreaterEqual(v, NOW - 30 * DAY)
            self.assertLess(v, NOW)

    async def test_anext_past_of_thirty_days_stays_in_its_range(self):
        with pinned(NOW):
            values = await adraws(RandomDateTime.past(30 * DAY))
        for v in values:
            self.assertGreaterEqual(v, NOW - 30 * DAY)
            self.assertLess(v, NOW)

    def test_next_future_of_a_week_stays_in_its_range(self):
        with pinned(NOW):
            values = draws(RandomDateTime.future(7 * DAY))
        for v in values:
            self.assertGreater(v, NOW)
            self.assertLessEqual(v, NOW + 7 * DAY)

    async def test_anext_future_of_a_week_stays_in_its_range(self):
        with pinned(NOW):
            values = await adraws(RandomDateTime.future(7 * DAY))
        for v in values:
            self.assertGreater(v, NOW)
            self.assertLessEqual(v, NOW + 7 * DAY)

    def test_next_an_asymmetric_between_stays_in_its_range(self):
        with pinned(NOW):
            values = draws(RandomDateTime.between(DAY, HOUR))
        for v in values:
            self.assertGreaterEqual(v, NOW - DAY)
            self.assertLessEqual(v, NOW + HOUR)

    async def test_anext_an_asymmetric_between_stays_in_its_range(self):
        with pinned(NOW):
            values = await adraws(RandomDateTime.between(DAY, HOUR))
        for v in values:
            self.assertGreaterEqual(v, NOW - DAY)
            self.assertLessEqual(v, NOW + HOUR)


class RandomDateTimeOffsetTestCase(IsolatedAsyncioTestCase):
    def test_next_a_negative_offset_moves_past_back(self):
        with pinned(NOW):
            values = draws(RandomDateTime.past(3 * SEC, offset=-HOUR))
        self.assertEqual(set(values), at(13, 14, 15, hour=9))

    async def test_anext_a_negative_offset_moves_past_back(self):
        with pinned(NOW):
            values = await adraws(RandomDateTime.past(3 * SEC, offset=-HOUR))
        self.assertEqual(set(values), at(13, 14, 15, hour=9))

    def test_next_a_positive_offset_moves_future_on(self):
        with pinned(NOW):
            values = draws(RandomDateTime.future(3 * SEC, offset=DAY))
        self.assertEqual(set(values), at(16, 17, 18, day=21))

    async def test_anext_a_positive_offset_moves_future_on(self):
        with pinned(NOW):
            values = await adraws(RandomDateTime.future(3 * SEC, offset=DAY))
        self.assertEqual(set(values), at(16, 17, 18, day=21))

    def test_next_past_is_before_the_shifted_base_for_a_positive_offset(self):
        with pinned(NOW):
            values = draws(RandomDateTime.past(3 * SEC, offset=DAY))
        self.assertEqual(set(values), at(13, 14, 15, day=21))

    async def test_anext_future_is_after_the_shifted_base_for_a_negative_one(
        self,
    ):
        with pinned(NOW):
            values = await adraws(RandomDateTime.future(3 * SEC, offset=-DAY))
        self.assertEqual(set(values), at(16, 17, 18, day=19))

    def test_next_a_zero_offset_equals_no_offset(self):
        for name in ("past", "future"):
            with self.subTest(builder=name), pinned(NOW):
                build = getattr(RandomDateTime, name)
                self.assertEqual(
                    set(draws(build(3 * SEC, offset=ZERO))),
                    set(draws(build(3 * SEC))),
                )

    async def test_anext_a_zero_offset_equals_no_offset(self):
        for name in ("past", "future"):
            with self.subTest(builder=name), pinned(NOW):
                build = getattr(RandomDateTime, name)
                self.assertEqual(
                    set(await adraws(build(3 * SEC, offset=ZERO))),
                    set(await adraws(build(3 * SEC))),
                )

    def test_an_offset_that_is_not_a_timedelta_is_a_type_error(self):
        for name in ("past", "future"):
            for bad in (5, 1.5, "1h", None):
                with self.subTest(builder=name, bad=bad):
                    build = getattr(RandomDateTime, name)
                    with self.assertRaises(TypeError) as caught:
                        build(HOUR, offset=bad)
                    self.assertIn("offset", str(caught.exception))
                    with self.assertRaises(TypeError) as caught:
                        build(HOUR, bad)
                    self.assertIn("offset", str(caught.exception))


class RandomDateTimeBuildersSignatureTestCase(IsolatedAsyncioTestCase):
    def test_past_takes_a_span_and_an_offset_and_no_now(self):
        parameters = inspect.signature(RandomDateTime.past).parameters
        self.assertEqual(list(parameters), ["span", "offset"])

    def test_future_takes_a_span_and_an_offset_and_no_now(self):
        parameters = inspect.signature(RandomDateTime.future).parameters
        self.assertEqual(list(parameters), ["span", "offset"])

    def test_between_takes_a_past_and_a_future_and_no_now(self):
        parameters = inspect.signature(RandomDateTime.between).parameters
        self.assertEqual(list(parameters), ["past", "future"])


class RandomDateTimeBuildersClockTestCase(IsolatedAsyncioTestCase):
    """The clock is read once, when the builder is called, never at a draw;
    each read is one day later than the one before."""

    BUILDS = (
        ("past", lambda: RandomDateTime.past(HOUR)),
        ("future", lambda: RandomDateTime.future(HOUR)),
        ("between", lambda: RandomDateTime.between(HOUR, HOUR)),
    )

    def test_next_the_clock_is_read_once_per_call_and_not_at_draws(self):
        for name, build in self.BUILDS:
            with self.subTest(builder=name), pinned(NOW, DAY) as reads:
                fish = build()
                self.assertEqual(len(reads), 1)
                values = draws(fish, 100)
                self.assertEqual(len(reads), 1)
                if name == "past":
                    for v in values:
                        self.assertLess(v, reads[0])

    async def test_anext_the_clock_is_read_once_per_call_and_not_at_draws(
        self,
    ):
        for name, build in self.BUILDS:
            with self.subTest(builder=name), pinned(NOW, DAY) as reads:
                fish = build()
                self.assertEqual(len(reads), 1)
                values = await adraws(fish, 100)
                self.assertEqual(len(reads), 1)
                if name == "past":
                    for v in values:
                        self.assertLess(v, reads[0])

    def test_each_builder_call_reads_the_clock_again(self):
        with pinned(NOW, DAY) as reads:
            RandomDateTime.past(HOUR)
            RandomDateTime.future(HOUR)
            RandomDateTime.between(HOUR, HOUR)
            self.assertEqual(len(reads), 3)


class RandomDateTimeBuildersRealClockTestCase(IsolatedAsyncioTestCase):
    def test_next_past_is_before_the_real_clock(self):
        fish = RandomDateTime.past(HOUR)
        for v in draws(fish, 100):
            self.assertLess(v, datetime.datetime.now())
            self.assertIsNone(v.tzinfo)

    async def test_anext_past_is_before_the_real_clock(self):
        fish = RandomDateTime.past(HOUR)
        for v in await adraws(fish, 100):
            self.assertLess(v, datetime.datetime.now())
            self.assertIsNone(v.tzinfo)

    def test_next_future_is_after_the_real_clock(self):
        before = datetime.datetime.now()
        fish = RandomDateTime.future(HOUR)
        for v in draws(fish, 100):
            self.assertGreater(v, before)

    async def test_anext_future_is_after_the_real_clock(self):
        before = datetime.datetime.now()
        fish = RandomDateTime.future(HOUR)
        for v in await adraws(fish, 100):
            self.assertGreater(v, before)

    def test_next_between_is_around_the_real_clock(self):
        before = datetime.datetime.now()
        values = draws(RandomDateTime.between(HOUR, HOUR))
        after = datetime.datetime.now()
        for v in values:
            self.assertGreaterEqual(v, before - HOUR)
            self.assertLessEqual(v, after + HOUR)

    async def test_anext_between_is_around_the_real_clock(self):
        before = datetime.datetime.now()
        values = await adraws(RandomDateTime.between(HOUR, HOUR))
        after = datetime.datetime.now()
        for v in values:
            self.assertGreaterEqual(v, before - HOUR)
            self.assertLessEqual(v, after + HOUR)


class RandomDateTimeBuildersTypeTestCase(IsolatedAsyncioTestCase):
    def test_the_builders_return_a_random_date_time_fish(self):
        for name, fish in (
            ("past", RandomDateTime.past(HOUR)),
            ("future", RandomDateTime.future(HOUR)),
            ("between", RandomDateTime.between(HOUR, HOUR)),
        ):
            with self.subTest(builder=name):
                self.assertIsInstance(fish, RandomDateTime)
                self.assertIsInstance(fish, RandomFishInterface)

    def test_a_subclass_gets_its_own_class_from_the_builders(self):
        class Sub(RandomDateTime):
            pass

        for name, fish in (
            ("past", Sub.past(HOUR)),
            ("future", Sub.future(HOUR)),
            ("between", Sub.between(HOUR, HOUR)),
        ):
            with self.subTest(builder=name):
                self.assertIs(type(fish), Sub)


class RandomDateTimeBuildersValidationTestCase(IsolatedAsyncioTestCase):
    # (the name of the argument, a call with that argument set to a value)
    CASES: list[tuple[str, t.Callable[[t.Any], object]]] = [
        ("span", lambda v: RandomDateTime.past(v)),
        ("span", lambda v: RandomDateTime.future(v)),
        ("past", lambda v: RandomDateTime.between(v, HOUR)),
        ("future", lambda v: RandomDateTime.between(HOUR, v)),
    ]

    def test_an_argument_that_is_not_a_timedelta_is_a_type_error(self):
        for arg, call in self.CASES:
            for bad in (5, 1.5, "1s", None):
                with self.subTest(arg=arg, bad=bad):
                    with self.assertRaises(TypeError) as caught:
                        call(bad)
                    self.assertIn(arg, str(caught.exception))

    def test_a_timedelta_below_one_second_is_a_value_error(self):
        for arg, call in self.CASES:
            for bad in (
                datetime.timedelta(0),
                datetime.timedelta(milliseconds=500),
                datetime.timedelta(seconds=-5),
            ):
                with self.subTest(arg=arg, bad=bad):
                    with self.assertRaises(ValueError) as caught:
                        call(bad)
                    self.assertIn(arg, str(caught.exception))

    def test_a_bad_span_is_reported_before_a_bad_offset(self):
        for build in (RandomDateTime.past, RandomDateTime.future):
            with self.subTest(builder=build.__name__):
                with self.assertRaises(TypeError) as caught:
                    build(5, offset=5)
                self.assertIn("span", str(caught.exception))

    def test_a_bad_past_is_reported_before_a_bad_future(self):
        with self.assertRaises(TypeError) as caught:
            RandomDateTime.between(5, "1s")
        self.assertIn("past", str(caught.exception))


class RandomDateTimeBuildersCompositionTestCase(IsolatedAsyncioTestCase):
    def build(self):
        return RandomDict(
            created=RandomDateTime.past(30 * DAY),
            due=RandomDateTime.future(7 * DAY),
        )

    def check(self, value, before, after):
        self.assertEqual(set(value), {"created", "due"})
        self.assertGreaterEqual(value["created"], before - 30 * DAY)
        self.assertLess(value["created"], after)
        self.assertGreater(value["due"], before)
        self.assertLessEqual(value["due"], after + 7 * DAY)

    def test_next_of_a_dict_of_relative_fishes(self):
        before = datetime.datetime.now()
        fish = self.build()
        values = draws(fish)
        after = datetime.datetime.now()
        for value in values:
            self.check(value, before, after)

    async def test_anext_of_a_dict_of_relative_fishes(self):
        before = datetime.datetime.now()
        fish = self.build()
        values = await adraws(fish)
        after = datetime.datetime.now()
        for value in values:
            self.check(value, before, after)
