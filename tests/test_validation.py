from unittest import TestCase

from random_fish._validation import check_fish, check_len
from random_fish.scalar import RandomInt


class CheckFishTestCase(TestCase):
    def test_a_class_is_named_by_itself(self):
        with self.assertRaisesRegex(TypeError, "the class RandomInt") as ctx:
            check_fish("item", RandomInt)

        self.assertIn("item", str(ctx.exception))
        self.assertNotIn("_ProtocolMeta", str(ctx.exception))

    def test_a_value_that_is_not_a_class_is_named_by_its_type(self):
        with self.assertRaisesRegex(TypeError, "got str"):
            check_fish("item", "x")

    def test_a_fish_is_accepted(self):
        check_fish("item", RandomInt(1, 2))


class CheckLenTestCase(TestCase):
    def test_a_class_is_a_type_error_naming_the_class(self):
        with self.assertRaisesRegex(TypeError, "the class RandomInt") as ctx:
            check_len(RandomInt)

        self.assertIn("len", str(ctx.exception))
        self.assertNotIn("_ProtocolMeta", str(ctx.exception))

    def test_a_class_of_int_is_a_type_error(self):
        with self.assertRaisesRegex(TypeError, "the class int"):
            check_len(int)

    def test_a_value_that_is_not_a_class_is_named_by_its_type(self):
        with self.assertRaisesRegex(TypeError, "got str"):
            check_len("3")

    def test_an_int_and_a_fish_are_accepted(self):
        check_len(0)
        check_len(3)
        check_len(RandomInt(1, 2))

    def test_a_negative_int_is_a_value_error(self):
        with self.assertRaisesRegex(ValueError, "len"):
            check_len(-1)
