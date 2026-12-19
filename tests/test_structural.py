from dataclasses import dataclass
from unittest import IsolatedAsyncioTestCase

from random_fish.choice import RandomChoice
from random_fish.scalar import RandomFloat, RandomInt
from random_fish.structural import RandomDataclass, RandomDict, RandomTuple

NAMES = ("adam", "bob", "charlie")


@dataclass
class TstDataclass:
    name: str
    age: int


class RandomTupleTestCase(IsolatedAsyncioTestCase):
    def test_next_is_a_tuple_of_the_items(self):
        fish: RandomTuple[tuple[int, float]] = RandomTuple(
            RandomInt(1, 10), RandomFloat(0.0, 1.0)
        )

        for _ in range(50):
            value = next(fish)
            self.assertEqual(len(value), 2)
            self.assertTrue(1 <= value[0] <= 10)
            self.assertTrue(0.0 <= value[1] <= 1.0)

    async def test_anext_is_a_tuple_of_the_items(self):
        fish: RandomTuple[tuple[int, float]] = RandomTuple(
            RandomInt(1, 10), RandomFloat(0.0, 1.0)
        )

        for _ in range(50):
            value = await anext(fish)
            self.assertEqual(len(value), 2)
            self.assertTrue(1 <= value[0] <= 10)
            self.assertTrue(0.0 <= value[1] <= 1.0)


class RandomDataclassTestCase(IsolatedAsyncioTestCase):
    def test_next_is_an_instance_with_the_fields(self):
        fish: RandomDataclass[TstDataclass] = RandomDataclass(
            TstDataclass,
            name=RandomChoice(*NAMES),
            age=RandomInt(18, 99),
        )

        for _ in range(50):
            value = next(fish)
            self.assertIsInstance(value, TstDataclass)
            self.assertIn(value.name, NAMES)
            self.assertTrue(18 <= value.age <= 99)

    async def test_anext_is_an_instance_with_the_fields(self):
        fish: RandomDataclass[TstDataclass] = RandomDataclass(
            TstDataclass,
            name=RandomChoice(*NAMES),
            age=RandomInt(18, 99),
        )

        for _ in range(50):
            value = await anext(fish)
            self.assertIsInstance(value, TstDataclass)
            self.assertIn(value.name, NAMES)
            self.assertTrue(18 <= value.age <= 99)


class RandomDictTestCase(IsolatedAsyncioTestCase):
    def test_next_is_a_dict_with_the_keys(self):
        fish = RandomDict(name=RandomChoice(*NAMES), age=RandomInt(18, 99))

        for _ in range(50):
            value = next(fish)
            self.assertEqual(set(value), {"name", "age"})
            self.assertIn(value["name"], NAMES)
            self.assertTrue(18 <= value["age"] <= 99)

    async def test_anext_is_a_dict_with_the_keys(self):
        fish = RandomDict(name=RandomChoice(*NAMES), age=RandomInt(18, 99))

        for _ in range(50):
            value = await anext(fish)
            self.assertEqual(set(value), {"name", "age"})
            self.assertIn(value["name"], NAMES)
            self.assertTrue(18 <= value["age"] <= 99)
