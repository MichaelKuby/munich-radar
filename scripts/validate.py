#!/usr/bin/env python3
"""Validate munich-events.json against the widget's schema. Exit 1 on errors."""
import json
import sys
from datetime import datetime

LISTS = {"weekend": 12, "ahead": 6, "farAhead": 5}
REQUIRED = ["name", "when", "where", "hook", "free", "url", "details"]
OPTIONAL = ["price", "address"]


def main(path):
    errors, warnings = [], []
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:  # invalid JSON or missing file
        print(f"ERROR: cannot parse {path}: {e}")
        return 1

    try:
        datetime.fromisoformat(data.get("updated", ""))
    except (TypeError, ValueError):
        errors.append("'updated' must be an ISO 8601 timestamp with offset")

    for key, cap in LISTS.items():
        items = data.get(key)
        if not isinstance(items, list):
            errors.append(f"'{key}' must be a list")
            continue
        if len(items) > cap:
            warnings.append(f"'{key}' has {len(items)} items (guideline max {cap})")
        for i, ev in enumerate(items):
            where = f"{key}[{i}]"
            if not isinstance(ev, dict):
                errors.append(f"{where} is not an object")
                continue
            for field in REQUIRED:
                if field not in ev:
                    errors.append(f"{where} missing '{field}'")
            for field in ev:
                if field not in REQUIRED + OPTIONAL:
                    errors.append(f"{where} has unknown field '{field}'")
            if "free" in ev and not isinstance(ev["free"], bool):
                errors.append(f"{where}.free must be true/false")
            if not str(ev.get("url", "")).startswith(("https://", "http://")):
                errors.append(f"{where}.url must be an http(s) URL")
            if len(ev.get("name", "")) > 30:
                warnings.append(f"{where}.name over 30 chars (widget truncates)")
            if len(ev.get("hook", "")) > 40:
                warnings.append(f"{where}.hook over 40 chars (widget truncates)")

    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    print("OK" if not errors else f"{len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "munich-events.json"))
