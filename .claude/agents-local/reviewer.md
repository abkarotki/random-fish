# Rules of random-fish for the reviewer

- Rules of step 3: those of `.claude/agents-local/coder.md`, a missing
  changelog fragment, comments that tell what the code says.
- Test rules of step 4 and of the mode of the tests:
  `.claude/agents-local/tester.md`; a rule tested by one protocol only, an
  assertion on one random value.
- Checks: `make lint`, `make coverage`, `uv run python -c ...` for a short
  script.
