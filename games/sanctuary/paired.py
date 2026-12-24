import ast
import sys

from firstpass import advance
from overlap import Path, encode, route, src

top = ast.literal_eval(Path(".local/meetup").read_text())
_, _, _, _, _, t, c = min((z for z in top if z[0] == 87), key=lambda z: z[5])
delta = 5930 - t
base = route(c)[: 2 * t] + src[2 * 5930 :]

if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    print(delta, t, c, flush=True)
    a = base[: 2 * (10709 - delta)]
    beam = [
        a + encode(f"uf{i} {d}{250 - i}")
        for i in (1, 100, 180, 227)
        for d in ("uf", "lf", "rf", "df")
    ]
    advance(n, limit, seed, False, beam, 20, 18, 16, "paired")
