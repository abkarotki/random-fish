# Random Fish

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
