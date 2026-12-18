# Rules of random-fish for the coder

- A fish is a `RandomFishInterface[T]` (one value) or builds on
  `RandomFishIterator` (many), both protocols always: `__next__` and
  `__anext__` (or `__iter__` and `__aiter__`); the async one composes the
  async protocol of the fish it holds, never their sync one.
- The value of a fish is logged at debug level under `if __debug__:`, as
  `logger.debug("instance: %r. value: %r.", self, val)`.
- A public class is in the `__all__` of its module and in the import and
  the `__all__` of `random_fish/__init__.py`.
- Docs of a change: a fragment in `changelog.d/` (see its README), the
  README for consumers when the API changes.
- Targets: `make format`, then `make check`. Coverage stays at or above 95%.
