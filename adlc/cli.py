"""The `adlc` command line. Exit code 0 is success, 1 is a finding, 2 is bad input."""
import argparse
import json
import sys

from . import __version__, delta, facts, footprint, handback, hooks, index, init, lint, profile, ready, run, sources, vault, work
from .vault import AdlcError


def parser():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--vault", metavar="DIR", help="the vault (default: the nearest folder upward with .adlc/)")
    common.add_argument("--json", action="store_true", help="print one JSON object, for a tool")
    p = argparse.ArgumentParser(prog="adlc", description="Read and write a vault's .adlc/ folder. "
                                "Exit code 0 is success, 1 is a finding, 2 is bad input.")
    p.add_argument("--version", action="version", version=f"adlc {__version__}")
    sub = p.add_subparsers(dest="command", required=True, metavar="<command>")
    for module in (init, profile, ready, run, index, delta, sources, footprint, handback, lint, facts, work, hooks):
        module.register(sub, common)
    return p


def main(argv=None):
    args = parser().parse_args(argv)  # argparse exits with 2 on bad arguments
    if not hasattr(args, "json"):
        args.json = False
    try:
        if hasattr(args, "run_bare"):  # init: the vault does not exist yet
            out = args.run_bare(args)
        else:
            out = args.run(vault.find(args.vault), args)
    except AdlcError as e:
        if args.json:
            print(json.dumps({"error": str(e)}, ensure_ascii=False))
        print(f"adlc: {e}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(out.data, indent=2, ensure_ascii=False))
    elif out.lines:
        print(out.text)
    return out.code


if __name__ == "__main__":
    sys.exit(main())
