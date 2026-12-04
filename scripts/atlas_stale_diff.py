"""Fail only for atlas pages that a pull request makes stale.

``atlas_stale_diff.py HEAD_OUTPUT BASE_OUTPUT`` reads the text that
``gen_language_atlas.py --check`` printed on the head and on the base. It exits
1 when a page is stale on the head and fresh on the base. A page that is stale
on both sides is a data release, and the dev regenerate job rewrites it.
"""
import sys


def stale_pages(output: str) -> set:
    for line in output.splitlines():
        if line.startswith("stale: "):
            return set(line[len("stale: "):].split(", "))
    return set()


def main(argv) -> int:
    with open(argv[1], encoding="utf-8") as fh:
        head = stale_pages(fh.read())
    with open(argv[2], encoding="utf-8") as fh:
        base = stale_pages(fh.read())
    caused = sorted(head - base)
    if caused:
        print("This pull request makes these atlas pages stale: "
              + ", ".join(caused)
              + "\nRun: PYTHONPATH=$PWD python scripts/gen_language_atlas.py --write")
        return 1
    if head:
        print("::notice::Atlas pages stale on the base too: "
              + ", ".join(sorted(head))
              + ". The regenerate job on dev rewrites them.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
