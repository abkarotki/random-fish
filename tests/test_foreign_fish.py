"""A fish is structural: third-party generators work without inheriting."""

from dataclasses import dataclass
from unittest import IsolatedAsyncioTestCase

from random_fish.collections import RandomList, RandomMap, RandomSet
from random_fish.iterators import RandomFishIterator
from random_fish.strings import RandomTemplatedString, RandomText
from random_fish.structural import RandomDataclass, RandomDict, RandomTuple
from tests.fishes import AsyncHalfFish, ForeignFish, HalfFish


@dataclass
class Point:
    x: int
    y: int


def generator():
    yield 1


async def async_generator():
    yield 1


class ForeignFishAcceptedTestCase(IsolatedAsyncioTestCase):
    def test_next_through_a_list_of_foreign_fish(self):
        fish: RandomList[int] = RandomList(item=ForeignFish(7), len=3)

        self.assertEqual(next(fish), [7, 7, 7])

    async def test_anext_through_a_list_of_foreign_fish(self):
        fish: RandomList[int] = RandomList(item=ForeignFish(7), len=3)

        self.assertEqual(await anext(fish), [7, 7, 7])

    def test_next_through_a_foreign_fish_len(self):
        fish: RandomList[str] = RandomList(
            item=ForeignFish("a"), len=ForeignFish(4)
        )

        self.assertEqual(next(fish), ["a"] * 4)

    async def test_anext_through_a_foreign_fish_len(self):
        fish: RandomList[str] = RandomList(
            item=ForeignFish("a"), len=ForeignFish(4)
        )

        self.assertEqual(await anext(fish), ["a"] * 4)

    def test_next_through_a_tuple_and_a_dict_of_foreign_fish(self):
        self.assertEqual(
            next(RandomTuple(ForeignFish(1), ForeignFish(2))), (1, 2)
        )
        self.assertEqual(
            next(RandomDict(a=ForeignFish(1), b=ForeignFish(2))),
            {"a": 1, "b": 2},
        )

    async def test_anext_through_a_tuple_and_a_dict_of_foreign_fish(self):
        self.assertEqual(
            await anext(RandomTuple(ForeignFish(1), ForeignFish(2))), (1, 2)
        )
        self.assertEqual(
            await anext(RandomDict(a=ForeignFish(1), b=ForeignFish(2))),
            {"a": 1, "b": 2},
        )

    def test_every_consumer_accepts_a_foreign_fish(self):
        word = ForeignFish("w")
        builders = {
            "iterator": lambda: RandomFishIterator(word, ForeignFish(2)),
            "set": lambda: RandomSet(item=word, len=ForeignFish(2)),
            "map": lambda: RandomMap(
                len=ForeignFish(1), key=ForeignFish("k"), value=word
            ),
            "dataclass": lambda: RandomDataclass(
                Point, x=ForeignFish(1), y=ForeignFish(2)
            ),
            "templated": lambda: RandomTemplatedString(
                "{0}{n}", word, n=ForeignFish("z")
            ),
            "text": lambda: RandomText(ForeignFish(2), word),
        }
        for name, build in builders.items():
            with self.subTest(name=name):
                build()

    def test_values_come_out_of_the_other_consumers(self):
        self.assertEqual(
            next(RandomMap(len=1, key=ForeignFish("k"), value=ForeignFish(1))),
            {"k": 1},
        )
        self.assertEqual(
            next(RandomDataclass(Point, x=ForeignFish(1), y=ForeignFish(2))),
            Point(1, 2),
        )
        self.assertEqual(
            next(
                RandomTemplatedString(
                    "{0}{n}", ForeignFish("a"), n=ForeignFish("b")
                )
            ),
            "ab",
        )
        self.assertEqual(next(RandomText(2, ForeignFish("w"))), "w w")


class NotAFishTestCase(IsolatedAsyncioTestCase):
    def test_a_half_fish_is_a_type_error_naming_the_argument(self):
        for bad in (HalfFish(1), AsyncHalfFish(1)):
            with self.subTest(bad=type(bad).__name__):
                with self.assertRaisesRegex(TypeError, "item"):
                    RandomList(item=bad, len=2)
                with self.assertRaisesRegex(TypeError, "len"):
                    RandomList(item=ForeignFish(1), len=bad)
                with self.assertRaisesRegex(TypeError, "key"):
                    RandomMap(len=1, key=bad, value=ForeignFish(1))
                with self.assertRaisesRegex(TypeError, "age"):
                    RandomDict(age=bad)

    def test_a_generator_is_not_a_fish(self):
        for bad in (generator(), async_generator()):
            with self.subTest(bad=type(bad).__name__):
                with self.assertRaisesRegex(TypeError, "item"):
                    RandomFishIterator(item=bad, len=1)
                with self.assertRaisesRegex(TypeError, "len"):
                    RandomFishIterator(item=ForeignFish(1), len=bad)
