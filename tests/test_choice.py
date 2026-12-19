from enum import Enum
from unittest import IsolatedAsyncioTestCase

from random_fish.choice import RandomChoice, RandomEnumChoice


class TstEnum(Enum):
    A = 1
    B = 2
    C = 3


class RandomChoiceTestCase(IsolatedAsyncioTestCase):
    def test_next_is_one_of_the_options(self):
        fish = RandomChoice(1, 2, 3)

        for _ in range(50):
            self.assertIn(next(fish), (1, 2, 3))

    async def test_anext_is_one_of_the_options(self):
        fish = RandomChoice(1, 2, 3)

        for _ in range(50):
            self.assertIn(await anext(fish), (1, 2, 3))


class RandomEnumChoiceTestCase(IsolatedAsyncioTestCase):
    def test_next_is_a_member_of_the_enum(self):
        fish = RandomEnumChoice(TstEnum)

        for _ in range(50):
            self.assertIn(next(fish), TstEnum)

    async def test_anext_is_a_member_of_the_enum(self):
        fish = RandomEnumChoice(TstEnum)

        for _ in range(50):
            self.assertIn(await anext(fish), TstEnum)
