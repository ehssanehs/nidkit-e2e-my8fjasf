"""Command-line interface for nidkit."""

import argparse
import sys

import nidkit
from nidkit.slug import slugify


def build_parser() -> argparse.ArgumentParser:
    """Build and return the nidkit argument parser."""
    parser = argparse.ArgumentParser(
        prog="nidkit",
        description="Small text utilities for nidkit.",
    )
    parser.add_argument(
        "--version",
        action="store_true",
        help="print the nidkit version and exit",
    )
    parser.add_argument(
        "--slug",
        metavar="TEXT",
        default=None,
        help="print a slugified version of TEXT and exit",
    )
    return parser


def _normalize_argv(argv):
    """Coalesce ``--slug TEXT`` so TEXT may begin with a hyphen.

    argparse treats a separate value starting with ``-`` as an option, so a
    value such as ``---already--slugged---`` would otherwise fail. Known
    option tokens are left alone so ``--slug --version`` remains an error.
    """
    known_options = {"--version", "--slug", "--help", "-h"}
    normalized = []
    index = 0
    while index < len(argv):
        token = argv[index]
        if (
            token == "--slug"
            and index + 1 < len(argv)
            and argv[index + 1] not in known_options
        ):
            normalized.append("--slug=" + argv[index + 1])
            index += 2
        else:
            normalized.append(token)
            index += 1
    return normalized


def main(argv=None) -> int:
    """Run the nidkit CLI and return a process exit code."""
    if argv is None:
        argv = sys.argv[1:]

    parser = build_parser()
    if not argv:
        parser.print_usage(sys.stderr)
        return 2

    try:
        args = parser.parse_args(_normalize_argv(argv))
    except SystemExit as exc:
        code = exc.code
        if code is None:
            return 0
        if isinstance(code, int):
            return code
        return 1

    if args.version:
        print(nidkit.__version__)
        return 0

    if args.slug is not None:
        print(slugify(args.slug))
        return 0

    parser.print_usage(sys.stderr)
    return 2
