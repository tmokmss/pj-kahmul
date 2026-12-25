from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from formcarry import base, carry
from run import encode, rows, run
from select_run import compact

alt = carry((9840, 1, 6, 0))
alt[19694:] = base[19694:]


def attack(c):
    a, t, f, s, h = c
    b = bytearray((alt if a else base) + encode(".70"))
    for i in range(10955, 11044):
        b[2 * i + 1] = int(i == t) + 2 * int(i == t + f)
        if i >= t:
            b[2 * i] = (1 if i < t + s else 2 if i < t + s + h else 0) | (
                128 if (i - t) % 2 == 0 else 0
            )
    return b


def test(c):
    b = attack(c)
    r = next(rows(run(b, False)))
    return -r[1], r[15], r[2], c


if __name__ == "__main__":
    cases = list(
        product(
            range(2),
            range(10956, 10976),
            [28, 30, 32, 34, 36, 38],
            [1, 2, 3, 5, 7],
            [1, 2],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    for a in range(2):
        sub = [z for z in out if z[-1][0] == a]
        print(len(sub), Counter(z[0] for z in sub), sub[:1])
    Path(".local/carryfinal").write_text(repr(out))
    if out[0][0] == -91 and out[0][2] < 6622:
        b = attack(out[0][-1])
        end = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("carryfinal.txt").write_text(compact(b[: 2 * end]))
