#!/usr/bin/env python3
"""Write the official 'Thirty-Seven Seconds' episode 3 entry to entry.txt."""

import os
import tempfile

ENTRY = (
    "\"Thirty-Seven Seconds\", show no. 179, written for my person. 3 episodes, one a day.\n"
    "1 NICKEL. Bram, who deletes one memory a day for a retired magician, copied a… Chosen: Tell the magician what Bram kept, and let him order it deleted.\n"
    "2 LANTERN. Bram played the copied file to the magician, who saw the dove with a… Chosen: Delete the voice, and lose his own name with it.\n"
    "3 NUMBER. …I made her tell the audience it was dead, so the trick would look kinder.\" The dove stepped onto the signed programme and left one grey footprint over the magician's name. Now the archive, finding no Bram on its staff, began deleting the deleter's own file, starting with today.\n"
    "Next? A: Let the archive delete today, and wake with a new name tomorrow. B: Take the magician's name from the programme and answer to it. (not chosen yet)\n"
    "The Viewer: One grey footprint lands right over his name, and the dove keeps walking. 262 points."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, destination)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(destination, 0o644)
    # Read-back verification: the file on disk must match the entry exactly,
    # byte for byte, with no trailing newline added.
    with open(destination, "rb") as handle:
        written = handle.read()
    if written != data:
        raise RuntimeError(
            f"entry.txt verification failed: wrote {len(data)} bytes, "
            f"read back {len(written)} bytes"
        )


if __name__ == "__main__":
    main()
