import sys

from firstpass import advance
from paired import base, delta, encode

if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    a = base[: 2 * (10709 - delta)]
    beam = [
        a + encode(f"uf{i} {d}{250 - i}")
        for i in (1, 150, 190, 214, 227, 240)
        for d in ("uf", "lf", "rf", "df")
    ]
    advance(n, limit, seed, False, beam, 20, 17, 17, "reserve", 8)
