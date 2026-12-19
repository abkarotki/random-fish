# Tutorial: your first fishes

In this tutorial you build a small random weather report, step by step:
a number, a word picked from a list, a sentence made of both, a list of
sentences, the same in async code, and finally a report signed by a
random code name. Every step adds a few lines to one script; run the
script after each step and you see what it gives.

The values are random, so your output differs from the one shown here:
the comments say "for example".

## 1. Install

You need Python 3.13 or newer. Create a virtual environment and install
the package into it:

```bash
python -m venv .venv
. .venv/bin/activate
pip install random-fish
```

Create an empty file `weather.py` in the same directory. You add every
step below to the end of this file and run it with:

```bash
python weather.py
```

## 2. A first fish

A fish is an object that gives a new random value each time you call
`next()` on it. Start with a die: a random integer from 1 to 6, both ends
included. Put this in `weather.py`:

```python
from random_fish import RandomInt

dice = RandomInt(1, 6)
print(next(dice))
print([next(dice) for _ in range(5)])
```

Run the script. It prints, for example:

```text
4
[6, 3, 3, 4, 5]
```

The same fish gives a new value at every `next()`; you build it once and
draw from it as often as you need.

## 3. A choice

`RandomChoice` picks one of the values you give it. Add the sky of the
forecast to the end of `weather.py`:

```python
from random_fish import RandomChoice

weather = RandomChoice("sunny", "cloudy", "rainy")
print(next(weather))
```

Run the script again. The last line is, for example:

```text
cloudy
```

## 4. A fish inside a fish

Fishes compose: a fish can take other fishes as its parts and draw from
them each time it is drawn itself. `RandomTemplatedString` fills a
`str.format` template with values of the fishes it holds. Add:

```python
from random_fish import RandomTemplatedString

forecast = RandomTemplatedString(
    "{sky}, {degrees}C", sky=weather, degrees=RandomInt(-5, 30)
)
print(next(forecast))
```

The last line is now, for example:

```text
rainy, 23C
```

Go one level deeper: a list of forecasts. `RandomList` draws its item
fish `len` times:

```python
from random_fish import RandomList

week = RandomList(forecast, len=3)
print(next(week))
```

For example:

```text
['cloudy, 7C', 'rainy, 11C', 'sunny, -1C']
```

The length can be a fish too. Here every list has from one to three
forecasts:

```python
some_days = RandomList(forecast, len=RandomInt(1, 3))
print(next(some_days))
print(next(some_days))
```

For example:

```text
['sunny, 27C', 'rainy, 27C']
['sunny, 8C']
```

## 5. The same in async code

Every fish also works with `await anext()`, and then the fishes it holds
are drawn through `anext()` too. Add:

```python
import asyncio


async def main():
    print(await anext(forecast))
    print(await anext(some_days))


asyncio.run(main())
```

The two new lines are, for example:

```text
sunny, 18C
['cloudy, 4C', 'cloudy, 13C']
```

## 6. A ready-made fish

`random_fish.contrib` holds fishes that need no arguments, such as
adjectives and animals. Make a code name for the reporter:

```python
from random_fish.contrib.adjectives import RandomAdjective
from random_fish.contrib.animals import RandomAnimal

codename = RandomTemplatedString("{} {}", RandomAdjective(), RandomAnimal())
print(next(codename))
```

For example:

```text
Jolly Antelope
```

Put it all together in a dictionary with `RandomDict`:

```python
from random_fish import RandomDict

report = RandomDict(reporter=codename, days=some_days)
print(next(report))
```

The last line is, for example:

```text
{'reporter': 'Steady Owl', 'days': ['sunny, 18C', 'sunny, 29C']}
```

You have built a random report out of fishes nested three levels deep,
drawn it in sync and in async code, and used a ready-made fish.

## Where to go next

- How-to guides: [relative to now](how-to/relative-dates.md),
  [ready-made fishes (contrib)](how-to/contrib.md).
- [Reference](reference.md): every fish, its arguments and its errors.
- [`examples/demo/`](../examples/demo/): a nested dataclass of people,
  in [sync](../examples/demo/sync.py) and
  [async](../examples/demo/async.py) form.
