from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from leftorbit import score
from run import encode, rows, run
from select_run import compact

base = encode(Path("leftsix.txt").read_text())


def swap(c):
    t, k = c
    b = bytearray(base)
    b[2 * 10178 + 1] = b[2 * 10179 + 1] = b[2 * 10180 + 1] = b[2 * 10237 + 1] = 0
    b[2 * t + 1] = 1
    b[2 * (t + k) + 1] = 2
    return b


def test(c):
    b = swap(c)
    r = next(rows(run(b + encode("p"), False)))
    n, hp, life, m = score(r)
    if r[11] == 10 and r[7]:
        return -int(m >= 400), hp, n, -r[14], life, c


if __name__ == "__main__":
    cases = list(product(range(10149, 10224), range(3, 46, 2)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(cases),
        len(out),
        Counter(x[3] for x in out if x[0] < 0),
        out[:1],
        [x for x in out if x[3] <= -4][:2],
    )
    Path(".local/leftreserve").write_text(repr(out))
    if out:
        Path("leftreserve.txt").write_text(compact(swap(out[0][-1])))
