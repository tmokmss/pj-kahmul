import sys
import time
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run
from select_run import compact

prefix = encode(Path(".local/single13").read_text())
old = encode(Path("slope.txt").read_text())


def test(c):
    delay, n = c
    b = (prefix + encode(f"uf{delay} ruf{n} uf650"))[: 2 * 11850] + old[2 * 11861 :]
    r = next(rows(run(b, False)))
    if r[1] == 91:
        return (r[2], c, r[7], b)
    return 9000 + r[15], c, r[0], b


if __name__ == "__main__":
    count, limit = map(int, sys.argv[1:])
    start = time.monotonic()
    cases = [(d, n) for d in range(2, 442, 8) for n in range(58, 108)]
    with ThreadPoolExecutor(6) as pool:
        best = 20000
        for j in range(0, min(count, len(cases)), 64):
            batch = cases[j : min(j + 64, count)]
            s, c, h, b = min(pool.map(test, batch))
            if s < best:
                print(j, s, c, h, flush=True)
                best = s
                if s < 9000:
                    Path(".local/aligned").write_text(compact(b))
            if time.monotonic() - start > limit or best < 7919:
                break
    print(j + len(batch))
