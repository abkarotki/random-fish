import datetime
from unittest import IsolatedAsyncioTestCase, skipUnless

from random_fish.datetime import RandomDateTime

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
