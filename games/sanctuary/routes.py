import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from adaptive import Path, approach, cross, live


def trial(params):
    height, near, mode, delay = params
    s, r = live(
        prefix + " rf" + str(delay), lambda r, a: cross(r, a, height, near, mode), 2200
    )
    return (r[1] == 82, r[7], -r[2], r[3] // 8192, params, s)


if __name__ == "__main__":
    prefix = approach()
    n, seconds, seed = map(int, sys.argv[1:])
    rng = random.Random(seed)
    start = time.monotonic()
    best = None
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, n, 12):
            params = [
                (
                    rng.randint(8, 14),
                    rng.randint(1, 11),
                    rng.randint(0, 1),
                    rng.randint(1, 45),
                )
                for _ in range(min(12, n - i))
            ]
            for t in pool.map(trial, params):
                if best is None or (t[0], t[1] * 6 + t[2]) > (
                    best[0],
                    best[1] * 6 + best[2],
                ):
                    print(i, t[:-1], flush=True)
                    best = t
                    Path(".local/cross").write_text(t[-1])
            if time.monotonic() - start > seconds:
                break
    print(i + len(params), time.monotonic() - start)
