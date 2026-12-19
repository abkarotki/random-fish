# Reference

Every public fish of `random_fish` and `random_fish.contrib`: its
constructor, the value of `next()` and the errors of its arguments. The
API reference generated from the code is built by `make doc` into
`docs/build/` (open `docs/build/index.html`).

## Common rules

- A fish has `__next__` and `__anext__`: `next(fish)` and
  `await anext(fish)` give a value of the same kind. The async path draws
  the fishes it holds through `anext()`, never through `next()`.
- An argument documented as a fish is any object with `__next__` and
  `__anext__` that is an instance, not a class; it need not inherit from
  `RandomFishInterface`.
- A `len` argument is an `int` (0 or more) or a fish of `int` (an
  instance, not a class), drawn once per value. A drawn negative `len`
  gives no items; a drawn value that is not an `int` raises the
  `TypeError` of `range()` at the draw.
- The arguments are checked when the fish is built: `TypeError` for a
  wrong type, `ValueError` for a wrong value; the message names the
  argument. A fish given where a fish is expected, if it is not one,
  raises `TypeError: <name> must be a fish (an object with __next__ and
  __anext__), got <type>`; for a class, `got the class <Name>`.
- The values come from the module-level generator of `random`:
  `random.seed()` makes them repeatable.
- Every drawn value is logged at debug level by the logger of its module
  (`random_fish.<module>`), unless Python runs with `-O`.
- Every class below is importable from `random_fish`, except the two
  interfaces of `random_fish.base`, `LengthType`, the `Base*` classes
  and the fishes of `random_fish.contrib`.

## `random_fish.base`

### `RandomFishInterface[T]`

- A runtime-checkable `typing.Protocol`: `__next__() -> T` and
  `async __anext__() -> T`. Both raise `NotImplementedError` unless
  overridden.

### `RandomSchoolOfFishInterface[T]`

- A generic base class (not a protocol): `__iter__() -> Iterator[T]` and
  `__aiter__() -> AsyncIterator[T]`. Both raise `NotImplementedError`
  unless overridden.

## `random_fish.iterators`

### `RandomFishIterator[T](item, len)`

- `item: RandomFishInterface[T]`; `len: LengthType`. No defaults.
- Not a fish: an iterable. `iter()` yields `len` values of `item` drawn
  by `next()`; `aiter()` yields them drawn by `anext()`, `len` drawn by
  `anext()` too. `len` is drawn once per iteration.
- `TypeError`: `item` is not a fish; `len` is neither an `int` nor a
  fish.
- `ValueError`: `len` is a negative `int`.

### `LengthType`

- `int | RandomFishInterface[int]`. In the `__all__` of the module, not
  re-exported by `random_fish`.

## `random_fish.scalar`

### `RandomBool()`

- No arguments.
- `next()`: `True` or `False`, with equal chances.

### `RandomInt(min, max)`

- `min: int`, `max: int`. No defaults.
- `next()`: an `int` in `[min, max]`, both ends included.
- `TypeError`: `min` or `max` is not an integral number (`bool` is one).
- `ValueError`: `min > max`.

### `RandomFloat(min, max)`

- `min: float`, `max: float`. No defaults. An `int` is accepted.
- `next()`: a `float` in `[min, max]` (`random.uniform`).
- `TypeError`: `min` or `max` is not a real number.
- `ValueError`: `min` or `max` is not finite (NaN, infinity, an `int`
  too large for a `float`); `min > max`.

## `random_fish.choice`

### `RandomChoice[T](*choices)`

- `*choices: T`, one or more values of any type.
- `next()`: one of `choices`, with equal chances per position. A single
  string is one choice: `RandomChoice("abc")` gives `"abc"`.
- `ValueError`: no `choices`.

### `RandomEnumChoice[E](enum)`

- `enum: type[E]`, `E` a subclass of `enum.Enum`.
- `next()`: one of the members of `enum`, aliases excluded.
- `TypeError`: `enum` is not a subclass of `Enum`.
- `ValueError`: `enum` has no members.

### `BaseRandomChoice[T]`

- The base of both and of every fish of `random_fish.contrib`:
  `next()` picks one of the tuple `self._choices`. Not in the `__all__`
  of the module.

## `random_fish.strings`

### `RandomString(len, chars)`

- `len: LengthType`; `chars: str`. No defaults.
- `next()`: a `str` of `len` characters, each one of `chars`.
- `TypeError`: `chars` is not a `str`; `len` is neither an `int` nor a
  fish.
- `ValueError`: `chars` is empty; `len` is a negative `int`.

### `RandomWord(len)`

- `len: LengthType`.
- `next()`: a `str` of `len` ASCII letters (`string.ascii_letters`).
- Errors: those of `len` for `RandomString`.

### `RandomTemplatedString(template, *args, **kwargs)`

- `template: str`; `*args`, `**kwargs`: fishes, of `str` in the type
  hints, of any value in practice.
- `next()`: `template.format(*values, **named_values)`, the values drawn
  from `args` and `kwargs`.
- `TypeError`: `template` is not a `str`; an argument is not a fish (the
  message names `argument <i>` or the keyword).
- At the draw, not at construction: a template that does not match the
  arguments raises the `IndexError` or `KeyError` of `str.format`.

### `RandomText(len, word)`

- `len: LengthType`; `word: RandomFishInterface[str]`. No defaults.
- `next()`: `len` values of `word` joined by single spaces.
- `TypeError`: `word` is not a fish; `len` is neither an `int` nor a
  fish.
- `ValueError`: `len` is a negative `int`.

## `random_fish.datetime`

### `RandomDateTime(min, max)`

- `min: datetime.datetime`, `max: datetime.datetime`. No defaults.
- `next()`: a `datetime` at a whole second, drawn with equal chances
  from the whole seconds of the timestamps in `[min, max]`.
  - Naive bounds: a naive value, local time.
  - Aware bounds: an aware value whose `tzinfo` is a fixed
    `datetime.timezone`, its offset a random whole number of seconds
    between the UTC offsets of `min` and `max`, both included.
- `TypeError`: `min` or `max` is not a `datetime` (a `date` is not one);
  one bound is aware and the other naive.
- `ValueError`: `max < min`; no whole second in `[min, max]`.

### `RandomDateTime.past(span, offset=timedelta(0))`

- Class method. `span: timedelta`; `offset: timedelta`, any sign.
- Returns a `RandomDateTime` over `[base - span, base - 1 µs]`, `base`
  being `datetime.now() + offset` at the call. Naive values.
- `TypeError`: `span` or `offset` is not a `timedelta`.
- `ValueError`: `span` is under one second.
- `OverflowError` of `datetime`: the range leaves the years 1 to 9999.

### `RandomDateTime.future(span, offset=timedelta(0))`

- Class method; the arguments and errors of `past`.
- Returns a `RandomDateTime` over `[base + 1 µs, base + span]`, `base`
  being `datetime.now() + offset` at the call. Naive values.

### `RandomDateTime.between(past, future)`

- Class method. `past: timedelta`, `future: timedelta`. No `offset`.
- Returns a `RandomDateTime` over `[now - past, now + future]`, `now`
  read at the call. Naive values.
- `TypeError`: `past` or `future` is not a `timedelta`.
- `ValueError`: `past` or `future` is under one second.

The assumptions of the three builders are in
[Explanation](explanation.md).

## `random_fish.structural`

### `RandomTuple[T](*args)`

- `*args`: fishes, zero or more.
- `next()`: a `tuple` of one value per fish, in order; `()` for none.
- `TypeError`: an argument is not a fish (`argument <i>`).

### `RandomDict(**kwargs)`

- `**kwargs`: fishes, zero or more.
- `next()`: a `dict` from each keyword to a value of its fish; `{}` for
  none.
- `TypeError`: an argument is not a fish (the message names the keyword).

### `RandomDataclass[T](dataclass_type, **kwargs)`

- `dataclass_type: type[T]`, a dataclass class; `**kwargs`: fishes.
- `next()`: `dataclass_type(**values)`, one value per keyword.
- `TypeError`: `dataclass_type` is not a dataclass class (an instance of
  one is not); an argument is not a fish.
- At the draw, not at construction: keywords that do not match the
  fields raise the `TypeError` of the dataclass constructor.

## `random_fish.collections`

`RandomList`, `RandomSet` and `RandomMap` are fishes and iterables:
`iter()` and `aiter()` yield the items of one draw, as
`RandomFishIterator` does.

### `RandomList[T](item, len)`

- `item: RandomFishInterface[T]`; `len: LengthType`. No defaults.
- `next()`: a `list` of `len` values of `item`.
- Errors: those of `RandomFishIterator`.

### `RandomSet[T](item, len)`

- `item: RandomFishInterface[T]`; `len: LengthType`. No defaults.
- `next()`: a `set` of `len` draws of `item`; equal draws merge, so it
  can hold fewer than `len` items.
- Errors: those of `RandomFishIterator`.

### `RandomMap[K, V](key, value, len)`

- `key: RandomFishInterface[K]`; `value: RandomFishInterface[V]`;
  `len: LengthType`. No defaults. `len` is last, as in `RandomList` and
  `RandomSet`.
- `next()`: a `dict` of `len` drawn pairs; a repeated key keeps its last
  value, so it can hold fewer than `len` items. `iter()` yields the
  `(key, value)` tuples.
- `TypeError`: `key` or `value` is not a fish; `len` is neither an `int`
  nor a fish.
- `ValueError`: `len` is a negative `int`.

### `BaseRandomSequence[C, T](item, len)`

- The base of `RandomList` and `RandomSet`. In the `__all__` of the
  module, not re-exported by `random_fish`.

## `random_fish.contrib`

Each fish takes no arguments and is a `BaseRandomChoice[str]`: `next()`
gives one of a fixed list of 100 English words, with equal chances. The
lists may change between releases, the class names do not. Import them
from their modules; neither `random_fish` nor `random_fish.contrib`
re-exports them.

| Module                           | Class             | A value of         |
| -------------------------------- | ----------------- | ------------------ |
| `random_fish.contrib.people`     | `RandomFirstName` | English given name |
| `random_fish.contrib.people`     | `RandomSurname`   | US surname (1)     |
| `random_fish.contrib.animals`    | `RandomAnimal`    | animal             |
| `random_fish.contrib.adjectives` | `RandomAdjective` | adjective          |
| `random_fish.contrib.colors`     | `RandomColor`     | color name         |
| `random_fish.contrib.jobs`       | `RandomJob`       | job title          |

(1) The 100 most frequent surnames of the 2010 US Census; the other lists
are chosen by hand.
