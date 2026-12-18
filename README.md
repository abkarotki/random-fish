# Random Fish

Generates different random objects according to different strategies.

## For Consumers

```bash
pip install random-fish
```

See `examples/demo/` for nested generators, sync and async.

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
