#!/usr/bin/env python3
"""
JSON Schema Generator — Generate JSON Schema from sample data.
"""

import json
import sys
import argparse
from pathlib import Path


def infer_type(value):
    """Infer JSON Schema type from a value."""
    if value is None:
        return {"type": "null"}
    elif isinstance(value, bool):
        return {"type": "boolean"}
    elif isinstance(value, int):
        return {"type": "integer"}
    elif isinstance(value, float):
        return {"type": "number"}
    elif isinstance(value, str):
        schema = {"type": "string"}
        if len(value) > 0:
            schema["minLength"] = 1
        return schema
    elif isinstance(value, list):
        if len(value) > 0:
            return {"type": "array", "items": infer_type(value[0])}
        return {"type": "array"}
    elif isinstance(value, dict):
        return infer_object_schema(value)
    return {}


def infer_object_schema(obj):
    """Infer schema for an object."""
    properties = {}
    required = []

    for key, value in obj.items():
        properties[key] = infer_type(value)
        if value is not None:
            required.append(key)

    schema = {
        "type": "object",
        "properties": properties,
    }
    if required:
        schema["required"] = required
    return schema


def generate_schema(data):
    """Generate full JSON Schema from sample data."""
    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "title": "Generated Schema",
        "description": "Auto-generated from sample data",
    }

    if isinstance(data, list) and len(data) > 0:
        schema["type"] = "array"
        schema["items"] = infer_type(data[0])
    elif isinstance(data, dict):
        schema.update(infer_object_schema(data))
    else:
        schema.update(infer_type(data))

    return schema


def main():
    parser = argparse.ArgumentParser(description="Generate JSON Schema from sample data")
    parser.add_argument("input", help="Input JSON file")
    parser.add_argument("-o", "--output", help="Output schema file")
    parser.add_argument("--indent", type=int, default=2, help="JSON indent")
    args = parser.parse_args()

    with open(args.input, "r") as f:
        data = json.load(f)

    schema = generate_schema(data)
    output = json.dumps(schema, indent=args.indent)

    if args.output:
        Path(args.output).write_text(output)
        print(f"Schema saved: {args.output}")
    else:
        print(output)


if __name__ == "__main__":
    main()
