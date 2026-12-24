import re
from concurrent.futures import ThreadPoolExecutor
from random import Random

from lower import Path, encode, rows, run

src = encode(Path("rightstep.txt").read_text())


def build(c):
    i, j, n, h, t, w = c
    b = bytearray(src[: 2 * i] + encode(f"l{j} lj{n} l{h} lj90 lf90"))
    for k in range(2 * t, len(b), 2):
        b[k] &= 127
        b[k + 1] = 0
        if k == 2 * t or (w == 10 and k == 2 * t + 4):
            b[k + 1] = 1
        if (k - 2 * t) % 4 == 2:
            b[k] |= 128
    return b


def test(c):
    r = next(rows(run(build(c)[:7500], False)))
    m = re.search(r"\|322,1648,56,(\d+),(\d+)", r[-1])
    if m and r[7]:
        return -int(m[2]), int(m[1]), -r[7], r[3] // 512, r[4] // 512, c


if __name__ == "__main__":
    g = Random(73)
    cases = [
        (
            g.randint(3670, 3710),
            g.randint(1, 12),
            g.randint(10, 55),
            g.randint(1, 10),
            g.randint(3660, 3715),
        )
        for _ in range(1000)
    ]
    with ThreadPoolExecutor(6) as pool:
        for w in (12, 10):
            results = sorted(filter(None, pool.map(test, [(*c, w) for c in cases])))
            print(
                w,
                len(results),
                sum(z[0] == -2 for z in results),
                results[:3],
                flush=True,
            )
            Path(".local/firstgate" + str(w)).write_text(repr(results))
