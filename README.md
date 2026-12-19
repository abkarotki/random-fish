# Random Fish

Generates different random objects according to different strategies.

## For Consumers

```bash
pip install random-fish
```

See `examples/demo/` for nested generators, sync and async.

### Relative to now

```python
from datetime import timedelta

from random_fish import RandomDateTime

last_month = RandomDateTime.past(timedelta(days=30))
next_week = RandomDateTime.future(timedelta(days=7))
around_now = RandomDateTime.between(timedelta(hours=1), timedelta(hours=1))
week_a_month_ago = RandomDateTime.past(
    timedelta(days=7), offset=timedelta(days=-30)
)
```

`offset` shifts the base (now) for `past` and `future`: negative into the
past, positive into the future (`between` has none). The values are naive
(local time); for aware values use `RandomDateTime(min, max)` with aware
bounds. Dates and times of day come from a drawn value: `next(fish).date()`
and `next(fish).time()`.

Assumptions:

- The range is formed when the builder is called (the creation of the
  fish), from the clock plus `offset`. A fish that lives long enough sees
  its future become the present or the past; the consumer decides when to
  build it.
- The values are naive local time, so a daylight-saving change may shift
  the range.
- Dates near the year 1 or 9999 and a huge span or offset raise the
  `OverflowError` of `datetime`.
- The one-microsecond margin goes through float timestamps: far from 1970
  (before about 1700 or after about 2250) it can round away, and now itself
  can be drawn.
- A `past` range stays where it was formed and slides away from the present
  as the process lives on.

## For Developers

[uv](https://docs.astral.sh/uv/) provides the environments and the
interpreters; everything goes through `make`:

```bash
git clone https://github.com/abkarotki/random-fish.git
cd random-fish
make            # the list of targets
make check      # what CI runs: lint, test, coverage, wheel-test, doc, cl-check
make format     # isort, black
make wheel-test # the tests on the built wheel, Python 3.13, 3.14, 3.15
```

Every change adds a news fragment to `changelog.d/` (see its README).

### Releasing

1. A pull request per change, squashed into `main`.
2. `make release VERSION=X.Y.Z` from `main`: the branch `release-X.Y.Z`, the
   version set, `CHANGELOG.md` collated from `changelog.d/`; its pull
   request merged.
3. `make tag VERSION=X.Y.Z`: the tag `vX.Y.Z` on the merge commit starts the
   workflow `release`, which tests the wheel, publishes it to TestPyPI,
   tests it from there and, after the approval of the environment `pypi`,
   publishes it to PyPI.
