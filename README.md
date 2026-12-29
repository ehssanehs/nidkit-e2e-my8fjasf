# nidkit

`nidkit` is a small, dependency-free Python package for turning arbitrary text
into URL-friendly slugs. It ships a pure `slugify` function, a `python -m
nidkit` command-line interface, and an offline test suite.

## Requirements

- Python 3.8 or newer.
- Standard library only. No third-party packages, packaging metadata, or network
  access are required.

### Environment note (`python` vs `python3`)

This workspace provides `python3` (verified: Python 3.10.12 at
`/usr/bin/python3`) and does **not** provide a `python` executable. Every
command below therefore uses `python3`. If your environment has a `python`
executable, you may substitute it; on this machine the `python` command fails
with `python: command not found`.

## Usage

### Slugs from Python

```console
$ python3 -c "from nidkit.slug import slugify; print(slugify('Hello, World!'))"
hello-world
```

`slugify` is also re-exported from the package root:

```console
$ python3 -c "from nidkit import slugify; print(slugify('Café au lait'))"
cafe-au-lait
```

### Command line

The command line is available without installation when run from the repository
root:

```console
$ python3 -m nidkit --version
0.1.0

$ python3 -m nidkit --slug "Hello, World!"
hello-world

$ python3 -m nidkit --slug "  Multiple   Spaces  "
multiple-spaces

$ python3 -m nidkit --slug "---already--slugged---"
already-slugged

$ python3 -m nidkit --slug "!!!"
(prints an empty line)

$ python3 -m nidkit --slug "A1 B2"
a1-b2
```

- `--version` prints `0.1.0` (the value of `nidkit.__version__`) followed by a
  newline and exits with status 0.
- `--slug TEXT` prints `slugify(TEXT)` followed by a newline and exits with
  status 0. An empty result is still printed as a blank line.
- When both `--version` and `--slug` are supplied, `--version` takes precedence
  regardless of argument order.
- With no arguments, the CLI prints its usage message to standard error and
  exits with status 2.
- `--help` prints usage information to standard output and exits with status 0.

### Slugification rules

Given input `text`, `slugify`:

1. Applies Unicode NFKD normalization.
2. Drops characters that cannot be encoded as ASCII (`Café` becomes `Cafe`).
3. Lowercases the result.
4. Replaces each run of characters outside `a-z` and `0-9` with a single
   hyphen.
5. Strips leading and trailing hyphens.

Examples:

| Input                     | Output           |
| ------------------------- | ---------------- |
| `Hello, World!`           | `hello-world`    |
| `  Multiple   Spaces  `   | `multiple-spaces`|
| `---already--slugged---`  | `already-slugged`|
| `!!!`                     | `` (empty)       |
| `A1 B2`                   | `a1-b2`          |
| `Café au lait`            | `cafe-au-lait`   |
| `Python 3.10 Release`     | `python-3-10-release` |

## Layout

- `nidkit/__init__.py` — defines `__version__` and re-exports `slugify`.
- `nidkit/slug.py` — pure `slugify(text)` implementation.
- `nidkit/cli.py` — argparse-based CLI and `main(argv=None) -> int`.
- `nidkit/__main__.py` — module-execution shim for `python3 -m nidkit`.
- `tests/test_slugify.py` — unit tests for `slugify`.
- `tests/test_cli.py` — subprocess tests for the CLI entry point.

## Running the tests

From the repository root, the guaranteed offline unittest path is:

```console
$ python3 -m unittest discover -s tests
```

Individual modules can be run directly:

```console
$ python3 -m unittest tests.test_slugify
$ python3 -m unittest tests.test_cli
```

If `pytest` happens to be installed, the same tests are also discovered with
`python3 -m pytest tests`; pytest is optional and not required.

## Imports

Runtime code under `nidkit/` uses only the standard library (`argparse`, `re`,
`sys`, `unicodedata`) plus intra-package imports (`nidkit.cli`, `nidkit.slug`).
Tests use the standard library `subprocess`, `sys`, `unittest`, and `pathlib`.
