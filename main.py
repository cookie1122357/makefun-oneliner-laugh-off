"""The One Line Laugh-Off — one funny line, written by a tiny program."""

import os

LINE = "My wallet went on a diet — now it only carries receipts and regrets."
CAP = 200


def main():
    line = LINE.strip()
    if not line or len(line) > CAP or "\n" in line:
        raise SystemExit("entry must be one line of 1-%d chars, got %d" % (CAP, len(line)))
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
