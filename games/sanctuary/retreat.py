import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run
from select_run import compact
from tandem import src, test

choices = [
    test(c)
    for c in [(6434, 9, 25, 12, 5, 8), (6434, 8, 21, 17, 9, 8), (6432, 9, 14, 22, 2, 7)]
]


def retry(v):
    k, d, j, n, l = v
    t, _, _, a = choices[k]
    b = a[: 2 * (t + d)] + encode(f"rp rjf{j} r rjf{n} lf{l} uf150")
    b = b[: 2 * (t + 180)]
    r = next(rows(run(b, False)))
    if r[4] // 512 != 176 or r[7] < 40:
        return
    print(v, r[3] // 512, r[7], r[11:13], flush=True)
    b = b + src[2 * (6548 + 180) :]
    z = next(rows(run(b, False)))
    if z[1] == 91:
        print("save", v, z[2], z[7], flush=True)
        Path(".local/retreat" + str(z[2])).write_text(compact(b))


if __name__ == "__main__":
    num, limit, seed = map(int, sys.argv[1:])
    g = random.Random(seed)
    start = time.monotonic()
    with ThreadPoolExecutor(6) as pool:
        for j in range(0, num, 50):
            list(
                pool.map(
                    retry,
                    [
                        (
                            g.randrange(3),
                            g.randint(0, 55),
                            g.randint(4, 34),
                            g.randint(13, 43),
                            g.randint(1, 10),
                        )
                        for _ in range(min(num - j, 50))
                    ],
                )
            )
            if time.monotonic() - start > limit:
                break
