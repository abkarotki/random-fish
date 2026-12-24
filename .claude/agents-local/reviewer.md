# Rules of random-fish for the reviewer

Adds to the agent `reviewer` of claude-kit (`~/.claude/agents/reviewer.md`),
which reads this file; the standards of code and tests come with the brief
(`~/.claude/standards/`).

- Rules of the code: also those of `.claude/agents-local/coder.md`; of the
  tests: also those of `.claude/agents-local/tester.md`. A finding: a rule
  tested by one protocol only, an assertion on one random value.
- Checks: `make lint`, `make coverage`, `uv run python -c ...` for a short
  script.
