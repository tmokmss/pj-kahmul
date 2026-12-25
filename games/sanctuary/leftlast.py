from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from leftorbit import score
from run import encode, rows, run
from select_run import compact

base = encode(Path("leftsave8.txt").read_text())


def aim(c):
    t, k, d = c
    b = bytearray(base)
    for i in range(t, t + k):
        b[2 * i] = (b[2 * i] & 67) | d | (128 if (i - t) % 2 == 0 else 0)
    return b


def test(c):
    r = next(rows(run(aim(c), False)))
    if r[7]:
        n, hp, life, m = score(r)
        return -int(m >= 400), hp, n, life, c


if __name__ == "__main__":
    cases = list(product(range(10204, 10260), range(1, 19), [4, 8, 0]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(z[0] < 0 for z in out), out[:1])
    Path(".local/leftlast").write_text(repr(out))
    if out:
        Path("leftlast.txt").write_text(compact(aim(out[0][-1])))
