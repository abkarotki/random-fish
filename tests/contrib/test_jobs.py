from unittest import IsolatedAsyncioTestCase, TestCase

import random_fish
from random_fish.base import RandomFishInterface
from random_fish.contrib import jobs
from random_fish.contrib.jobs import _JOBS, RandomJob
from random_fish.contrib.people import _FIRST_NAMES, RandomFirstName
from random_fish.strings import RandomTemplatedString
from random_fish.structural import RandomDict


class JobsListTestCase(TestCase):
    def test_the_list_has_100_distinct_single_capitalised_words(self):
        self.assertEqual(len(_JOBS), 100)
        self.assertEqual(len(set(_JOBS)), 100)
        for word in _JOBS:
            self.assertTrue(word.isascii() and word.isalpha(), word)
            self.assertTrue(word[0].isupper(), word)
            self.assertTrue(word[1:].islower() or len(word) == 1, word)

    def test_the_list_is_sorted(self):
        self.assertEqual(list(_JOBS), sorted(_JOBS))

    def test_the_known_jobs_are_in_the_list(self):
        self.assertIn("Baker", _JOBS)
        self.assertIn("Pilot", _JOBS)
        self.assertIn("Teacher", _JOBS)


class JobsModuleTestCase(TestCase):
    def test_all_names_the_class(self):
        self.assertEqual(list(jobs.__all__), ["RandomJob"])

    def test_the_preset_is_not_in_the_root_package(self):
        self.assertFalse(hasattr(random_fish, "RandomJob"))

    def test_the_class_takes_no_arguments(self):
        with self.assertRaises(TypeError):
            RandomJob(1)  # type: ignore[call-arg]


class RandomJobTestCase(IsolatedAsyncioTestCase):
    def test_it_is_a_fish(self):
        self.assertIsInstance(RandomJob(), RandomFishInterface)

    def test_next_is_a_member_of_the_list(self):
        fish = RandomJob()

        for _ in range(200):
            value = next(fish)
            self.assertIsInstance(value, str)
            self.assertIn(value, _JOBS)

    async def test_anext_is_a_member_of_the_list(self):
        fish = RandomJob()

        for _ in range(200):
            value = await anext(fish)
            self.assertIsInstance(value, str)
            self.assertIn(value, _JOBS)

    def test_next_draws_the_whole_list(self):
        fish = RandomJob()

        self.assertEqual({next(fish) for _ in range(3000)}, set(_JOBS))

    async def test_anext_draws_the_whole_list(self):
        fish = RandomJob()

        values = {await anext(fish) for _ in range(3000)}

        self.assertEqual(values, set(_JOBS))


class JobsCompositionTestCase(IsolatedAsyncioTestCase):
    def test_next_a_name_and_a_job_from_a_template(self):
        fish = RandomTemplatedString("{} {}", RandomFirstName(), RandomJob())

        name, job = next(fish).split(" ")

        self.assertIn(name, _FIRST_NAMES)
        self.assertIn(job, _JOBS)

    async def test_anext_a_name_and_a_job_from_a_template(self):
        fish = RandomTemplatedString("{} {}", RandomFirstName(), RandomJob())

        name, job = (await anext(fish)).split(" ")

        self.assertIn(name, _FIRST_NAMES)
        self.assertIn(job, _JOBS)

    def test_next_a_dict_with_a_name_and_a_job(self):
        value = next(RandomDict(name=RandomFirstName(), job=RandomJob()))

        self.assertEqual(set(value), {"name", "job"})
        self.assertIn(value["name"], _FIRST_NAMES)
        self.assertIn(value["job"], _JOBS)

    async def test_anext_a_dict_with_a_name_and_a_job(self):
        fish = RandomDict(name=RandomFirstName(), job=RandomJob())

        value = await anext(fish)

        self.assertEqual(set(value), {"name", "job"})
        self.assertIn(value["name"], _FIRST_NAMES)
        self.assertIn(value["job"], _JOBS)
