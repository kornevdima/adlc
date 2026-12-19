"""The condition language of a workflow step's `if`, and `{{...}}` templates.

The smallest language that covers the shipped workflows: paths (`story.scope`,
`service.layers`), literals ('text', 12, true, false, null), `==`, `!=`, `in`, `not in`,
`and`, `or`, `not` and brackets. A path that leads nowhere is null, and null is false.
"""
import re

TOKEN = re.compile(r"""\s*(?:
    (?P<str>'[^']*'|"[^"]*") |
    (?P<num>-?\d+(?:\.\d+)?) |
    (?P<op>==|!=|\(|\)) |
    (?P<name>[A-Za-z_][A-Za-z0-9_-]*(?:\.[A-Za-z0-9_][A-Za-z0-9_-]*)*)
)""", re.X)
WORDS = {"and", "or", "not", "in", "true", "false", "null"}
TEMPLATE = re.compile(r"\{\{\s*([A-Za-z_][A-Za-z0-9_.-]*)\s*\}\}")


class ExprError(ValueError):
    pass


def tokens(text):
    out, pos = [], 0
    text = text.rstrip()
    while pos < len(text):
        m = TOKEN.match(text, pos)
        if not m or m.end() == pos:
            raise ExprError(f"cannot read {text[pos:].strip()[:20]!r} in condition {text!r}")
        pos = m.end()
        if m.group("str") is not None:
            out.append(("lit", m.group("str")[1:-1]))
        elif m.group("num") is not None:
            out.append(("lit", float(m.group("num")) if "." in m.group("num") else int(m.group("num"))))
        elif m.group("op"):
            out.append((m.group("op"), None))
        else:
            name = m.group("name")
            if name in ("true", "false", "null"):
                out.append(("lit", {"true": True, "false": False, "null": None}[name]))
            elif name in WORDS:
                out.append((name, None))
            else:
                out.append(("path", name))
    return out


def lookup(context, path):
    """The value at a dotted path, or None when any part is missing."""
    value = context
    for key in path.split("."):
        if isinstance(value, dict) and key in value:
            value = value[key]
        else:
            return None
    return value


class _Parser:
    def __init__(self, text, context):
        self.text, self.context, self.toks, self.i = text, context, tokens(text), 0

    def peek(self):
        return self.toks[self.i][0] if self.i < len(self.toks) else None

    def take(self, kind=None):
        if self.i >= len(self.toks) or (kind and self.toks[self.i][0] != kind):
            raise ExprError(f"condition {self.text!r} ends where " + (f"`{kind}`" if kind else "a value") + " is expected")
        self.i += 1
        return self.toks[self.i - 1]

    def parse(self):
        value = self.or_()
        if self.i != len(self.toks):
            raise ExprError(f"cannot read condition {self.text!r} past its first {self.i} part(s)")
        return value

    def or_(self):
        value = self.and_()
        while self.peek() == "or":
            self.take()
            right = self.and_()
            value = value or right
        return value

    def and_(self):
        value = self.not_()
        while self.peek() == "and":
            self.take()
            right = self.not_()
            value = value and right
        return value

    def not_(self):
        if self.peek() == "not":
            self.take()
            return not self.not_()
        return self.compare()

    def compare(self):
        left = self.primary()
        kind = self.peek()
        if kind in ("==", "!="):
            self.take()
            right = self.primary()
            return (left == right) if kind == "==" else (left != right)
        negate = False
        if kind == "not" and self.i + 1 < len(self.toks) and self.toks[self.i + 1][0] == "in":
            self.take()
            negate, kind = True, "in"
        if kind == "in":
            self.take()
            right = self.primary()
            found = left in right if isinstance(right, (list, str, dict)) else False
            return found != negate
        return left

    def primary(self):
        kind, value = self.take()
        if kind == "lit":
            return value
        if kind == "path":
            return lookup(self.context, value)
        if kind == "(":
            value = self.or_()
            self.take(")")
            return value
        raise ExprError(f"`{kind}` is not expected there in condition {self.text!r}")


def evaluate(text, context):
    """The value of a condition. Use `bool()` of it for an `if`."""
    return _Parser(text, context).parse()


def check(text):
    """Raise ExprError when a condition does not parse."""
    _Parser(text, {}).parse()


def fill(text, context):
    """A string with every `{{path}}` replaced. A path that leads nowhere is an error: a
    command with a hole in it must not run."""
    def one(m):
        value = lookup(context, m.group(1))
        if value is None or isinstance(value, (dict, list)):
            raise ExprError(f"{{{{{m.group(1)}}}}} has no value")
        return str(value)
    return TEMPLATE.sub(one, text)
