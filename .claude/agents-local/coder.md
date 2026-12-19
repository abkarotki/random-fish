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
- Class members, top to bottom: class attributes and slots; static methods;
  class methods (`__init_subclass__` among them, written with an explicit
  `@classmethod`); `__init__`; properties; the other special methods
  (`__repr__`, `__eq__`, `__next__`, ...); the instance methods. Within a
  group the public members come first, then the private ones; the overloads
  of one method stay together, directly above its implementation. A
  flake8 plugin (`flake8-class-attributes-order`) can keep it, but only with
  `--class-attributes-order=docstring,meta_class,nested_class,constant,field,
  outer_field,static_method,class_method,__new__,__init__,__post_init__,
  property_method,magic_method,method,private_method` (as one value, no
  spaces): its default puts the class methods below `__init__`.
