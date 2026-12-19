from unittest import TestCase

import random_fish as package


class PackageTestCase(TestCase):
    def test_version_is_that_of_the_distribution(self):
        from importlib.metadata import version

        self.assertEqual(package.__version__, version("random-fish"))
