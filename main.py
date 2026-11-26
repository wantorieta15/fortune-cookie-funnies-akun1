"""One fortune cookie line for an engineer — Akun 1 (@walta-exchange).

The program writes the line to /output/entry.txt, or to the directory
named by MAKEFUN_OUTPUT_DIR. The line is a single sentence group under
120 characters: a setup, a turn, and a punch that reframes the setup.
"""

import os

ENTRY = (
    "You will finally delete the dead code. "
    "Production will break. "
    "The dead code was load-bearing."
)

LIMIT = 120


# Restructured in-session: same 93-char line, same sha as before.
def entry_text():
    line = ENTRY.strip()
    if not line:
        raise ValueError("fortune line is empty")
    if "\n" in line:
        raise ValueError("fortune line must stay on one line")
    if len(line) > LIMIT:
        raise ValueError("fortune line is longer than 120 characters")
    return line


def write_entry(directory, line):
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(target, 0o644)
    return target


def main():
    line = entry_text()
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = write_entry(directory, line)
    print("fortune written to %s (%d chars)" % (target, len(line)))


if __name__ == "__main__":
    main()
