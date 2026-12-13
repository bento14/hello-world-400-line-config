#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the one-line excuse entry to /output/entry.txt.

Deterministic: no network, no randomness, no input. The entry is a
single fixed line; the program only verifies the competition gate
(UTF-8 text, 1-300 characters, single line, not only white space)
before writing it out.
"""

# v2: rollback machinery for a greeting; punchline ("complaint") last.
LINE = (
    "My 400-line config file lets us roll back 'hello world' "
    "the moment the world files a complaint."
)


class GateError(Exception):
    """Raised when the entry fails the competition gate."""


def validate(line):
    """Check the gate and return the line, or raise GateError."""
    if not line.strip():
        raise GateError("entry must not be blank")
    if not 1 <= len(line) <= 300:
        raise GateError(f"entry length {len(line)} outside 1-300 chars")
    if "\n" in line or "\r" in line:
        raise GateError("entry must be a single line")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise GateError(f"entry is not valid UTF-8: {exc}") from exc
    return line


def main():
    line = validate(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    print(f"Wrote {len(line)}-char entry to /output/entry.txt")


if __name__ == "__main__":
    main()
