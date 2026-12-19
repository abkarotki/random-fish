from unittest import IsolatedAsyncioTestCase

from random_fish.iterators import RandomFishIterator
from random_fish.scalar import RandomInt
from random_fish.structural import RandomTuple


def build_fish() -> RandomFishIterator:
    return RandomFishIterator(
        item=RandomTuple(RandomInt(11, 20), RandomInt(21, 30)),
        len=RandomInt(5, 10),
    )


class RandomFishIteratorTestCase(IsolatedAsyncioTestCase):
    def test_iter_yields_items_a_random_number_of_times(self):
        fish = build_fish()

        counter = 0
        for i1, i2 in fish:
            counter += 1
            self.assertTrue(11 <= i1 <= 20)
            self.assertTrue(21 <= i2 <= 30)

        self.assertTrue(5 <= counter <= 10)

    async def test_aiter_yields_items_a_random_number_of_times(self):
        fish = build_fish()

        counter = 0
        async for i1, i2 in fish:
            counter += 1
            self.assertTrue(11 <= i1 <= 20)
            self.assertTrue(21 <= i2 <= 30)

        self.assertTrue(5 <= counter <= 10)
