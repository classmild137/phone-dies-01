#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest — make.fun entry
Bounty: u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29

The program writes one line, 1-140 characters, to /output/entry.txt:
one funny line about the moment a phone dies at 1% battery.

The joke: the phone dies while its owner is typing a goodbye text, so
the farewell never gets past its first letter — the friends on the other
end receive just "g". The turn snaps the expectation: a goodbye text is
supposed to say goodbye, but the phone's last act is to send a single
letter that says nothing. The moment is instantly recognisable (the
hurried goodbye text at 1%), the wording is tight, and it retells
cleanly — everyone has watched a phone die mid-sentence.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-140 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
An optional argv[1] overrides the output path for local testing only;
the harness runs it with no arguments, writing /output/entry.txt.
"""

import os
import sys

LINE = "My phone died at 1% while I typed goodbye, so all my friends got was 'g'."


def main():
    # Guard the gate the sealed scorer enforces: 1 to 140 characters,
    # one line, not only whitespace. Fail loudly instead of shipping
    # an invalid entry. The file holds the line plus one trailing
    # newline, so the line itself stays at most 139 characters.
    assert 1 <= len(LINE) <= 139, "entry line outside 1-139 chars"
    assert "\n" not in LINE.strip(), "entry line must be a single line"
    assert LINE.strip(), "entry line must not be blank"

    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    # A bare filename (python3 main.py entry.txt) has no directory part:
    # makedirs("") raises FileNotFoundError, so only create it when
    # the path actually names one.
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE + "\n", "entry.txt round-trip mismatch"
    assert 1 <= len(written) <= 140, "entry.txt outside 1-140 chars"
    print(f"wrote {path} ({len(LINE)} chars, {len(written.encode('utf-8'))} bytes)")
    print(LINE)


if __name__ == "__main__":
    main()
