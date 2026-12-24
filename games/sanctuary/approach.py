import os
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run
from select_run import compact

os.environ["HAZARDS"] = "1"
src = encode(Path(sys.argv[4] if len(sys.argv) > 4 else "downward.txt").read_text())
base = next(r[0] for r in rows(run(src)) if "|322,672,200,968,2" in r[-1])


def test(case):
    i, j, n, idx, r = case
    a = src[: 2 * i] + encode(f"lf{j} ljf{n} l ljf50 lf52")
    a = a[: 2 * idx] + encode(f"rf{r} uf100")
    z = next(rows(run(a, False)))
    if (
        z[7] < 50
        or z[3] // 512 not in range(738, 766)
        or "|322,672,200,968,2" not in z[-1]
    ):
        return
    t = next(r[0] for r in rows(run(a)) if "|322,672,200,968,2" in r[-1])
    if t >= base:
        return
    print("near", t, case, z[3] // 512, z[7], flush=True)
    for delta in range(-6, min(13, base - t)):
        b = a[: 2 * (t + 70 + delta)] + src[2 * (base + 70) :]
        x = next(rows(run(b, False)))
        if x[1] == 91:
            print("save", t, case, delta, x[2], x[7], flush=True)
            Path(".local/bridge" + str(x[2])).write_text(compact(b))


if __name__ == "__main__":
    num, limit, seed = map(int, sys.argv[1:4])
    g = random.Random(seed)
    start = time.monotonic()
    with ThreadPoolExecutor(6) as pool:
        for j in range(0, num, 64):
            batch = [
                (
                    g.randint(base - 107, base - 82),
                    g.randint(1, 21),
                    g.randint(4, 13),
                    g.randint(base - 36, base - 4),
                    g.randint(13, 35),
                )
                for _ in range(min(64, num - j))
            ]
            list(pool.map(test, batch))
            if time.monotonic() - start > limit:
                break
