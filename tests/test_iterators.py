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


class RandomFishIteratorValidationTestCase(IsolatedAsyncioTestCase):
    def test_a_negative_len_is_a_value_error(self):
        with self.assertRaisesRegex(ValueError, "len"):
            RandomFishIterator(item=RandomInt(1, 2), len=-1)

    def test_a_len_that_is_neither_int_nor_fish_is_a_type_error(self):
        for bad in (1.5, "3", None, [3]):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(TypeError, "len"):
                    RandomFishIterator(
                        item=RandomInt(1, 2), len=bad  # type: ignore[arg-type]
                    )

    def test_a_zero_len_is_valid(self):
        fish = RandomFishIterator(item=RandomInt(1, 2), len=0)

        self.assertEqual(list(fish), [])

    def test_a_fish_len_is_valid(self):
        fish = RandomFishIterator(item=RandomInt(1, 2), len=RandomInt(2, 3))

        self.assertIn(len(list(fish)), (2, 3))

    def test_a_fish_len_is_not_checked_at_construction(self):
        RandomFishIterator(item=RandomInt(1, 2), len=RandomInt(-5, -1))

    def test_an_item_that_is_not_a_fish_is_a_type_error(self):
        for bad in (1, "a", None, RandomInt):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(TypeError, "item"):
                    RandomFishIterator(item=bad, len=2)  # type: ignore[arg-type]

    def test_a_class_as_len_is_a_type_error_at_construction(self):
        with self.assertRaisesRegex(TypeError, "the class RandomInt") as ctx:
            RandomFishIterator(
                item=RandomInt(1, 2),
                len=RandomInt,  # type: ignore[arg-type]
            )

        self.assertNotIn("_ProtocolMeta", str(ctx.exception))

    def test_a_class_as_item_is_named_by_itself(self):
        with self.assertRaisesRegex(TypeError, "the class RandomInt") as ctx:
            RandomFishIterator(item=RandomInt, len=2)  # type: ignore[arg-type]

        self.assertNotIn("_ProtocolMeta", str(ctx.exception))
