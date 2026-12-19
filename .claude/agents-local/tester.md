# Rules of random-fish for the tester

Besides the rules of the Python libraries of the kit
(`~/.claude/templates/python/agents-local/tester.md`), kept here in full:

- Stdlib `unittest`, no pytest, no framework of fixtures. A test that
  awaits is a method of an `IsolatedAsyncioTestCase`; the rest may be a
  `TestCase`. No base class of test cases of your own: the object under
  test is built in the body of the test.
- Checks are methods (`self.assertEqual`, `self.assertRaises` as a context
  manager, ...), never a bare `assert`: it vanishes under `python -O`.
- The same check over several inputs: `with self.subTest(...)`.
- A mock only at the edge of the system, patched where it is looked up.
- The tests run on the built wheel outside the repository root: import the
  package by name, read no file by a path from the repository.
- A fish has two protocols: each rule gets a case through `next()` and one
  through `await anext()`, the same checks on both.
- Randomness: assert what holds for every value (a range, a type, a length,
  membership), never one value; where the rule is a distribution, a loop
  of draws, its count in the test.
- One test file a module: `random_fish/<module>.py` is
  `tests/test_<module>.py`.
- Targets: `make test`; one module `uv run python -m unittest tests.test_<module>`.
