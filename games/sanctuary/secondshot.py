import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from closeeye import Path, a, compact, delta, encode, rows, run


def test(case):
    i, j, m, n, k = case
    b = a[: 2 * (12006 - delta)] + encode(
        f"lf5 f{i - 12011} rf{j} lf{m} f{n} rf{k} lf2 f100 .230"
    )
    r = next(rows(run(b, False)))
    return (r[2] if r[1] == 91 else 9000 + r[15]), case, r[7], b


if __name__ == "__main__":
    count, limit, seed = map(int, sys.argv[1:])
    start = time.monotonic()
    g = random.Random(seed)
    best = 20000
    with ThreadPoolExecutor(6) as pool:
        for j in range(0, count, 64):
            batch = [
                (
                    g.choice([12032, 12030, 12028, 12026]),
                    g.randint(10, 29),
                    g.randint(1, 6),
                    g.randint(25, 59),
                    g.randint(7, 27),
                )
                for _ in range(min(count - j, 64))
            ]
            z, c, h, b = min(pool.map(test, batch))
            if z < best:
                print(j, z, c, h, flush=True)
                best = z
                if z < 7870:
                    t = next(r[0] for r in rows(run(b)) if r[1] == 91)
                    Path(".local/secondwin").write_text(compact(b[: 2 * t]))
            if time.monotonic() - start > limit or best < 7870:
                break
    print(j + len(batch))
