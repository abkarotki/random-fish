from unittest import IsolatedAsyncioTestCase, TestCase

import random_fish
from random_fish.base import RandomFishInterface
from random_fish.collections import RandomList
from random_fish.contrib import people
from random_fish.contrib.people import (
    _FIRST_NAMES,
    _SURNAMES,
    RandomFirstName,
    RandomSurname,
)
from random_fish.strings import RandomTemplatedString
from random_fish.structural import RandomDict


class PeopleListsTestCase(TestCase):
    def test_each_list_has_100_distinct_single_capitalised_words(self):
        for name, names in (("first", _FIRST_NAMES), ("sur", _SURNAMES)):
            with self.subTest(list=name):
                self.assertEqual(len(names), 100)
                self.assertEqual(len(set(names)), 100)
                for word in names:
                    self.assertTrue(word.isascii() and word.isalpha(), word)
                    self.assertTrue(word[0].isupper(), word)
                    self.assertTrue(word[1:].islower() or len(word) == 1, word)

    def test_the_known_names_are_in_the_lists(self):
        self.assertIn("Paul", _FIRST_NAMES)
        self.assertIn("John", _FIRST_NAMES)
        self.assertIn("Smith", _SURNAMES)

    def test_each_list_is_sorted(self):
        self.assertEqual(list(_FIRST_NAMES), sorted(_FIRST_NAMES))
        self.assertEqual(list(_SURNAMES), sorted(_SURNAMES))

    def test_doe_is_not_one_of_the_surnames(self):
        self.assertNotIn("Doe", _SURNAMES)


class PeopleModuleTestCase(TestCase):
    def test_all_names_the_classes(self):
        self.assertEqual(
            sorted(people.__all__), ["RandomFirstName", "RandomSurname"]
        )

    def test_the_presets_are_not_in_the_root_package(self):
        for name in ("RandomFirstName", "RandomSurname"):
            with self.subTest(name=name):
                self.assertFalse(hasattr(random_fish, name))

    def test_the_classes_take_no_arguments(self):
        for cls in (RandomFirstName, RandomSurname):
            with self.subTest(cls=cls.__name__):
                with self.assertRaises(TypeError):
                    cls(1)  # type: ignore[call-arg]


class PeopleFishTestCase(IsolatedAsyncioTestCase):
    def test_the_classes_are_fish(self):
        for cls in (RandomFirstName, RandomSurname):
            with self.subTest(cls=cls.__name__):
                self.assertIsInstance(cls(), RandomFishInterface)

    def test_next_is_a_member_of_the_list(self):
        for cls, names in (
            (RandomFirstName, _FIRST_NAMES),
            (RandomSurname, _SURNAMES),
        ):
            with self.subTest(cls=cls.__name__):
                fish = cls()
                for _ in range(200):
                    value = next(fish)
                    self.assertIsInstance(value, str)
                    self.assertIn(value, names)

    async def test_anext_is_a_member_of_the_list(self):
        for cls, names in (
            (RandomFirstName, _FIRST_NAMES),
            (RandomSurname, _SURNAMES),
        ):
            with self.subTest(cls=cls.__name__):
                fish = cls()
                for _ in range(200):
                    value = await anext(fish)
                    self.assertIsInstance(value, str)
                    self.assertIn(value, names)

    def test_next_draws_the_whole_list(self):
        for cls, names in (
            (RandomFirstName, _FIRST_NAMES),
            (RandomSurname, _SURNAMES),
        ):
            with self.subTest(cls=cls.__name__):
                fish = cls()
                self.assertEqual({next(fish) for _ in range(3000)}, set(names))

    async def test_anext_draws_the_whole_list(self):
        for cls, names in (
            (RandomFirstName, _FIRST_NAMES),
            (RandomSurname, _SURNAMES),
        ):
            with self.subTest(cls=cls.__name__):
                fish = cls()
                values = {await anext(fish) for _ in range(3000)}
                self.assertEqual(values, set(names))


class PeopleCompositionTestCase(IsolatedAsyncioTestCase):
    def test_next_a_full_name_from_a_template(self):
        fish = RandomTemplatedString(
            "{} {}", RandomFirstName(), RandomSurname()
        )

        for _ in range(50):
            first, surname = next(fish).split(" ")
            self.assertIn(first, _FIRST_NAMES)
            self.assertIn(surname, _SURNAMES)

    async def test_anext_a_full_name_from_a_template(self):
        fish = RandomTemplatedString(
            "{} {}", RandomFirstName(), RandomSurname()
        )

        for _ in range(50):
            first, surname = (await anext(fish)).split(" ")
            self.assertIn(first, _FIRST_NAMES)
            self.assertIn(surname, _SURNAMES)

    def test_next_a_dict_of_names(self):
        fish = RandomDict(first=RandomFirstName(), last=RandomSurname())

        value = next(fish)

        self.assertEqual(set(value), {"first", "last"})
        self.assertIn(value["first"], _FIRST_NAMES)
        self.assertIn(value["last"], _SURNAMES)

    async def test_anext_a_list_of_names(self):
        fish = RandomList(RandomSurname(), 5)

        value = await anext(fish)

        self.assertEqual(len(value), 5)
        for surname in value:
            self.assertIn(surname, _SURNAMES)
