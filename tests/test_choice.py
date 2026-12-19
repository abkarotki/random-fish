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


class RandomChoiceValidationTestCase(IsolatedAsyncioTestCase):
    def test_no_choices_is_a_value_error(self):
        with self.assertRaisesRegex(ValueError, "choices"):
            RandomChoice()

    def test_one_choice_is_valid(self):
        fish = RandomChoice("a")

        self.assertEqual(next(fish), "a")


class RandomEnumChoiceValidationTestCase(IsolatedAsyncioTestCase):
    def test_a_non_enum_is_a_type_error(self):
        class Plain:
            pass

        for bad in (Plain, TstEnum.A, [1, 2], None, "A"):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(TypeError, "enum"):
                    RandomEnumChoice(bad)  # type: ignore[type-var]

    def test_an_enum_without_members_is_a_value_error(self):
        class Empty(Enum):
            pass

        with self.assertRaisesRegex(ValueError, "enum"):
            RandomEnumChoice(Empty)
