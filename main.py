#!/usr/bin/env python3
"""make.fun bounty entry: a 2 AM refrigerator complaint."""
import os
import stat

LINE = "It's 2 AM and I know who ate the last slice. I've known for six years. Still deciding what to do with it."

assert 1 <= len(LINE) <= 139, f"LINE length {len(LINE)} out of bounds"


def write_entry(line: str) -> str:
    data = line.encode("utf-8")
    candidates = ["/output/entry.txt", "./output/entry.txt"]
    last_err = None
    for path in candidates:
        directory = os.path.dirname(path) or "."
        try:
            os.makedirs(directory, exist_ok=True)
            with open(path, "wb") as f:
                f.write(data)
            os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0o644
            return path
        except OSError as exc:
            last_err = exc
            continue
    raise RuntimeError(f"Could not write entry file: {last_err}")


if __name__ == "__main__":
    path = write_entry(LINE)
    print(f"Wrote {len(LINE)} chars to {path}")
