from unittest import IsolatedAsyncioTestCase

from random_fish.choice import RandomChoice
from random_fish.strings import (
    RandomString,
    RandomTemplatedString,
    RandomText,
    RandomWord,
)

TEMPLATE = "{0}@mail.com"
NAMES = ("adam", "bob", "charlie")
ALL_TEMPLATES = [TEMPLATE.format(name) for name in NAMES]


class RandomStringTestCase(IsolatedAsyncioTestCase):
    def test_next_has_the_length_and_the_chars(self):
        fish = RandomString(len=5, chars="abcde")

        for _ in range(50):
            value = next(fish)
            self.assertEqual(len(value), 5)
            self.assertTrue(set(value) <= set("abcde"))

    async def test_anext_has_the_length_and_the_chars(self):
        fish = RandomString(len=5, chars="abcde")

        for _ in range(50):
            value = await anext(fish)
            self.assertEqual(len(value), 5)
            self.assertTrue(set(value) <= set("abcde"))


class RandomWordTestCase(IsolatedAsyncioTestCase):
    def test_next_has_the_length(self):
        fish = RandomWord(len=5)

        for _ in range(50):
            self.assertEqual(len(next(fish)), 5)

    async def test_anext_has_the_length(self):
        fish = RandomWord(len=5)

        for _ in range(50):
            self.assertEqual(len(await anext(fish)), 5)


class RandomTemplatedStringTestCase(IsolatedAsyncioTestCase):
    def test_next_is_the_template_filled_in(self):
        fish = RandomTemplatedString(TEMPLATE, RandomChoice(*NAMES))

        for _ in range(50):
            self.assertIn(next(fish), ALL_TEMPLATES)

    async def test_anext_is_the_template_filled_in(self):
        fish = RandomTemplatedString(TEMPLATE, RandomChoice(*NAMES))

        for _ in range(50):
            self.assertIn(await anext(fish), ALL_TEMPLATES)


class RandomTextTestCase(IsolatedAsyncioTestCase):
    def test_next_has_the_words_of_the_length(self):
        fish = RandomText(len=4, word=RandomWord(len=5))

        for _ in range(50):
            words = next(fish).split()
            self.assertEqual(len(words), 4)
            for word in words:
                self.assertEqual(len(word), 5)

    async def test_anext_has_the_words_of_the_length(self):
        fish = RandomText(len=4, word=RandomWord(len=5))

        for _ in range(50):
            words = (await anext(fish)).split()
            self.assertEqual(len(words), 4)
            for word in words:
                self.assertEqual(len(word), 5)
