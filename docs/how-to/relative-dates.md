# Relative to now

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

Assumptions: see [Explanation](../explanation.md).
