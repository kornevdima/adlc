"""A small JSON Schema validator: the subset the shipped schemas use, nothing more.

Supported keywords: type, enum, const, required, properties, patternProperties,
additionalProperties, items, minItems, maxItems, minLength, pattern, minimum, maximum,
format (date, date-time), $ref (to #/$defs/<name>), allOf, anyOf, if / then / else.
A keyword outside this list is an error in the schema, so a schema cannot ask for a check
that is silently not made.
"""
import datetime
import json
import os
import re

SCHEMA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "schemas")
NAMES = ("profile", "readiness", "run", "fact", "index", "workflow", "workflow-override", "manifest")

KNOWN = {
    "$schema", "$id", "$defs", "$ref", "title", "description", "type", "enum", "const", "required",
    "properties", "patternProperties", "additionalProperties", "items", "minItems", "maxItems",
    "minLength", "pattern", "minimum", "maximum", "format", "allOf", "anyOf", "if", "then", "else",
}
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
DATE_TIME = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?Z$")
_cache = {}


def load(name):
    """The shipped schema called `name` (one of NAMES)."""
    if name not in NAMES:
        raise ValueError(f"no schema named {name!r}")
    if name not in _cache:
        with open(os.path.join(SCHEMA_DIR, f"{name}.schema.json"), encoding="utf-8") as f:
            _cache[name] = json.load(f)
    return _cache[name]


def _is_type(value, name):
    if name == "object":
        return isinstance(value, dict)
    if name == "array":
        return isinstance(value, list)
    if name == "string":
        return isinstance(value, str)
    if name == "boolean":
        return isinstance(value, bool)
    if name == "null":
        return value is None
    if name == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if name == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    raise ValueError(f"unknown type {name!r} in schema")


def _format_ok(value, fmt):
    if fmt == "date":
        if not DATE.match(value):
            return False
        try:
            datetime.date.fromisoformat(value)
        except ValueError:
            return False
        return True
    if fmt == "date-time":
        if not DATE_TIME.match(value):
            return False
        try:
            datetime.date.fromisoformat(value[:10])
        except ValueError:
            return False
        return True
    raise ValueError(f"unknown format {fmt!r} in schema")


def _resolve(ref, root):
    if not ref.startswith("#/$defs/"):
        raise ValueError(f"unsupported $ref {ref!r}")
    return root["$defs"][ref[len("#/$defs/"):]]


def _type_fits(value, schema, root):
    if "$ref" in schema:
        schema = _resolve(schema["$ref"], root)
    if "type" not in schema:
        return True
    types = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
    return any(_is_type(value, t) for t in types)


def validate(value, schema, root=None, path=""):
    """Errors as a list of (path, message); empty when the value fits the schema.

    `path` is dotted (`services.web.gates.unit`), with `[n]` for a list item.
    """
    root = schema if root is None else root
    unknown = set(schema) - KNOWN
    if unknown:
        raise ValueError(f"schema keyword not supported: {', '.join(sorted(unknown))}")
    if "$ref" in schema:
        return validate(value, _resolve(schema["$ref"], root), root, path)
    errors = []
    here = path or "(root)"

    if "type" in schema:
        types = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        if not any(_is_type(value, t) for t in types):
            return [(here, f"must be {' or '.join(types)}")]
    if "const" in schema and value != schema["const"]:
        errors.append((here, f"must be {json.dumps(schema['const'])}"))
    if "enum" in schema and value not in schema["enum"]:
        errors.append((here, "must be one of " + ", ".join(json.dumps(v) for v in schema["enum"])))

    if isinstance(value, str):
        if "minLength" in schema and len(value) < schema["minLength"]:
            errors.append((here, "must not be empty" if schema["minLength"] == 1
                           else f"must have at least {schema['minLength']} characters"))
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errors.append((here, f"must match {schema['pattern']}"))
        if "format" in schema and not _format_ok(value, schema["format"]):
            errors.append((here, f"must be a {schema['format']}"))

    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append((here, f"must be at least {schema['minimum']}"))
        if "maximum" in schema and value > schema["maximum"]:
            errors.append((here, f"must be at most {schema['maximum']}"))

    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            errors.append((here, f"must have at least {schema['minItems']} item(s)"))
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            errors.append((here, f"must have at most {schema['maxItems']} item(s)"))
        if "items" in schema:
            for i, item in enumerate(value):
                errors += validate(item, schema["items"], root, f"{path}[{i}]")

    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                errors.append((f"{path}.{key}" if path else key, "is required"))
        props = schema.get("properties", {})
        patterns = schema.get("patternProperties", {})
        extra = schema.get("additionalProperties", True)
        for key, item in value.items():
            sub = f"{path}.{key}" if path else key
            matched = False
            if key in props:
                matched = True
                errors += validate(item, props[key], root, sub)
            for pattern, pschema in patterns.items():
                if re.search(pattern, key):
                    matched = True
                    errors += validate(item, pschema, root, sub)
            if matched:
                continue
            if extra is False:
                errors.append((sub, "is not a known field"))
            elif isinstance(extra, dict):
                errors += validate(item, extra, root, sub)

    for sub in schema.get("allOf", []):
        errors += validate(value, sub, root, path)
    if "anyOf" in schema:
        tries = [validate(value, sub, root, path) for sub in schema["anyOf"]]
        if all(tries):
            # Report the branch whose type the value has: "must be a date", not "must be null".
            typed = [t for t, sub in zip(tries, schema["anyOf"]) if _type_fits(value, sub, root)]
            errors += min(typed or tries, key=len)
    if "if" in schema:
        branch = "then" if not validate(value, schema["if"], root, path) else "else"
        if branch in schema:
            errors += validate(value, schema[branch], root, path)
    return errors


def check(value, name):
    """Validate against the shipped schema called `name`."""
    return validate(value, load(name))
