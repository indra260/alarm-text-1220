"""Entry program: emit the alarm clock's fifth-snooze text.

The joke is a fixed one-liner, so the program's whole job is to
write that exact line to /output/entry.txt, byte for byte, on
every run. Five snoozes in, the dog that has needed the door
since 7:10 has given up on the human and opened talks with the
rug instead; the clock merely reports the negotiation.
"""

import os

TEXT = (
    "Snooze five. The dog has been holding it since 7:10 and is "
    "now negotiating directly with the rug."
)

# The gate accepts 1-139 UTF-8 characters; this line is 97.
assert 1 <= len(TEXT) <= 139 and "\n" not in TEXT


def write_entry() -> str:
    """Write TEXT plus a trailing newline; return the path used."""
    for folder in ("/output", "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(TEXT + "\n")
            return path
        except OSError:
            continue
    raise OSError("no writable output folder")


if __name__ == "__main__":
    write_entry()
