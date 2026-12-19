import datetime
from unittest import IsolatedAsyncioTestCase

from random_fish.datetime import RandomDateTime

MIN = datetime.datetime(2023, 1, 1)
MAX = datetime.datetime(2023, 1, 10)


class RandomDateTimeTestCase(IsolatedAsyncioTestCase):
    def test_next_is_within_the_range(self):
        fish = RandomDateTime(MIN, MAX)

        for _ in range(50):
            self.assertLessEqual(MIN, next(fish))
            self.assertLessEqual(next(fish), MAX)

    async def test_anext_is_within_the_range(self):
        fish = RandomDateTime(MIN, MAX)

        for _ in range(50):
            value = await anext(fish)
            self.assertLessEqual(MIN, value)
            self.assertLessEqual(value, MAX)
