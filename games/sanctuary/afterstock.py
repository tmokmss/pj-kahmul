from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from aftereye import attack
from run import encode, rows, run


def test(c):
    b = attack(c)
    r = next(rows(run(b[:19730] + encode("p"), False)))
    if r[16] == 222 and r[11] == 10 and r[14] >= 9:
        z = next(rows(run(b, False)))
        return -r[14], z[1], z[2], z[7], c


if __name__ == "__main__":
    cases = [
        (p, p + l, t, 4, 2, (t - 9775) % 4, 1)
        for p, l, t in product(range(9772, 9802), range(33, 42), range(9772, 9781))
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[1] for z in out), out[:2])
    Path(".local/afterstock").write_text(repr(out))
