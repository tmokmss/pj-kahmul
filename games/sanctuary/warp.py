import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run


def probe(cmd):
    a = list(rows(run(prefix + encode(cmd))))[3299:]
    r = min(a, key=lambda r: abs(r[3] - 2464 * 512) + abs(r[4] - 160 * 512))
    return (
        min(z[3] for z in a) < 500 * 512,
        -abs(r[3] - 2464 * 512) - abs(r[4] - 160 * 512),
        r[:8],
        cmd,
    )


if __name__ == "__main__":
    count, limit, seed = map(int, sys.argv[1:])
    rng = random.Random(seed)
    prefix = encode(Path("finish.txt").read_text())[:6598]
    start = time.monotonic()
    top = None
    with ThreadPoolExecutor(6) as pool:
        for j in range(0, count, 48):
            batch = []
            for _ in range(min(48, count - j)):
                a, b, c, d = (
                    rng.randint(36, 59),
                    rng.randint(1, 26),
                    rng.randint(1, 24),
                    rng.randint(2, 24),
                )
                batch.append(f"r{a} l{b} lj{c} l luj{d} l lj24")
            z = max(pool.map(probe, batch))
            if top is None or z > top:
                top = z
                print(top, flush=True)
            if top[0] or time.monotonic() - start > limit:
                break
    print(j + len(batch), time.monotonic() - start)
