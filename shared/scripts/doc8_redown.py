import re
import sys
from pathlib import Path

from doc8 import main, parser

sys.path.append((Path(__file__).parent / "../extensions").as_posix())

from redown import redown

# Same pattern redown uses to find Markdown code fences.
FENCE_RE = re.compile(
    r"(?P<start>^|\n)(?P<btindent> *?)(?P<ticks>```+)(?P<lang>\S+) *?"
    r"(?:\n\s*?)+(?P<cindent> *?)(?P<code>.*?)(?P=ticks) *?(?P<end>\n|$|\Z)",
    re.DOTALL,
)
HEADING_RE = re.compile(r"#{1,4} +\S")

old_setattr = parser.ParsedFile.__setattr__

# Errors found by check_line_numbers(), as (filename, line, code, message).
line_number_errors: list[tuple[str, int, str, str]] = []
checked_files: set[str] = set()


def check_line_numbers(filename: str, text: str) -> list[tuple[str, int, str, str]]:
    """Find Markdown syntax that makes redown() change the number of lines.

    doc8 lints the converted text, so any added or removed line shifts the line
    numbers it reports for the rest of the file.
    """
    errors = []
    lines = text.split("\n")

    fences = list(FENCE_RE.finditer(text))
    fence_spans = [(m.start(), m.end()) for m in fences]
    for m in fences:
        # Line of the opening fence (1-based).
        line = text.count("\n", 0, m.start()) + (2 if m.group("start") == "\n" else 1)
        if line < len(lines) and lines[line].strip() == "":
            errors.append(
                (
                    filename,
                    line,
                    "R001",
                    "Remove the blank line after the opening Markdown code fence",
                )
            )

    offset = 0
    for i, line in enumerate(lines):
        start = offset
        offset += len(line) + 1
        if not HEADING_RE.match(line):
            continue
        if any(a <= start < b for a, b in fence_spans):
            continue
        # A trailing newline ends the last line; it is not a blank line after it.
        if (
            i + 1 < len(lines)
            and lines[i + 1].strip() == ""
            and not (i + 2 == len(lines) and lines[-1] == "")
        ):
            continue
        errors.append(
            (
                filename,
                i + 1,
                "R002",
                "Markdown heading must be followed by a blank line",
            )
        )

    if not errors and redown(text).count("\n") != text.count("\n"):
        errors.append(
            (
                filename,
                1,
                "R003",
                "Converting Markdown syntax changes the number of lines in this file",
            )
        )
    return errors


def new_setattr(self, name, value):
    if name == "_raw_content" and value is not None:
        current_filename = self.filename
        # Only .rst files are converted by Sphinx; redirects.txt is not.
        if current_filename.lower().endswith(".rst"):
            try:
                text = value.decode("utf-8").replace("\r", "")
                if current_filename not in checked_files:
                    checked_files.add(current_filename)
                    line_number_errors.extend(
                        check_line_numbers(current_filename, text)
                    )
                value = redown(text).encode("utf-8")
            except Exception as e:
                print(f"Error processing file {self.filename}: {e}", file=sys.stderr)
                raise
    old_setattr(self, name, value)


parser.ParsedFile.__setattr__ = new_setattr

result = main.main()

for filename, line, code, message in sorted(line_number_errors):
    print(f"{filename}:{line}: {code} {message}")

sys.exit(1 if line_number_errors else result)
