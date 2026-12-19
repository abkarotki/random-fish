from unittest import IsolatedAsyncioTestCase, TestCase

import random_fish
from random_fish.base import RandomFishInterface
from random_fish.contrib import colors
from random_fish.contrib.animals import _ANIMALS, RandomAnimal
from random_fish.contrib.colors import _COLORS, RandomColor
from random_fish.strings import RandomTemplatedString


class ColorsListTestCase(TestCase):
    def test_the_list_has_100_distinct_single_capitalised_words(self):
        self.assertEqual(len(_COLORS), 100)
        self.assertEqual(len(set(_COLORS)), 100)
        for word in _COLORS:
            self.assertTrue(word.isascii() and word.isalpha(), word)
            self.assertTrue(word[0].isupper(), word)
            self.assertTrue(word[1:].islower() or len(word) == 1, word)

    def test_the_list_is_sorted(self):
        self.assertEqual(list(_COLORS), sorted(_COLORS))

    def test_the_known_colors_are_in_the_list(self):
        self.assertIn("Crimson", _COLORS)
        self.assertIn("Teal", _COLORS)
        self.assertIn("Gold", _COLORS)


class ColorsModuleTestCase(TestCase):
    def test_all_names_the_class(self):
        self.assertEqual(list(colors.__all__), ["RandomColor"])

    def test_the_preset_is_not_in_the_root_package(self):
        self.assertFalse(hasattr(random_fish, "RandomColor"))

    def test_the_class_takes_no_arguments(self):
        with self.assertRaises(TypeError):
            RandomColor(1)  # type: ignore[call-arg]


class RandomColorTestCase(IsolatedAsyncioTestCase):
    def test_it_is_a_fish(self):
        self.assertIsInstance(RandomColor(), RandomFishInterface)

    def test_next_is_a_member_of_the_list(self):
        fish = RandomColor()

        for _ in range(200):
            value = next(fish)
            self.assertIsInstance(value, str)
            self.assertIn(value, _COLORS)

    async def test_anext_is_a_member_of_the_list(self):
        fish = RandomColor()

        for _ in range(200):
            value = await anext(fish)
            self.assertIsInstance(value, str)
            self.assertIn(value, _COLORS)

    def test_next_draws_the_whole_list(self):
        fish = RandomColor()

        self.assertEqual({next(fish) for _ in range(3000)}, set(_COLORS))

    async def test_anext_draws_the_whole_list(self):
        fish = RandomColor()

        values = {await anext(fish) for _ in range(3000)}

        self.assertEqual(values, set(_COLORS))


class ColorsCompositionTestCase(IsolatedAsyncioTestCase):
    def test_next_a_codename_from_a_template(self):
        fish = RandomTemplatedString("{} {}", RandomColor(), RandomAnimal())

        color, animal = next(fish).split(" ")

        self.assertIn(color, _COLORS)
        self.assertIn(animal, _ANIMALS)

    async def test_anext_a_codename_from_a_template(self):
        fish = RandomTemplatedString("{} {}", RandomColor(), RandomAnimal())

        color, animal = (await anext(fish)).split(" ")

        self.assertIn(color, _COLORS)
        self.assertIn(animal, _ANIMALS)
