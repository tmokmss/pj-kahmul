import sys

from firstpass import advance
from run import Path, encode

if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    a = encode(Path(".local/land10709").read_text())
    beam = [
        a + encode(f"uf{i} {d}{250 - i}")
        for i in (1, 100, 180, 227)
        for d in ("uf", "lf", "rf", "df")
    ]
    advance(n, limit, seed, False, beam, 20, 18, 14, "single")
