#!/usr/bin/env python3
"""Find commercial terms of a statement of work copied into wiki pages.

    python3 commercial_check.py wiki/planning/Delivery plan.md wiki/features/   # files or folders
    python3 commercial_check.py --strict wiki/sources/                           # exit 1 on review items too
    python3 commercial_check.py --allow 'team of 3 reviewers' wiki/planning/     # waive a product term

A statement of work, a proposal or a contract mixes scope with terms. The scope belongs in the
wiki; the terms do not: effort in hours or person-days, team size and shape, hiring and
availability of the delivery team, rates, prices and budgets. A BA worker treats them as scope
content and its own report then says they were left out. The dispatcher runs this on every page
a worker wrote from such a source, before it reports (`ba-suite-subagent`, Do NOT).

Prints one line per finding: path:line: [level] category: match.
Levels: "fix" (a delivery-team figure: remove it, keep the phase or the dependency) and
"review" (a money amount or a budget word, which a product may legitimately carry, such as
a price the product shows: read it in context). Exit code 1 when any "fix" finding exists
(or any finding with --strict), 2 on bad input.

Skips YAML frontmatter (`effort_estimate:` is the plugin's own metrics field), fenced code
and inline code. English patterns only; a vault that writes in another language adds its
own terms with --pattern. Writes nothing. Standard library only.
"""
import argparse
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

NUM = r"\d+(?:[.,]\d+)?"
ROLE = r"(?:developers?|engineers?|testers?|designers?|analysts?|architects?|QA|devs?|team members?|contractors?)"
MONEY = r"(?:USD|EUR|GBP|UAH|PLN|CHF|[$€£₴])"

# (category, regex, level)
PATTERNS = [
    ("effort", rf"\b{NUM}\s*(?:person|man|staff|dev|developer|engineer|engineering)[- ]?(?:hours?|days?|weeks?|months?)\b", "fix"),
    ("effort", r"\b(?:person|man)[- ](?:hours?|days?|weeks?|months?)\b", "fix"),
    ("effort", rf"\b{NUM}\s*(?:MDs?|PDs?|FTEs?)\b|\bFTEs?\b", "fix"),
    ("effort", rf"\b{NUM}\s*(?:hours|hrs)\s+(?:of\s+)?(?:effort|work|development|analysis|testing)\b", "fix"),
    ("effort", r"\beffort estimate\b|\bestimated effort\b|\blevel of effort\b", "fix"),
    ("team", rf"\bteam of {NUM}\b|\b{NUM}\s+(?:full[- ]time |part[- ]time |senior |junior |middle )?{ROLE}\b", "fix"),
    ("team", rf"\bhead[- ]?count\b|\b{NUM}\s?%\s+(?:allocation|allocated|of an? FTE|capacity)\b", "fix"),
    ("hiring", rf"\b(?:hire|hiring|recruit\w*|onboard\w*|staffing)\s+(?:of\s+)?(?:a |an |the |another |additional |new |more |second |third )*{ROLE}\b", "fix"),
    ("hiring", rf"\b(?:once|when|after|until)\s+(?:a |an |the |another |new |second |third )*{ROLE}\s+(?:joins?|is hired|starts?|is available|becomes available)\b", "fix"),
    ("rate", rf"\b(?:hourly|daily|day|blended|monthly) rates?\b|\brate card\b|\bper (?:person[- ]day|man[- ]day|hour of work)\b", "fix"),
    ("rate", rf"{MONEY}\s?{NUM}\s*(?:/|per)\s*(?:h|hr|hour|day|month)\b|\b{NUM}\s?{MONEY}\s*(?:/|per)\s*(?:h|hr|hour|day|month)\b", "fix"),
    ("money", rf"{MONEY}\s?\d[\d,. ]*\d(?:\s?[kKmM]\b)?|\b\d[\d,. ]*\d\s?{MONEY}(?![A-Za-z])", "review"),
    ("money", r"\b(?:budget|invoice|invoicing|payment milestone|discount|contract value|fixed price|time and materials)\b", "review"),
]
COMPILED = [(c, re.compile(p, re.I), l) for c, p, l in PATTERNS]


def check_file(path, allow, extra):
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (UnicodeDecodeError, OSError) as e:
        return [(path, 0, "review", "unreadable", str(e))]
    findings = []
    in_fm = bool(lines) and lines[0].strip() == "---"
    in_code = False
    for i, raw in enumerate(lines, 1):
        if in_fm:
            in_fm = not (i > 1 and raw.strip() == "---")
            continue
        if raw.lstrip().startswith(("```", "~~~")):
            in_code = not in_code
            continue
        if in_code:
            continue
        line = re.sub(r"`[^`]*`", "", raw)
        spans = []
        for cat, rx, level in COMPILED + extra:
            for m in rx.finditer(line):
                text = m.group(0).strip()
                if any(a.search(text) or a.search(line) for a in allow):
                    continue
                if any(s <= m.start() < e for s, e in spans):  # one finding per place
                    continue
                spans.append(m.span())
                findings.append((path, i, level, cat, text))
    return findings


def iter_files(paths):
    for p in paths:
        p = Path(p)
        if p.is_dir():
            yield from sorted(x for x in p.rglob("*.md") if ".raw" not in x.parts)
        elif p.suffix.lower() == ".md" and p.is_file():
            yield p
        else:
            print(f"commercial_check: not a Markdown file or a folder: {p}", file=sys.stderr)
            sys.exit(2)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+", help="pages or folders to check")
    ap.add_argument("--strict", action="store_true", help="exit 1 on review findings too")
    ap.add_argument("--fix-only", action="store_true", help="print only 'fix' findings")
    ap.add_argument("--allow", action="append", default=[], metavar="REGEX",
                    help="waive findings whose match or line matches (repeatable)")
    ap.add_argument("--pattern", action="append", default=[], metavar="REGEX",
                    help="an extra 'fix' pattern, for a vault's own language or terms (repeatable)")
    args = ap.parse_args()
    try:
        allow = [re.compile(a, re.I) for a in args.allow]
        extra = [("custom", re.compile(p, re.I), "fix") for p in args.pattern]
    except re.error as e:
        print(f"commercial_check: bad regex: {e}", file=sys.stderr)
        return 2

    total = {"fix": 0, "review": 0}
    for f in iter_files(args.paths):
        for path, line, level, cat, text in check_file(f, allow, extra):
            total[level] += 1
            if not (args.fix_only and level != "fix"):
                print(f"{path}:{line}: [{level}] {cat}: {text}")
    print(f"\n{total['fix']} to fix, {total['review']} to review.")
    return 1 if total["fix"] or (args.strict and total["review"]) else 0


if __name__ == "__main__":
    sys.exit(main())
