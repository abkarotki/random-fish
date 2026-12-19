from unittest import IsolatedAsyncioTestCase, TestCase

import random_fish
from random_fish.base import RandomFishInterface
from random_fish.contrib import adjectives
from random_fish.contrib.adjectives import _ADJECTIVES, RandomAdjective
from random_fish.contrib.animals import _ANIMALS, RandomAnimal
from random_fish.strings import RandomTemplatedString


class AdjectivesListTestCase(TestCase):
    def test_the_list_has_100_distinct_single_capitalised_words(self):
        self.assertEqual(len(_ADJECTIVES), 100)
        self.assertEqual(len(set(_ADJECTIVES)), 100)
        for word in _ADJECTIVES:
            self.assertTrue(word.isascii() and word.isalpha(), word)
            self.assertTrue(word[0].isupper(), word)
            self.assertTrue(word[1:].islower() or len(word) == 1, word)

    def test_the_list_is_sorted(self):
        self.assertEqual(list(_ADJECTIVES), sorted(_ADJECTIVES))

    def test_the_known_adjectives_are_in_the_list(self):
        self.assertIn("Brave", _ADJECTIVES)
        self.assertIn("Bold", _ADJECTIVES)
        self.assertIn("Shy", _ADJECTIVES)


class AdjectivesModuleTestCase(TestCase):
    def test_all_names_the_class(self):
        self.assertEqual(list(adjectives.__all__), ["RandomAdjective"])

    def test_the_preset_is_not_in_the_root_package(self):
        self.assertFalse(hasattr(random_fish, "RandomAdjective"))

    def test_the_class_takes_no_arguments(self):
        with self.assertRaises(TypeError):
            RandomAdjective(1)  # type: ignore[call-arg]


class RandomAdjectiveTestCase(IsolatedAsyncioTestCase):
    def test_it_is_a_fish(self):
        self.assertIsInstance(RandomAdjective(), RandomFishInterface)

    def test_next_is_a_member_of_the_list(self):
        fish = RandomAdjective()

        for _ in range(200):
            value = next(fish)
            self.assertIsInstance(value, str)
            self.assertIn(value, _ADJECTIVES)

    async def test_anext_is_a_member_of_the_list(self):
        fish = RandomAdjective()

        for _ in range(200):
            value = await anext(fish)
            self.assertIsInstance(value, str)
            self.assertIn(value, _ADJECTIVES)

    def test_next_draws_the_whole_list(self):
        fish = RandomAdjective()

        self.assertEqual({next(fish) for _ in range(3000)}, set(_ADJECTIVES))

    async def test_anext_draws_the_whole_list(self):
        fish = RandomAdjective()

        values = {await anext(fish) for _ in range(3000)}

        self.assertEqual(values, set(_ADJECTIVES))


class AdjectivesCompositionTestCase(IsolatedAsyncioTestCase):
    def test_next_a_codename_from_a_template(self):
        fish = RandomTemplatedString("{} {}", RandomAdjective(), RandomAnimal())

        adjective, animal = next(fish).split(" ")

        self.assertIn(adjective, _ADJECTIVES)
        self.assertIn(animal, _ANIMALS)

    async def test_anext_a_codename_from_a_template(self):
        fish = RandomTemplatedString("{} {}", RandomAdjective(), RandomAnimal())

        adjective, animal = (await anext(fish)).split(" ")

        self.assertIn(adjective, _ADJECTIVES)
        self.assertIn(animal, _ANIMALS)
