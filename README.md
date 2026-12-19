# Random Fish

[![CI](https://github.com/abkarotki/random-fish/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/abkarotki/random-fish/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/random-fish)](https://pypi.org/project/random-fish/)
[![Python](https://img.shields.io/pypi/pyversions/random-fish)](https://pypi.org/project/random-fish/)
[![License](https://img.shields.io/pypi/l/random-fish)](LICENSE)

Generates different random objects according to different strategies.

## Install

```bash
pip install random-fish
```

## Example

```python
from random_fish import RandomTemplatedString
from random_fish.contrib.adjectives import RandomAdjective
from random_fish.contrib.animals import RandomAnimal

codename = RandomTemplatedString("{} {}", RandomAdjective(), RandomAnimal())
next(codename)  # "Brave Tapir"
```

See `examples/demo/` for nested generators, sync and async.

## Documentation

- [Tutorial](docs/tutorial.md)
- How-to: [relative to now](docs/how-to/relative-dates.md),
  [ready-made fishes (contrib)](docs/how-to/contrib.md)
- [Reference](docs/reference.md)
- [Explanation](docs/explanation.md)

Contributing: [docs/contributing.md](docs/contributing.md).
