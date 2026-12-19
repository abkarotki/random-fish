# Contributing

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

## Releasing

1. A pull request per change, squashed into `main`.
2. `make release VERSION=X.Y.Z` from `main`: the branch `release-X.Y.Z`, the
   version set, `CHANGELOG.md` collated from `changelog.d/`; its pull
   request merged.
3. `make tag VERSION=X.Y.Z`: the tag `vX.Y.Z` on the merge commit starts the
   workflow `release`, which tests the wheel, publishes it to TestPyPI,
   tests it from there and, after the approval of the environment `pypi`,
   publishes it to PyPI.

## Rules of the repository

- The arguments of a fish are validated when it is built: `ValueError` for
  a wrong value, `TypeError` for a wrong type; the message names the
  argument.
- A fish implements both protocols: `__next__` and `__anext__` (or
  `__iter__` and `__aiter__`); the async one composes the async protocol of
  the fish it holds, never their sync one.
- The value of a fish is logged at debug level under `if __debug__:`.
- A public class is in the `__all__` of its module and in the import and
  the `__all__` of `random_fish/__init__.py`.
- Class members, top to bottom: class attributes and slots; static methods;
  class methods; `__init__`; properties; the other special methods; the
  instance methods. Within a group the public members come first, then the
  private ones.
- Tests use stdlib `unittest`, checks are `self.assert*` methods (never a
  bare `assert`); each rule of a fish is tested through `next()` and
  through `await anext()`.
- Coverage is at 100%; `make coverage` fails below 95%.
- Every pull request carries a fragment in `changelog.d/` (an empty
  `+<slug>.misc.md` for an internal change).
- A ready-made fish in `random_fish/contrib/` is a class with no arguments,
  a subclass of `BaseRandomChoice[str]` over a private sorted tuple of 100
  distinct English words in ASCII letters, with its test in
  `tests/contrib/`. Localizations are welcome.

## AI agents

The repository is worked with AI agents; their rules for this repository
are in [`.claude/agents-local/`](../.claude/agents-local/).
