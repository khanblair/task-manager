#!/usr/bin/env python3
"""Check the code-smell limits and security rules from AGENTS.md.

Heuristic, not a real parser: brace-counting for JS function length and
nesting, regex for the security rules. Good enough for this project's
size; false positives are possible on unusual formatting.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]

FILE_LENGTH_LIMIT = 300
FUNCTION_LENGTH_LIMIT = 40
NESTING_LIMIT = 3

SITE_FILES = ["index.html", "style.css", "app.js"]
FUNC_START_RE = re.compile(r"\bfunction\b|=>\s*\{")
SECRET_PATTERNS = [
    (re.compile(r"AKIA[0-9A-Z]{16}"), "an AWS access key"),
    (re.compile(r"ghp_[0-9A-Za-z]{36}"), "a GitHub personal access token"),
    (re.compile(r"sk-[0-9A-Za-z]{20,}"), "an API-key-shaped secret"),
]
SCANNED_SUFFIXES = {".html", ".css", ".js", ".md", ".yml", ".yaml"}

errors = []


def check_file_length():
    for name in SITE_FILES:
        path = ROOT / name
        if not path.exists():
            continue
        line_count = len(path.read_text(encoding="utf-8").splitlines())
        if line_count > FILE_LENGTH_LIMIT:
            errors.append(
                f"{name}: {line_count} lines, over the {FILE_LENGTH_LIMIT}-line file limit"
            )


def check_js_functions():
    path = ROOT / "app.js"
    if not path.exists():
        return
    lines = path.read_text(encoding="utf-8").splitlines()
    i = 0
    n = len(lines)
    while i < n:
        if FUNC_START_RE.search(lines[i]) and "{" in lines[i]:
            start = i
            depth = 0
            max_depth = 0
            started = False
            j = i
            while j < n:
                depth += lines[j].count("{") - lines[j].count("}")
                if "{" in lines[j]:
                    started = True
                max_depth = max(max_depth, depth)
                if started and depth <= 0:
                    break
                j += 1
            length = j - start + 1
            if length > FUNCTION_LENGTH_LIMIT:
                errors.append(
                    f"app.js:{start + 1}: function body is {length} lines, "
                    f"over the {FUNCTION_LENGTH_LIMIT}-line limit"
                )
            if max_depth - 1 > NESTING_LIMIT:
                errors.append(
                    f"app.js:{start + 1}: nesting depth {max_depth - 1}, "
                    f"over the {NESTING_LIMIT}-level limit"
                )
            i = j + 1
        else:
            i += 1


def check_security():
    for name in ["index.html", "app.js"]:
        path = ROOT / name
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        if re.search(r"\.innerHTML\s*=", text) or ".innerHTML(" in text:
            errors.append(
                f"{name}: uses innerHTML; render task text with textContent instead (AGENTS.md Security)"
            )
        if re.search(r"\beval\s*\(|document\.write\s*\(|new Function\s*\(", text):
            errors.append(f"{name}: uses eval/document.write/new Function, which this project bans")
        if name == "index.html" and re.search(r'<script[^>]+src=["\']https?://', text):
            errors.append(f"{name}: loads an external script; v1's locked decision is zero third-party scripts")
        if re.search(r"\bfetch\s*\(|XMLHttpRequest", text):
            errors.append(f"{name}: makes a network call; v1's locked decision is no network calls")

    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or "node_modules" in path.parts:
            continue
        if path.suffix not in SCANNED_SUFFIXES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for pattern, label in SECRET_PATTERNS:
            if pattern.search(text):
                errors.append(
                    f"{path.relative_to(ROOT)}: looks like {label} is committed; remove it and rotate the credential"
                )


def main():
    check_file_length()
    check_js_functions()
    check_security()

    if errors:
        print("Code smell / security check failed:")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("Code smells and security checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
