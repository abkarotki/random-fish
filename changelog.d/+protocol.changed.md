Made `RandomFishInterface` a runtime-checkable `Protocol`, so any object with `__next__` and `__anext__` is a fish without inheriting from it; explicit subclasses work as before.
