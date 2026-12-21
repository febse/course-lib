"""Remove `file = {...}` fields (local paths written by Zotero) from .bib files in place."""
import re
import sys

FILE_FIELD = re.compile(r"^\s*file\s*=\s*", re.IGNORECASE)


def field_end(lines, start):
    """Index of the last line of the field that begins on lines[start]."""
    depth = 0
    in_quotes = False
    for index in range(start, len(lines)):
        text = lines[index] if index > start else FILE_FIELD.sub("", lines[index], count=1)
        for char in text:
            if char == '"' and depth == 0:
                in_quotes = not in_quotes
            elif char == "{" and not in_quotes:
                depth += 1
            elif char == "}" and not in_quotes:
                depth -= 1
        if depth <= 0 and not in_quotes:
            return index
    return len(lines) - 1


def strip(text):
    lines = text.splitlines(keepends=True)
    kept = []
    index = 0
    while index < len(lines):
        if FILE_FIELD.match(lines[index]):
            index = field_end(lines, index) + 1
        else:
            kept.append(lines[index])
            index += 1
    return "".join(kept)


def main(paths):
    for path in paths:
        with open(path, encoding="utf-8") as handle:
            original = handle.read()
        result = strip(original)
        if result != original:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(result)
            print(f"stripped file fields from {path}")


def cli():
    main(sys.argv[1:])


if __name__ == "__main__":
    cli()
