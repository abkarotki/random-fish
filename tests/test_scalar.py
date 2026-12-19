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
