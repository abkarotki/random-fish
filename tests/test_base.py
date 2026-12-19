from unittest import IsolatedAsyncioTestCase

from random_fish.base import RandomFishInterface, RandomSchoolOfFishInterface


class RandomFishInterfaceTestCase(IsolatedAsyncioTestCase):
    def test_next_is_not_implemented(self):
        fish: RandomFishInterface[int] = RandomFishInterface()

        with self.assertRaises(NotImplementedError):
            next(fish)

    async def test_anext_is_not_implemented(self):
        fish: RandomFishInterface[int] = RandomFishInterface()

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
