import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from farshot import Path, encode, rows, run, src
from select_run import compact

start = src[: 2 * 5023] + encode("lp l8 ljs lj17 l lj15")


def route(c):
    pause, jump, delay, idx, move, wait = c
    b = start + encode(f"l{pause} lj{jump} ls lq lf{delay}")
    b += src[2 * 5102 : 2 * idx]
    b += encode(f"{move}{wait}")
    return b + src[2 * 5795 :]


def trial(c):
    a = route(c)
    r = next(rows(run(a, False)))
    return r[1], r[2], r[7], c


def gen(g):
    return (
        g.randint(1, 6),
        g.randint(2, 3),
        g.randint(26, 47),
        g.randint(5510, 5547),
        g.choice(["lf", "uf", "lf", "f", "rf"]),
        g.randint(1, 42),
    )


if __name__ == "__main__":
    n, limit, seed = map(int, sys.argv[1:])
    g = random.Random(seed)
    t = time.monotonic()
    top = []
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, n, 64):
            batch = [gen(g) for _ in range(min(64, n - i))]
            results = list(pool.map(trial, batch))
            top = sorted(
                top + results,
                key=lambda z: (-int(z[0] == 91), z[1] if z[0] == 91 else -z[1]),
            )[:8]
            print(i, top[0], flush=True)
            if top[0][0] == 91:
                Path(".local/overlap").write_text(compact(route(top[0][-1])))
                break
            if time.monotonic() - t > limit:
                break
    print(i + len(batch), top[:3])
