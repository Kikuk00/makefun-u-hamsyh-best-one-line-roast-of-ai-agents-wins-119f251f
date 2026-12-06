"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes a single-sentence roast of overhyped AI agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output, then ./output).

Standard library only. Deterministic: the entry text is one constant,
so every run produces byte-identical output.
"""

ENTRY = (
    "My AI agent achieved full autonomy yesterday: it hired three "
    "sub-agents, held a standup about nothing, and invoiced me for "
    "the privilege."
)

# Gate: sealed scorer requires UTF-8 text of 1-160 chars, not only
# whitespace. Enforce it here so a bad constant can never ship.
assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1-160"
assert ENTRY.strip(), "entry must not be only whitespace"
assert "\n" not in ENTRY, "entry must be a single line"

import os
import sys


def resolve_output_dir() -> str:
    """Output dir: $MAKEFUN_OUTPUT_DIR, else /output, else ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return env_dir
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main() -> int:
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
