"""Reading and rewriting the wiki's Markdown pages: frontmatter, requirement sections, deltas.

A capability page holds its requirements as `### <ID> <title>` sections under `## Requirements`.
A story page holds what it changes about them under `## Requirement changes`.
"""
import hashlib
import re

ID_TEXT = r"[A-Z][A-Z0-9]*-\d+(?:-\d+)*"
ID = re.compile(rf"^{ID_TEXT}$")
REQ_ID = re.compile(r"^(?:FR|NFR|SR|BR)-\d+$")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
META = re.compile(r"^-\s+(status|since):\s*(.*?)\s*$")
DELTA = re.compile(rf"^(ADDED|MODIFIED|REMOVED|IMPLEMENTED)\s+({ID_TEXT})(?:\s+(.*?))?\s+in\s+\[\[([^\]|#]+)\]\]$")
BASE = re.compile(r"^base:\s*([0-9a-f]+)\s*$")
FENCE = ("```", "~~~")


# --- frontmatter ---------------------------------------------------------------------------

def _scalar(text):
    text = text.strip()
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "\"'":
        return text[1:-1]
    cut = re.search(r"\s+#", text)  # a trailing comment
    if cut:
        text = text[:cut.start()].strip()
    if text in ("true", "false"):
        return text == "true"
    return text or None


def frontmatter(text):
    """The page's frontmatter as a dict: the YAML the pages use (scalars, `[a, b]`, `- item` lists)."""
    lines = text.split("\n")
    data = {}
    if not lines or lines[0].strip() != "---":
        return data
    key = None
    for line in lines[1:]:
        if line.strip() == "---":
            break
        item = re.match(r"^\s+-\s+(.*)$", line)
        if item and key:
            if not isinstance(data.get(key), list):
                data[key] = []
            data[key].append(_scalar(item.group(1)))
            continue
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if not m:
            continue
        key, raw = m.group(1), m.group(2).strip()
        if raw.startswith("[") and raw.endswith("]"):
            data[key] = [_scalar(x) for x in raw[1:-1].split(",") if x.strip()]
        else:
            data[key] = _scalar(raw)
    return data


def body_start(lines):
    """Index of the first line after the frontmatter."""
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return i + 1
    return 0


def set_frontmatter(text, key, value):
    """The page with `key: value` in its frontmatter, replacing the key's line when it is there."""
    lines = text.split("\n")
    end = body_start(lines)
    if end == 0:
        return f"---\n{key}: {value}\n---\n\n" + text
    for i in range(1, end - 1):
        if re.match(rf"^{re.escape(key)}:", lines[i]):
            lines[i] = f"{key}: {value}"
            return "\n".join(lines)
    lines.insert(end - 1, f"{key}: {value}")
    return "\n".join(lines)


def headings(lines):
    """(index, level, text) for every heading outside the frontmatter and fenced code."""
    out, in_code = [], False
    for i in range(body_start(lines), len(lines)):
        if lines[i].lstrip().startswith(FENCE):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = HEADING.match(lines[i])
        if m:
            out.append((i, len(m.group(1)), m.group(2)))
    return out


def title(text):
    """The page's first level-1 heading, or None."""
    for _, level, heading in headings(text.split("\n")):
        if level == 1:
            return heading
    return None


def section(lines, name, level=2):
    """(start, end) line indexes of the section under the heading `name`: start is the heading,
    end is the next heading of the same or a higher level. None when the heading is absent."""
    heads = headings(lines)
    for n, (i, lvl, text) in enumerate(heads):
        if lvl == level and text == name:
            for j, lvl2, _ in heads[n + 1:]:
                if lvl2 <= level:
                    return i, j
            return i, len(lines)
    return None


def set_section_line(text, name, prefix, line):
    """The page with `line` as the one line of section `name` that starts with `prefix`."""
    lines = text.split("\n")
    span = section(lines, name)
    if span is None:
        while lines and not lines[-1].strip():
            lines.pop()
        return "\n".join(lines + ["", f"## {name}", "", line, ""])
    start, end = span
    for i in range(start + 1, end):
        if lines[i].startswith(prefix):
            lines[i] = line
            return "\n".join(lines)
    last = end
    while last > start + 1 and not lines[last - 1].strip():
        last -= 1
    add = [line] if last > start + 1 and lines[last - 1].lstrip().startswith("- ") else ["", line]
    if last == start + 1:
        add = ["", line]
    lines[last:last] = add
    if last + len(add) == len(lines) or lines[last + len(add)].strip():
        lines.insert(last + len(add), "")
    return "\n".join(lines)


# --- requirements --------------------------------------------------------------------------

def normalise(content):
    """Requirement text as the hash sees it: no status or since lines, no trailing spaces,
    no blank lines at the ends, never two blank lines in a row."""
    out = []
    for line in content:
        line = line.rstrip()
        if META.match(line):
            continue
        if not line and (not out or not out[-1]):
            continue
        out.append(line)
    while out and not out[-1]:
        out.pop()
    return out


def text_hash(req_title, content):
    """The short hash a delta records as its base: the requirement's title and text."""
    body = "\n".join([req_title.strip()] + normalise(content))
    return hashlib.sha256(body.encode("utf-8")).hexdigest()[:6]


class Requirement:
    def __init__(self, rid, req_title, start, end, block):
        self.id, self.title, self.start, self.end = rid, req_title, start, end
        self.heading = f"{rid} {req_title}"
        self.content = normalise(block)
        meta = dict(m.groups() for m in map(META.match, block) if m)
        self.status, self.since = meta.get("status"), meta.get("since")
        self.hash = text_hash(req_title, block)


def requirements(lines):
    """(requirements, problems) of a capability page."""
    span = section(lines, "Requirements")
    if span is None:
        return [], ["no `## Requirements` section"]
    start, end = span
    heads = [(i, lvl, text) for i, lvl, text in headings(lines) if start < i < end and lvl == 3]
    found, problems = [], []
    for n, (i, _, text) in enumerate(heads):
        stop = heads[n + 1][0] if n + 1 < len(heads) else end
        rid, _, rest = text.partition(" ")
        if not REQ_ID.match(rid) or not rest.strip():
            problems.append(f"line {i + 1}: `### {text}` is not `### <ID> <title>` with an FR, NFR, SR or BR id")
            continue
        found.append(Requirement(rid, rest.strip(), i, stop, lines[i + 1:stop]))
    return found, problems


def render(rid, req_title, content, status, since):
    """A requirement section: the statement, the status and since lines, then the scenarios."""
    content = normalise(content)
    cut = next((i for i, line in enumerate(content) if line.startswith("#### ")), len(content))
    statement = normalise(content[:cut])
    out = [f"### {rid} {req_title}", ""] + statement + [""] if statement else [f"### {rid} {req_title}", ""]
    out += [f"- status: {status}", f"- since: {since}", ""]
    if content[cut:]:
        out += content[cut:] + [""]
    return out


# --- deltas --------------------------------------------------------------------------------

class Change:
    def __init__(self, op, rid, req_title, capability, line, block):
        self.op, self.id, self.title, self.capability, self.line = op, rid, req_title, capability, line
        self.heading = f"{op} {rid}" + (f" {req_title}" if req_title else "") + f" in [[{capability}]]"
        self.base = None
        body = list(block)
        for i, text in enumerate(body):
            if text.strip():
                m = BASE.match(text.strip())
                if m:
                    self.base = m.group(1)
                    body = body[i + 1:]
                break
        self.content = normalise(body)


def changes(lines):
    """(changes, problems) of a story page's `## Requirement changes` section."""
    span = section(lines, "Requirement changes")
    if span is None:
        return [], []
    start, end = span
    heads = [(i, text) for i, lvl, text in headings(lines) if start < i < end and lvl == 3]
    found, problems = [], []
    for n, (i, text) in enumerate(heads):
        stop = heads[n + 1][0] if n + 1 < len(heads) else end
        m = DELTA.match(text)
        if not m:
            problems.append(f"line {i + 1}: `### {text}` is not `### ADDED|MODIFIED|REMOVED|IMPLEMENTED <ID> [<title>] in [[<capability>]]`")
            continue
        op, rid, req_title, capability = m.groups()
        found.append(Change(op, rid, (req_title or "").strip(), capability.strip(), i + 1, lines[i + 1:stop]))
    return found, problems


# --- terms ---------------------------------------------------------------------------------

TERM = re.compile(r"^\s*[-*]\s+(?:\*\*(?P<bold>[^*]+?)\*\*|(?P<plain>[^:|*`\[]+?))\s*:\s+(?P<text>\S.*?)\s*$")


def terms(lines):
    """A domain page's terms: (term, definition, line number) for every `- **Term**: definition`
    line of its `## Terms` section, and what is wrong with the lines that do not parse."""
    span = section(lines, "Terms")
    found, bad = [], []
    for n in range(span[0] + 1, span[1]) if span else ():
        line = lines[n]
        if not line.strip() or line.lstrip().startswith(("<!--", "#")):
            continue
        m = TERM.match(line)
        if m:
            found.append(((m.group("bold") or m.group("plain")).strip(), m.group("text"), n + 1))
        elif line.lstrip().startswith(("-", "*")):
            bad.append(f"line {n + 1}: a term is written `- **Term**: its definition`")
    return found, bad


def translations(lines):
    """{term: {language: word}} from the table of a domain page's `## Terms in translation` section.
    The first column is the term; each other column is headed by a language."""
    span = section(lines, "Terms in translation")
    rows = []
    for n in range(span[0] + 1, span[1]) if span else ():
        line = lines[n].strip()
        if line.startswith("|") and not re.match(r"^\|[\s:|-]+\|?$", line):
            rows.append([cell.strip() for cell in line.strip("|").split("|")])
    out = {}
    for row in rows[1:]:
        words = {lang: word for lang, word in zip(rows[0][1:], row[1:]) if lang and word}
        if row and row[0] and words:
            out[row[0]] = words
    return out
