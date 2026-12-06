# Changelog

## 0.1.3

- Add dependency edges from an `if` condition inside a loop to the operations
  that its `continue` or `break` can skip. This fixes an undercount that gave
  a loop with a `continue` guard fewer paths than an equivalent loop with an
  `if` block. These guards also carry across `try`/`except` to later
  operations in the same iteration.
- Update the locked `filelock` dependency from 4.2.9 to 4.3.0 to address
  known vulnerabilities in the development environment.

## 0.1.2

- Add explicit `raise` statements that can exit a function to its callable
  outputs. Count paths ending at those statements in data-path metrics.

## 0.1.1

- Add SLSA build provenance and PyPI publish attestations for the wheel and source distribution.

## 0.1.0

Initial experimental release.

- Static dependency graphs for Python files and packages, exported as JSON or DOT.
- Scope profiles for reads, writes, calls, containers, dependency paths, and cycles.
- Python API, CLI with text/JSON profiles, and a workspace-scoped MCP server.
- Analyzer version included in graph JSON and profile summaries.

The graph model and output formats are experimental. Private names retain their
source spelling; Python name mangling is not connected.
