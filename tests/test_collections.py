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


class RandomListSetValidationTestCase(IsolatedAsyncioTestCase):
    def test_a_negative_len_is_a_value_error(self):
        for cls in (RandomList, RandomSet):
            with self.subTest(cls=cls):
                with self.assertRaisesRegex(ValueError, "len"):
                    cls(item=RandomInt(MIN, MAX), len=-1)

    def test_a_bad_len_type_is_a_type_error(self):
        for cls in (RandomList, RandomSet):
            for bad in (1.5, "3", None):
                with self.subTest(cls=cls, bad=bad):
                    with self.assertRaisesRegex(TypeError, "len"):
                        cls(item=RandomInt(MIN, MAX), len=bad)

    def test_an_item_that_is_not_a_fish_is_a_type_error(self):
        for cls in (RandomList, RandomSet):
            with self.subTest(cls=cls):
                with self.assertRaisesRegex(TypeError, "item"):
                    cls(item=5, len=LEN)

    def test_a_zero_len_and_a_fish_len_are_valid(self):
        for cls in (RandomList, RandomSet):
            with self.subTest(cls=cls):
                self.assertEqual(
                    len(next(cls(item=RandomInt(MIN, MAX), len=0))), 0
                )
                cls(item=RandomInt(MIN, MAX), len=RandomInt(1, 3))


class RandomListSetClassValidationTestCase(IsolatedAsyncioTestCase):
    def test_a_class_as_len_is_a_type_error_at_construction(self):
        for cls in (RandomList, RandomSet):
            with self.subTest(cls=cls):
                with self.assertRaisesRegex(
                    TypeError, "the class RandomInt"
                ) as ctx:
                    cls(item=RandomInt(MIN, MAX), len=RandomInt)
                self.assertNotIn("_ProtocolMeta", str(ctx.exception))

    def test_a_class_as_item_is_a_type_error_naming_the_class(self):
        for cls in (RandomList, RandomSet):
            with self.subTest(cls=cls):
                with self.assertRaisesRegex(
                    TypeError, "the class RandomInt"
                ) as ctx:
                    cls(item=RandomInt, len=LEN)
                self.assertNotIn("_ProtocolMeta", str(ctx.exception))


class RandomMapValidationTestCase(IsolatedAsyncioTestCase):
    def test_the_positional_order_is_key_value_len(self):
        fish = RandomMap(RandomInt(1, 1), RandomInt(2, 2), 3)

        self.assertEqual(next(fish), {1: 2})
        self.assertEqual(len(list(fish)), 3)

    def test_the_old_order_len_key_value_is_a_type_error(self):
        with self.assertRaisesRegex(TypeError, "key"):
            RandomMap(3, RandomInt(1, 1), RandomInt(2, 2))

    def test_a_class_as_len_is_a_type_error_at_construction(self):
        with self.assertRaisesRegex(TypeError, "the class RandomInt") as ctx:
            RandomMap(key=RandomInt(1, 5), value=RandomInt(1, 5), len=RandomInt)

        self.assertNotIn("_ProtocolMeta", str(ctx.exception))

    def test_a_class_as_key_is_a_type_error_naming_the_class(self):
        with self.assertRaisesRegex(TypeError, "the class RandomInt") as ctx:
            RandomMap(key=RandomInt, value=RandomInt(1, 5), len=LEN)

        self.assertNotIn("_ProtocolMeta", str(ctx.exception))

    def test_a_negative_len_is_a_value_error(self):
        with self.assertRaisesRegex(ValueError, "len"):
            RandomMap(len=-1, key=RandomInt(1, 5), value=RandomInt(1, 5))

    def test_a_bad_len_type_is_a_type_error(self):
        with self.assertRaisesRegex(TypeError, "len"):
            RandomMap(len="3", key=RandomInt(1, 5), value=RandomInt(1, 5))

    def test_a_key_that_is_not_a_fish_is_a_type_error(self):
        with self.assertRaisesRegex(TypeError, "key"):
            RandomMap(len=LEN, key=1, value=RandomInt(1, 5))

    def test_a_value_that_is_not_a_fish_is_a_type_error(self):
        with self.assertRaisesRegex(TypeError, "value"):
            RandomMap(len=LEN, key=RandomInt(1, 5), value="x")

    def test_a_zero_len_is_valid(self):
        fish = RandomMap(len=0, key=RandomInt(1, 5), value=RandomInt(1, 5))

        self.assertEqual(next(fish), {})
