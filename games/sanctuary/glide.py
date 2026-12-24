import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from lower import Path, encode, rows, run

src = encode(Path("sidestep.txt").read_text())


def trial(case):
    i, s = case
    b = src[: 2 * i] + encode(s)
    z = next(rows(run(b, False)))
    if not z[7] or z[3] // 512 > 960 or "|322,864,184,968,2" not in z[-1]:
        return
    t = next(r[0] for r in rows(run(b)) if "|322,864,184,968,2" in r[-1])
    return t, -z[7], i, s


def gen(g):
    i = g.randint(4728, 4835)
    s = ""
    for _ in range(5):
        s += f"lf{g.randint(1, 17)} ljf{g.randint(1, 19)} l ljf{g.randint(10, 53)} "
    return i, s + "lf130"


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    g = random.Random(seed)
    start = time.monotonic()
    top = []
    with ThreadPoolExecutor(6) as pool:
        for j in range(0, n, 96):
            batch = [gen(g) for _ in range(min(n - j, 96))]
            top = sorted(top + list(filter(None, pool.map(trial, batch))))[:15]
            if top:
                print(j, top[0], flush=True)
                Path(".local/glide").write_text(repr(top))
            if time.monotonic() - start > limit:
                break
    print(j + len(batch))
