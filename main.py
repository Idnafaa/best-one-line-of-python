#!/usr/bin/env python3
"""Best One Line of Python — the Mandelbrot set in a single line.

Running this program writes one line of Python, as plain text, to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set).
The line itself, run under python3, renders the Mandelbrot set as
shaded ASCII art: a self-recursive lambda iterates z = z*z + c over
the complex plane, and each point's escape time picks a character
from a ten-step shading palette. No imports, no state, one line.
"""

import os
from pathlib import Path

# The entry: one physical line of Python, 199 characters, exactly as
# tested. It is stored in a raw triple-quoted string so the backslash
# in '\n' and every other byte survive untouched.
LINE = r"""print('\n'.join(''.join(' .:-=+*#%@'[min(9,(lambda f,c:f(f,0j,c,0))(lambda s,z,c,i:i if abs(z)>2 or i==24 else s(s,z*z+c,c,i+1),complex(x/28-2.1,y/12-1))//2)] for x in range(72)) for y in range(25)))"""

MAX_CHARS = 500


def build_line() -> str:
    """Return the one-liner, checked against the competition gate."""
    line = LINE
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single physical line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, must be 1-{MAX_CHARS}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def output_path() -> Path:
    """Where the entry goes: $OUTPUT_DIR/entry.txt, default /output."""
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    text = build_line()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
