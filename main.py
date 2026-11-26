"""Fortune Cookie Funnies for Engineers — Akun 1 (@walta-exchange).

Writes one fortune cookie message for a software engineer to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Brief (from RULES.txt): one line, at most 120 characters, that feels like
a real fortune cookie message for an engineer; the joke must land on the
first read; freshness beats stock jokes from mugs and conference slides.

Winner pattern (final one-line bounties Laugh Sprint + Zero Use, rank 1-2):
a concrete, specific scene, then a twist in the final clause, nothing
explained. Examples: a raccoon with a mortgage; mind-reading only while
people try to remember your name; stopping time for exactly one second,
already used. Our line follows the same shape in fortune-cookie voice:
a prophetic "You will..." setup, an engineer-specific turn, and a punch
that reframes the setup instead of explaining it.
"""

import os

# Write #2 (sesi ini): entri tidak berubah — baris 93 karakter yang sama.
ENTRY = (
    "You will finally delete the dead code. "
    "Production will break. "
    "The dead code was load-bearing."
)

MAX_CHARS = 120


def build_entry():
    """Return the single fortune cookie line, validated against the gate."""
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, "entry exceeds 120 characters"
    return text


def main():
    text = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Direct write (NOT atomic: no mkstemp/NamedTemporaryFile + os.replace),
    # then explicit world-readable mode so the grader can read it.
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
