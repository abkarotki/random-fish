from unittest import IsolatedAsyncioTestCase

from random_fish.choice import RandomChoice
from random_fish.strings import (
    RandomString,
    RandomTemplatedString,
    RandomText,
    RandomWord,
)
from tests.fishes import AsyncOnlyFish, SyncOnlyFish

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


class NestedFishProtocolTestCase(IsolatedAsyncioTestCase):
    async def test_anext_of_a_string_reaches_a_fish_len_by_anext(self):
        fish = RandomString(len=AsyncOnlyFish(4), chars="abc")

        self.assertEqual(len(await anext(fish)), 4)

    def test_next_of_a_string_reaches_a_fish_len_by_next(self):
        fish = RandomString(len=SyncOnlyFish(4), chars="abc")

        self.assertEqual(len(next(fish)), 4)

    async def test_anext_of_a_word_reaches_a_fish_len_by_anext(self):
        fish = RandomWord(len=AsyncOnlyFish(4))

        self.assertEqual(len(await anext(fish)), 4)

    async def test_anext_of_a_text_reaches_a_fish_len_by_anext(self):
        fish = RandomText(len=AsyncOnlyFish(3), word=AsyncOnlyFish("ab"))

        self.assertEqual(await anext(fish), "ab ab ab")

    def test_next_of_a_text_reaches_a_fish_len_by_next(self):
        fish = RandomText(len=SyncOnlyFish(3), word=SyncOnlyFish("ab"))

        self.assertEqual(next(fish), "ab ab ab")

    async def test_anext_of_a_template_reaches_the_placeholders_by_anext(self):
        fish = RandomTemplatedString(
            "{0}-{name}", AsyncOnlyFish("a"), name=AsyncOnlyFish("b")
        )

        self.assertEqual(await anext(fish), "a-b")

    def test_next_of_a_template_reaches_the_placeholders_by_next(self):
        fish = RandomTemplatedString(
            "{0}-{name}", SyncOnlyFish("a"), name=SyncOnlyFish("b")
        )

        self.assertEqual(next(fish), "a-b")


class RandomStringValidationTestCase(IsolatedAsyncioTestCase):
    def test_a_negative_len_is_a_value_error(self):
        with self.assertRaisesRegex(ValueError, "len"):
            RandomString(-1, "abc")

    def test_a_bad_len_type_is_a_type_error(self):
        for bad in (1.5, "3", None):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(TypeError, "len"):
                    RandomString(bad, "abc")  # type: ignore[arg-type]

    def test_chars_that_is_not_a_str_is_a_type_error(self):
        for bad in (["a", "b"], None, 5):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(TypeError, "chars"):
                    RandomString(3, bad)  # type: ignore[arg-type]

    def test_empty_chars_is_a_value_error(self):
        with self.assertRaisesRegex(ValueError, "chars"):
            RandomString(3, "")

    def test_a_zero_len_and_a_fish_len_are_valid(self):
        self.assertEqual(next(RandomString(0, "abc")), "")
        RandomString(RandomChoice(1, 2), "abc")


class RandomWordValidationTestCase(IsolatedAsyncioTestCase):
    def test_a_negative_len_is_a_value_error(self):
        with self.assertRaisesRegex(ValueError, "len"):
            RandomWord(-1)

    def test_a_bad_len_type_is_a_type_error(self):
        with self.assertRaisesRegex(TypeError, "len"):
            RandomWord("3")  # type: ignore[arg-type]

    def test_a_zero_len_is_valid(self):
        self.assertEqual(next(RandomWord(0)), "")


class RandomTemplatedStringValidationTestCase(IsolatedAsyncioTestCase):
    def test_a_template_that_is_not_a_str_is_a_type_error(self):
        for bad in (5, None, b"{0}"):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(TypeError, "template"):
                    RandomTemplatedString(
                        bad, RandomChoice("a")  # type: ignore[arg-type]
                    )

    def test_a_positional_argument_that_is_not_a_fish_is_a_type_error(self):
        with self.assertRaises(TypeError):
            RandomTemplatedString(
                "{0}{1}", RandomChoice("a"), "b"  # type: ignore[arg-type]
            )

    def test_a_named_argument_that_is_not_a_fish_is_a_type_error(self):
        with self.assertRaisesRegex(TypeError, "name"):
            RandomTemplatedString("{name}", name="bob")  # type: ignore[arg-type]


class RandomTextValidationTestCase(IsolatedAsyncioTestCase):
    def test_a_negative_len_is_a_value_error(self):
        with self.assertRaisesRegex(ValueError, "len"):
            RandomText(-1, RandomWord(3))

    def test_a_bad_len_type_is_a_type_error(self):
        with self.assertRaisesRegex(TypeError, "len"):
            RandomText("3", RandomWord(3))  # type: ignore[arg-type]

    def test_a_word_that_is_not_a_fish_is_a_type_error(self):
        with self.assertRaisesRegex(TypeError, "word"):
            RandomText(3, "word")  # type: ignore[arg-type]
