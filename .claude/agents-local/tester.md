# Rules of random-fish for the tester

- Stdlib `unittest`, `IsolatedAsyncioTestCase` where a test awaits. The
  rules of the kit win over the older tests: no `ClassTestingHelper` (of
  `tests/helpers.py`) in a new test, the object built in the body of the
  test; an old test is moved only when its module is touched.
- A fish has two protocols: each rule gets a case through `next()` and one
  through `await anext()`, the same checks on both.
- Randomness: assert what holds for every value (a range, a type, a length,
  membership), never one value; where the rule is a distribution, a loop
  of draws, its count in the test.
- One test file a module: `random_fish/<module>.py` is
  `tests/test_<module>.py`.
- Targets: `make test`; one module `uv run python -m unittest tests.test_<module>`.
