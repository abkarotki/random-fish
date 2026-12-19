from unittest import IsolatedAsyncioTestCase, TestCase

import random_fish
from random_fish.base import RandomFishInterface
from random_fish.collections import RandomList
from random_fish.contrib import animals
from random_fish.contrib.animals import _ANIMALS, RandomAnimal
from random_fish.contrib.people import _FIRST_NAMES, RandomFirstName
from random_fish.structural import RandomDict


class AnimalsListTestCase(TestCase):
    def test_the_list_has_100_distinct_single_capitalised_words(self):
        self.assertEqual(len(_ANIMALS), 100)
        self.assertEqual(len(set(_ANIMALS)), 100)
        for word in _ANIMALS:
            self.assertTrue(word.isascii() and word.isalpha(), word)
            self.assertTrue(word[0].isupper(), word)
            self.assertTrue(word[1:].islower() or len(word) == 1, word)

    def test_the_list_is_sorted(self):
        self.assertEqual(list(_ANIMALS), sorted(_ANIMALS))

    def test_the_known_animals_are_in_the_list(self):
        self.assertIn("Capybara", _ANIMALS)
        self.assertIn("Tapir", _ANIMALS)


class AnimalsModuleTestCase(TestCase):
    def test_all_names_the_class(self):
        self.assertEqual(list(animals.__all__), ["RandomAnimal"])

    def test_the_preset_is_not_in_the_root_package(self):
        self.assertFalse(hasattr(random_fish, "RandomAnimal"))

    def test_the_class_takes_no_arguments(self):
        with self.assertRaises(TypeError):
            RandomAnimal(1)  # type: ignore[call-arg]


class RandomAnimalTestCase(IsolatedAsyncioTestCase):
    def test_it_is_a_fish(self):
        self.assertIsInstance(RandomAnimal(), RandomFishInterface)

    def test_next_is_a_member_of_the_list(self):
        fish = RandomAnimal()

        for _ in range(200):
            value = next(fish)
            self.assertIsInstance(value, str)
            self.assertIn(value, _ANIMALS)

    async def test_anext_is_a_member_of_the_list(self):
        fish = RandomAnimal()

        for _ in range(200):
            value = await anext(fish)
            self.assertIsInstance(value, str)
            self.assertIn(value, _ANIMALS)

    def test_next_draws_the_whole_list(self):
        fish = RandomAnimal()

        self.assertEqual({next(fish) for _ in range(3000)}, set(_ANIMALS))

    async def test_anext_draws_the_whole_list(self):
        fish = RandomAnimal()

        values = {await anext(fish) for _ in range(3000)}

        self.assertEqual(values, set(_ANIMALS))


class AnimalsCompositionTestCase(IsolatedAsyncioTestCase):
    def test_next_a_list_of_animals(self):
        value = next(RandomList(RandomAnimal(), 5))

        self.assertEqual(len(value), 5)
        for animal in value:
            self.assertIn(animal, _ANIMALS)

    async def test_anext_a_list_of_animals(self):
        value = await anext(RandomList(RandomAnimal(), 5))

        self.assertEqual(len(value), 5)
        for animal in value:
            self.assertIn(animal, _ANIMALS)

    def test_next_a_dict_with_a_name_and_a_pet(self):
        value = next(RandomDict(name=RandomFirstName(), pet=RandomAnimal()))

        self.assertEqual(set(value), {"name", "pet"})
        self.assertIn(value["name"], _FIRST_NAMES)
        self.assertIn(value["pet"], _ANIMALS)

    async def test_anext_a_dict_with_a_name_and_a_pet(self):
        fish = RandomDict(name=RandomFirstName(), pet=RandomAnimal())

        value = await anext(fish)

        self.assertEqual(set(value), {"name", "pet"})
        self.assertIn(value["name"], _FIRST_NAMES)
        self.assertIn(value["pet"], _ANIMALS)
