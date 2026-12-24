import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from lower import Path, encode, k, rows, run

start = k[: 2 * 3754] + encode("lp ljf19 f17 dq " + "dj d djs d5 " * 10)


def test(s):
    a = start + encode(s)
    r = next(rows(run(a, False)))
    if r[7] and "|322,1584,200,968,2" in r[-1]:
        return r[2] - 2 * r[7], r[7], r[2], r[3] // 512, s


def gen(g):
    a = g.randint(88, 171)
    b = g.randint(0, 172 - a)
    d = g.randint(177, 193) - a - b
    return (
        f"lp lf{a} "
        + (f"rf{b} " if b else "")
        + f"f{d} ljf{g.randint(1, 9)} l ljf{g.randint(14, 42)} q d{g.randint(13, 41)} "
        + "dj d djs d5 " * 10
    )


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    g = random.Random(seed)
    begin = time.monotonic()
    top = []
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, n, 64):
            top = sorted(
                top
                + list(
                    filter(
                        None, pool.map(test, [gen(g) for _ in range(min(n - i, 64))])
                    )
                )
            )[:20]
            if top:
                print(i, top[0], flush=True)
                Path(".local/reverse").write_text(repr(top))
            if time.monotonic() - begin > limit:
                break


def reproduce():
    full = encode(Path("close.txt").read_text())
    a = (
        start
        + encode("lp lf160 rf11 f7 ljf5 l ljf18 q d13 " + "dj d djs d5 " * 10)
        + full[2 * 4303 :]
    )
    b = a[: 2 * 4863] + encode(
        "luf48 l21 ljf11 ljf10 ljf20 ljf2 l1 lf15 ljf16 ljf18 lf23 lf19 ljf14 ljf6 ljf65 lf240"
    )
    t = next(r[0] for r in rows(run(b)) if "|322,864,184,968,2" in r[-1])
    assert t == 5119
    c = (
        b[: 2 * (t + 98)]
        + full[2 * 5349 : 2 * 7492]
        + encode("uf20")
        + full[2 * 7492 :]
    )
    assert c == encode(Path("reverse.txt").read_text())
    print(next(rows(run(c, False)))[:8])
