import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from paired import delta, src
from run import Path, encode, rows, run
from select_run import compact

a = encode(Path(".local/paired11").read_text())


def make(c):
    n, delay, k, j, d, move = c
    b = a + encode(f"ruf{n} uf{delay} ujf{k} uf{j} {move}{d} uf500")
    return b[: 2 * (11850 - delta)] + src[2 * 11850 :]


def test(c):
    b = make(c)
    r = next(rows(run(b, False)))
    if r[0] < 11944 - delta:
        return
    return r[1], r[2], r[7], r[15], c


if __name__ == "__main__":
    count, limit, seed = map(int, sys.argv[1:])
    start = time.monotonic()
    g = random.Random(seed)
    top = []
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, count, 64):
            batch = []
            for _ in range(min(64, count - i)):
                n = g.randint(100, 179)
                delay = g.randint(11320, 11545) - 10975 - n
                batch.append(
                    (
                        n,
                        delay,
                        g.randint(4, 25),
                        g.randint(1, 47),
                        g.randint(1, 65),
                        "ruf" if n < 140 else "luf",
                    )
                )
            top.extend(filter(None, pool.map(test, batch)))
            top.sort(key=lambda r: (r[0] != 91, r[3], r[1]))
            if top:
                print(i, top[0], flush=True)
                Path(".local/floor").write_text(compact(make(top[0][-1])))
            if time.monotonic() - start > limit or top and top[0][0] == 91:
                break
    print(i + len(batch), len(top))
