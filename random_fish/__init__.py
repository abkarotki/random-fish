"""Random Fish.

Generates different random objects according to different strategies.
"""

__all__ = (
    "__version__",
    "RandomBool",
    "RandomFloat",
    "RandomInt",
    "RandomDateTime",
    "RandomChoice",
    "RandomEnumChoice",
    "RandomString",
    "RandomWord",
    "RandomTemplatedString",
    "RandomText",
    "RandomTuple",
    "RandomDict",
    "RandomDataclass",
    "RandomFishIterator",
    "RandomList",
    "RandomSet",
    "RandomMap",
)

from importlib.metadata import version as _dist_version

from random_fish.choice import RandomChoice, RandomEnumChoice
from random_fish.collections import RandomList, RandomMap, RandomSet
from random_fish.datetime import RandomDateTime
from random_fish.iterators import RandomFishIterator
from random_fish.scalar import RandomBool, RandomFloat, RandomInt
from random_fish.strings import (
    RandomString,
    RandomTemplatedString,
    RandomText,
    RandomWord,
)
from random_fish.structural import (
    RandomDataclass,
    RandomDict,
    RandomTuple,
)

__version__ = _dist_version("random-fish")
