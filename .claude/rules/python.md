---
paths:
  - "scripts/**/*.py"
---

# Python style: lean, modular, injectable

Applies to code you add or change. It is no warrant to restructure a script that works (`CLAUDE.md` §8).

Reference points, each for the one idea named: Bernhardt's "functional core, imperative shell"; Rhodes on
pushing I/O outward; Hettinger and Beazley for idiom and economy. Where a reference and a rule below differ,
the rule wins.

- Core: pure functions. No I/O, no mutation of arguments, the same output for the same input. The core
  returns what should be written or logged; an edge does it.
- Edges: I/O (files, database, network, clock, randomness, logging) lives in the script's entry point or a
  thin function it calls, which builds what the core needs and passes it in.
- Pass dependencies as function arguments (a connection, a path, a clock). No DI container, no globals, no
  singletons, no module-level mutable state.
- Importing a module only defines names: no import-time side effects.
- A path or setting that already has a home (`GUIDEBOOK_DB_PATH`, a `governance/*.yaml` file) is read from
  that home, never retyped in code (`CLAUDE.md` rules 5 and 8).
- A registry is a plain dict of name -> callable or config, filled explicitly in its module and not by
  decorators. Create one only when two interchangeable implementations exist, and never beside a registry
  that already lists the same things (`governance/check-registry.yaml` is the one inventory of checks).
- Use functions and dicts of callables where a base class or hierarchy would otherwise go.
- Add an abstraction only when a second use exists.
- Use the standard library before adding a dependency.
- Tests: the core is tested with plain values and no patching; edges are replaced by fakes passed as
  arguments.
