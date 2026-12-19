# CLAUDE.md

Guidance for Claude Code in this repository. Keep it short and do not repeat
what the README or the code says: link to them.

## What this is

`random-fish`: a library (Python >= 3.13) of composable generators of random
values, "fish". The intended uses are listed in `TODO.txt` with the open
problems.

## Layout

- `random_fish/base.py`: `RandomFishInterface[T]` (one value, `__next__` and
  `__anext__`) and `RandomSchoolOfFishInterface[T]` (many, `__iter__` and
  `__aiter__`).
- `random_fish/iterators.py`: `RandomFishIterator`, the repetition every
  `len` goes through (`int` or a fish of `int`).
- The other modules, a domain each (`scalar`, `choice`, `datetime`,
  `strings`, `structural`, `collections`), all re-exported by
  `random_fish/__init__.py`.
- `examples/demo/` the nested usage, `examples/performance/` sync against
  async.
- `random_fish/contrib/`: ready-made fishes (`people`, `animals`,
  `adjectives`, `colors`, `jobs`), not re-exported by the root.
- `tests/test_<module>.py` for each module, `tests/contrib/` for contrib.

## Commands

Everything goes through `make` (run `make` alone for the target list); uv
provides the environments and interpreters.

```bash
make check        # what CI runs: lint, test, coverage, wheel-test, doc, cl-check
make lint         # black --check, isort --check, flake8, mypy
make test         # unittest on the working tree
make coverage     # the same under coverage; fails below 95%
make wheel-test   # unittest on the built wheel, PYTHONS="3.13 3.14 3.15"
make format       # isort, black
make doc          # apidoc, then Sphinx; warnings are errors
make doc-serve    # doc, then serve docs/build/ [DOC_HOST=0.0.0.0 DOC_PORT=8000]
```

One test: `uv run python -m unittest tests.test_scalar.RandomIntTestCase`.
The working tree runs on 3.13 (`.python-version`); the wheel on one
interpreter: `make wheel-test PYTHONS=3.15`.

## Flows and agents (claude-kit >= 0.2.0)

Changes follow the flows of `~/.claude/flows/README.md` with the agents
`tester`, `coder`, `reviewer`, `servicer`; their rules for this repository
are in `.claude/agents-local/`. Of this repository:

- One area, the root: every brief and every call of an agent says
  `Area: .`.
- No design documents yet: `full` is not used until a design lives in
  `docs/design/`; a new public API is talked through in plan mode and the
  brief carries its decisions.

## Rules

- Commits and pull requests: a short title of what was done, a blank line,
  lines within 72 columns; no rationale. A pull request is squashed.
- Every pull request carries a fragment in `changelog.d/` (an empty
  `+<slug>.misc.md` for an internal change).
- The routine goes by the targets of the section "Routine" of the Makefile
  (`scripts/`): `make pr`, `make ci`, `make merged`, `make release`,
  `make tag`. A tag publishes: only on the user's approval. The agent never
  merges.
- The version is in `pyproject.toml` alone (`make release` sets it);
  `random_fish.__version__` reads it from the distribution.
- The supported interpreters are listed in three places with nothing
  linking them: `PYTHONS` in the Makefile, the classifiers and the `wheel`
  matrix in `.github/workflows/ci.yml`. Change them together; the first is
  the default (`.python-version`).
