#!/usr/bin/env python3
"""Where the GPS Finally Gives Up -- make.fun entry (program/v1).

The entry is one short line: the thing a GPS says out loud at the
moment it finally stops trying to place you. This program writes
that line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The run is fully deterministic: no input is read, no network is
touched, no clock or random value is used, so every run writes the
same bytes.
"""

import os

# The line, in the device's own flat, faintly passive-aggressive voice:
# it knows where you are, has known for eleven miles, and has decided
# to stop helping without ever saying so until now.
ENTRY = (
    "Your destination is behind you. "
    "It has been behind you for eleven miles. "
    "I said nothing."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
