from unittest import IsolatedAsyncioTestCase

from random_fish.iterators import RandomFishIterator
from random_fish.scalar import RandomInt
from random_fish.structural import RandomTuple
from tests.fishes import AsyncOnlyFish, SyncOnlyFish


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

    async def test_aiter_reaches_a_fish_len_by_anext(self):
        fish = RandomFishIterator(item=RandomInt(1, 5), len=AsyncOnlyFish(3))

        items = [i async for i in fish]

        self.assertEqual(len(items), 3)

    async def test_aiter_reaches_the_items_and_the_len_only_by_anext(self):
        fish = RandomFishIterator(item=AsyncOnlyFish("x"), len=AsyncOnlyFish(2))

        self.assertEqual([i async for i in fish], ["x", "x"])

    def test_iter_reaches_a_fish_len_by_next(self):
        fish = RandomFishIterator(item=SyncOnlyFish("x"), len=SyncOnlyFish(2))

        self.assertEqual(list(fish), ["x", "x"])
