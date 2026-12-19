from unittest import IsolatedAsyncioTestCase

from random_fish.collections import RandomList, RandomMap, RandomSet
from random_fish.scalar import RandomInt
from tests.fishes import AsyncOnlyFish, SyncOnlyFish

LEN = 5
MIN = 1
MAX = 10


class RandomListTestCase(IsolatedAsyncioTestCase):
    def test_next_is_a_list_of_the_length(self):
        fish = RandomList(len=LEN, item=RandomInt(MIN, MAX))

        value = next(fish)

        self.assertEqual(len(value), LEN)
        for i in value:
            self.assertTrue(MIN <= i <= MAX)

    async def test_anext_is_a_list_of_the_length(self):
        fish = RandomList(len=LEN, item=RandomInt(MIN, MAX))

        value = await anext(fish)

        self.assertEqual(len(value), LEN)
        for i in value:
            self.assertTrue(MIN <= i <= MAX)

    def test_iter_yields_the_length_of_items(self):
        fish = RandomList(len=LEN, item=RandomInt(MIN, MAX))

        items = list(fish)

        self.assertEqual(len(items), LEN)
        for i in items:
            self.assertTrue(MIN <= i <= MAX)

    async def test_aiter_yields_the_length_of_items(self):
        fish = RandomList(len=LEN, item=RandomInt(MIN, MAX))

        items = [i async for i in fish]

        self.assertEqual(len(items), LEN)
        for i in items:
            self.assertTrue(MIN <= i <= MAX)


class RandomSetTestCase(IsolatedAsyncioTestCase):
    def test_next_is_a_set_of_at_most_the_length(self):
        fish = RandomSet(len=LEN, item=RandomInt(MIN, MAX))

        value = next(fish)

        self.assertLessEqual(len(value), LEN)
        for i in value:
            self.assertTrue(MIN <= i <= MAX)

    async def test_anext_is_a_set_of_at_most_the_length(self):
        fish = RandomSet(len=LEN, item=RandomInt(MIN, MAX))

        value = await anext(fish)

        self.assertLessEqual(len(value), LEN)
        for i in value:
            self.assertTrue(MIN <= i <= MAX)

    def test_iter_yields_at_most_the_length_of_items(self):
        fish = RandomSet(len=LEN, item=RandomInt(MIN, MAX))

        items = list(fish)

        self.assertLessEqual(len(items), LEN)
        for i in items:
            self.assertTrue(MIN <= i <= MAX)

    async def test_aiter_yields_at_most_the_length_of_items(self):
        fish = RandomSet(len=LEN, item=RandomInt(MIN, MAX))

        items = [i async for i in fish]

        self.assertLessEqual(len(items), LEN)
        for i in items:
            self.assertTrue(MIN <= i <= MAX)


class RandomMapTestCase(IsolatedAsyncioTestCase):
    def test_next_is_a_dict_of_at_most_the_length(self):
        fish = RandomMap(
            len=LEN, key=RandomInt(MIN, MAX), value=RandomInt(MIN, MAX)
        )

        value = next(fish)

        self.assertLessEqual(len(value), LEN)
        for k, v in value.items():
            self.assertTrue(MIN <= k <= MAX)
            self.assertTrue(MIN <= v <= MAX)

    async def test_anext_is_a_dict_of_at_most_the_length(self):
        fish = RandomMap(
            len=LEN, key=RandomInt(MIN, MAX), value=RandomInt(MIN, MAX)
        )

        value = await anext(fish)

        self.assertLessEqual(len(value), LEN)
        for k, v in value.items():
            self.assertTrue(MIN <= k <= MAX)
            self.assertTrue(MIN <= v <= MAX)

    def test_iter_yields_at_most_the_length_of_pairs(self):
        fish = RandomMap(
            len=LEN, key=RandomInt(MIN, MAX), value=RandomInt(MIN, MAX)
        )

        pairs = list(fish)

        self.assertLessEqual(len(pairs), LEN)
        for k, v in pairs:
            self.assertTrue(MIN <= k <= MAX)
            self.assertTrue(MIN <= v <= MAX)

    async def test_aiter_yields_at_most_the_length_of_pairs(self):
        fish = RandomMap(
            len=LEN, key=RandomInt(MIN, MAX), value=RandomInt(MIN, MAX)
        )

        pairs = [p async for p in fish]

        self.assertLessEqual(len(pairs), LEN)
        for k, v in pairs:
            self.assertTrue(MIN <= k <= MAX)
            self.assertTrue(MIN <= v <= MAX)


class NestedFishProtocolTestCase(IsolatedAsyncioTestCase):
    async def test_anext_of_a_map_reaches_key_and_value_by_anext(self):
        fish = RandomMap(
            len=1, key=AsyncOnlyFish("k"), value=AsyncOnlyFish("v")
        )

        self.assertEqual(await anext(fish), {"k": "v"})

    def test_next_of_a_map_reaches_key_and_value_by_next(self):
        fish = RandomMap(len=1, key=SyncOnlyFish("k"), value=SyncOnlyFish("v"))

        self.assertEqual(next(fish), {"k": "v"})

    async def test_aiter_of_a_map_reaches_key_and_value_by_anext(self):
        fish = RandomMap(
            len=2, key=AsyncOnlyFish("k"), value=AsyncOnlyFish("v")
        )

        self.assertEqual([i async for i in fish], [("k", "v"), ("k", "v")])

    async def test_anext_of_a_map_reaches_a_fish_len_by_anext(self):
        fish = RandomMap(
            len=AsyncOnlyFish(1),
            key=RandomInt(MIN, MAX),
            value=RandomInt(MIN, MAX),
        )

        self.assertEqual(len(await anext(fish)), 1)

    async def test_anext_of_a_list_reaches_a_fish_len_by_anext(self):
        fish = RandomList(len=AsyncOnlyFish(3), item=RandomInt(MIN, MAX))

        self.assertEqual(len(await anext(fish)), 3)

    async def test_aiter_of_a_list_reaches_a_fish_len_by_anext(self):
        fish = RandomList(len=AsyncOnlyFish(3), item=RandomInt(MIN, MAX))

        self.assertEqual(len([i async for i in fish]), 3)

    def test_next_of_a_list_reaches_a_fish_len_by_next(self):
        fish = RandomList(len=SyncOnlyFish(3), item=RandomInt(MIN, MAX))

        self.assertEqual(len(next(fish)), 3)

    async def test_anext_of_a_set_reaches_a_fish_len_by_anext(self):
        fish = RandomSet(len=AsyncOnlyFish(3), item=AsyncOnlyFish(7))

        self.assertEqual(await anext(fish), {7})

    async def test_aiter_of_a_set_reaches_a_fish_len_by_anext(self):
        fish = RandomSet(len=AsyncOnlyFish(3), item=AsyncOnlyFish(7))

        self.assertEqual([i async for i in fish], [7, 7, 7])
