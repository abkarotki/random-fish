# Random Fish Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

<!-- towncrier release notes start -->

## [0.3.0] - 2026-12-19
### Added
- Added the `random_fish.contrib` subpackage of ready-made fishes with 100 entries each: `RandomFirstName` and `RandomSurname` in `random_fish.contrib.people`, `RandomAnimal` in `random_fish.contrib.animals`, `RandomAdjective` in `random_fish.contrib.adjectives`, `RandomColor` in `random_fish.contrib.colors`, `RandomJob` in `random_fish.contrib.jobs`.
- The package is typed (`py.typed`) and supports Python 3.14 and 3.15.
- `RandomDateTime.past`, `.future` (with an `offset` of the base) and `.between` built ranges relative to now, for tests that must not depend on absolute dates.

### Changed
- Changed the argument order of `RandomMap`: `len` is now last, `RandomMap(key, value, len)`, as in `RandomList` and `RandomSet`.
- Made `RandomFishInterface` a runtime-checkable `Protocol`, so any object with `__next__` and `__anext__` is a fish without inheriting from it; explicit subclasses work as before.
- Made the constructors reject bad arguments at creation with `ValueError` (a wrong value, such as a negative `len`, `min` above `max` or no choices) or `TypeError` (a wrong type, such as an item that is not a fish), where they used to fail at the first draw or return garbage.
- `RandomDateTime` with aware bounds now returns aware values (a random UTC offset between the offsets of the bounds), where it returned naive local times before. Its values are whole seconds.

### Fixed
- Fixed the async paths of `RandomMap`, `RandomString`, `RandomTemplatedString` and the length of a collection: they now use `anext()` only. `RandomDateTime` keeps the time zone of its bounds, as a random UTC offset between their offsets, draws whole seconds in `[min, max]` inclusive, and raises `TypeError` for a mix of aware and naive bounds.
- Fixed the validation of classes: a class given as `len` is now rejected at construction, and the error names the class instead of `_ProtocolMeta`.

### Removed
- The package metadata constants (`NAME`, `TITLE`, `DESCRIPTION`, `VERSION`, `PY_VERSION`, `AUTHOR`, `AUTHOR_EMAIL`) were removed; the version is `random_fish.__version__`, read from the distribution.

## [0.2.1] - 2025-11-09
### Added
- Prepare performance scripts. See `examples/performance/` directory for details.
- Prepare demos. See `examples/demo/` directory for details.
- Implement `RandomFish` classes for string types. See `random_fish/strings.py` file for details.
- Implement `RandomFish` classes for collections. See `random_fish/collections.py` file for details.
- Implement `RandomFishIterator` class. See `random_fish/iterators.py` file for details.
- Implement `RandomFish` classes for datestime object. See `random_fish/datetime.py` file for details.
- Implement `RandomFish` classes for choices. See `random_fish/choices.py` file for details.
- Implement `RandomFish` classes for structured types. See `random_fish/structural.py` file for details.
- Implement `RandomFish` classes for scalar types. See `random_fish/scalar.py` file for details.
- Implement interfaces for `RandomFish`. see `random_fish/base.py` file for details.

## [0.1.0] - 2025-11-06

### Added
- Generate of skeleton for the project. See `./` directory for details.
