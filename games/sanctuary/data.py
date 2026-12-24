import sys
from pathlib import Path

root = Path(__file__).resolve().parent / ".local/doukutsu/data/Stage"


def script(f):
    b = f.read_bytes()
    m = len(b) // 2
    return bytes((v - (b[m] if i != m else 0)) % 256 for i, v in enumerate(b)).decode(
        "cp932", "replace"
    )


if __name__ == "__main__":
    for n in sys.argv[1:]:
        print(n, script(root / (n + ".tsc")))
