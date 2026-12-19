from unittest import TestCase

import random_fish.contrib


class ContribPackageTestCase(TestCase):
    def test_the_package_exports_none_of_the_presets(self):
        for name in (
            "RandomFirstName",
            "RandomSurname",
            "RandomAnimal",
            "RandomAdjective",
            "RandomColor",
            "RandomJob",
        ):
            with self.subTest(name=name):
                self.assertFalse(hasattr(random_fish.contrib, name))
