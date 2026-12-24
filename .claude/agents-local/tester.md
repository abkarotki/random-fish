# Rules of random-fish for the tester

Adds to the agent `tester` of claude-kit (`~/.claude/agents/tester.md`),
which reads this file; how Python tests are written comes with the brief
(`~/.claude/standards/`).

- No base class of test cases of your own: the object under test is built
  in the body of the test.
- A fish has two protocols: each rule gets a case through `next()` and one
  through `await anext()`, the same checks on both.
- Randomness: assert what holds for every value (a range, a type, a length,
  membership), never one value; where the rule is a distribution, a loop
  of draws, its count in the test.
- Targets: `make test`; one module `uv run python -m unittest tests.test_<module>`.
