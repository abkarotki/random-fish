import numbers
from decimal import Decimal
from fractions import Fraction
from unittest import IsolatedAsyncioTestCase

from random_fish.scalar import RandomBool, RandomFloat, RandomInt


class RandomBoolTestCase(IsolatedAsyncioTestCase):
    def test_next_is_a_bool(self):
        fish = RandomBool()

        for _ in range(50):
            self.assertIn(next(fish), (True, False))

    async def test_anext_is_a_bool(self):
        fish = RandomBool()

        for _ in range(50):
            self.assertIn(await anext(fish), (True, False))


class RandomIntTestCase(IsolatedAsyncioTestCase):
    def test_next_is_an_int_within_the_range(self):
        fish = RandomInt(1, 10)

        for _ in range(50):
            value = next(fish)
            self.assertIsInstance(value, int)
            self.assertTrue(1 <= value <= 10)

    async def test_anext_is_an_int_within_the_range(self):
        fish = RandomInt(1, 10)

        for _ in range(50):
            value = await anext(fish)
            self.assertIsInstance(value, int)
            self.assertTrue(1 <= value <= 10)


class RandomFloatTestCase(IsolatedAsyncioTestCase):
    def test_next_is_a_float_within_the_range(self):
        fish = RandomFloat(0.0, 1.0)

        for _ in range(50):
            value = next(fish)
            self.assertIsInstance(value, float)
            self.assertTrue(0.0 <= value <= 1.0)

    async def test_anext_is_a_float_within_the_range(self):
        fish = RandomFloat(0.0, 1.0)

        for _ in range(50):
            value = await anext(fish)
            self.assertIsInstance(value, float)
            self.assertTrue(0.0 <= value <= 1.0)


class RandomIntValidationTestCase(IsolatedAsyncioTestCase):
    def test_a_non_int_bound_is_a_type_error(self):
        for bad in (1.5, "1", None):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(TypeError, "min"):
                    RandomInt(bad, 5)  # type: ignore[arg-type]
                with self.assertRaisesRegex(TypeError, "max"):
                    RandomInt(1, bad)  # type: ignore[arg-type]

    def test_min_above_max_is_a_value_error(self):
        with self.assertRaisesRegex(ValueError, "min"):
            RandomInt(5, 1)

    def test_min_equal_to_max_is_valid(self):
        fish = RandomInt(4, 4)

        self.assertEqual(next(fish), 4)


class RandomFloatValidationTestCase(IsolatedAsyncioTestCase):
    def test_a_non_number_bound_is_a_type_error(self):
        for bad in ("1", None, [1.0]):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(TypeError, "min"):
                    RandomFloat(bad, 5.0)  # type: ignore[arg-type]
                with self.assertRaisesRegex(TypeError, "max"):
                    RandomFloat(1.0, bad)  # type: ignore[arg-type]

    def test_nan_and_infinity_are_value_errors(self):
        for bad in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(ValueError, "min"):
                    RandomFloat(bad, 5.0)
                with self.assertRaisesRegex(ValueError, "max"):
                    RandomFloat(1.0, bad)

    def test_min_above_max_is_a_value_error(self):
        with self.assertRaisesRegex(ValueError, "min"):
            RandomFloat(5.0, 1.0)

    def test_min_equal_to_max_is_valid(self):
        fish = RandomFloat(2.5, 2.5)

        self.assertEqual(next(fish), 2.5)

    def test_int_bounds_are_valid(self):
        fish = RandomFloat(1, 3)

        for _ in range(20):
            self.assertTrue(1 <= next(fish) <= 3)

    def test_a_fraction_bound_is_valid_and_draws_within_the_range(self):
        fish = RandomFloat(Fraction(1, 2), Fraction(5, 2))

        for _ in range(50):
            value = next(fish)
            self.assertIsInstance(value, float)
            self.assertTrue(0.5 <= value <= 2.5)

    def test_a_decimal_bound_is_a_type_error(self):
        with self.assertRaisesRegex(TypeError, "min"):
            RandomFloat(Decimal("1"), 5.0)  # type: ignore[arg-type]

    def test_an_int_bound_too_large_for_a_float_is_a_value_error(self):
        with self.assertRaisesRegex(ValueError, "max"):
            RandomFloat(0, 10**400)
        with self.assertRaisesRegex(ValueError, "min"):
            RandomFloat(-(10**400), 0)


class RandomIntIntegralTestCase(IsolatedAsyncioTestCase):
    def test_a_registered_integral_bound_is_valid_at_construction(self):
        class MyInt:
            def __init__(self, value: int):
                self._value = value

            def __index__(self) -> int:
                return self._value

        numbers.Integral.register(MyInt)

        RandomInt(MyInt(0), MyInt(3))  # type: ignore[arg-type]

    def test_a_registered_integral_min_above_max_is_a_value_error(self):
        class MyInt:
            def __init__(self, value: int):
                self._value = value

            def __index__(self) -> int:
                return self._value

        numbers.Integral.register(MyInt)

        with self.assertRaisesRegex(ValueError, "min"):
            RandomInt(MyInt(3), MyInt(0))  # type: ignore[arg-type]
