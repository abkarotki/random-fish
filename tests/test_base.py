from unittest import IsolatedAsyncioTestCase

from random_fish.base import RandomFishInterface, RandomSchoolOfFishInterface
from tests.fishes import AsyncHalfFish, ForeignFish, HalfFish


class BareFish(RandomFishInterface[int]):
    pass


class RandomFishInterfaceTestCase(IsolatedAsyncioTestCase):
    def test_next_is_not_implemented(self):
        fish: RandomFishInterface[int] = BareFish()

        with self.assertRaises(NotImplementedError):
            next(fish)

    async def test_anext_is_not_implemented(self):
        fish: RandomFishInterface[int] = BareFish()

        with self.assertRaises(NotImplementedError):
            await anext(fish)


class RandomSchoolOfFishInterfaceTestCase(IsolatedAsyncioTestCase):
    def test_iter_is_not_implemented(self):
        school: RandomSchoolOfFishInterface[int] = RandomSchoolOfFishInterface()

        with self.assertRaises(NotImplementedError):
            iter(school)

    async def test_aiter_is_not_implemented(self):
        school: RandomSchoolOfFishInterface[int] = RandomSchoolOfFishInterface()

        with self.assertRaises(NotImplementedError):
            async for _ in school:
                pass


class RandomFishInterfaceStructuralTestCase(IsolatedAsyncioTestCase):
    def test_an_object_with_both_methods_is_a_fish_without_inheriting(self):
        self.assertIsInstance(ForeignFish(1), RandomFishInterface)

    def test_an_object_with_one_method_is_not_a_fish(self):
        self.assertNotIsInstance(HalfFish(1), RandomFishInterface)
        self.assertNotIsInstance(AsyncHalfFish(1), RandomFishInterface)

    async def test_a_subclass_that_overrides_nothing_keeps_the_defaults(self):
        class Plain(RandomFishInterface[int]):
            pass

        fish = Plain()

        self.assertIsInstance(fish, RandomFishInterface)
        with self.assertRaises(NotImplementedError):
            next(fish)
        with self.assertRaises(NotImplementedError):
            await anext(fish)
