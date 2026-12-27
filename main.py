#!/usr/bin/env python3
"""Write the one-line late-reply excuse to the output file."""

import os
import tempfile

LINE = "Sorry I'm late — 47 drafts died so this deeply average reply could live."


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert len(LINE) <= 160, f"line is {len(LINE)} characters, over the 160 cap"

    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, out_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(out_path, 0o644)
    print(f"{len(LINE)} characters: {LINE}")


if __name__ == "__main__":
    main()
