# Explanation

## Relative to now: assumptions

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
