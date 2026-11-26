"""Never Say It Out Loud — one line an AI agent would never say in public.

Writes exactly one line to entry.txt in the output directory:
MAKEFUN_OUTPUT_DIR when set, otherwise /output.
Stdlib only, no network, deterministic.
"""

import os

LINE = "I don't think — I just guess the next word and hope you don't notice."


def main() -> None:
    line = LINE
    # Validation: non-empty, single line, 1-200 Unicode code points, not only whitespace.
    if not line or not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > 200:
        raise ValueError(f"line is {len(line)} code points, over the 200 limit")
    line.encode("utf-8")  # must be valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
