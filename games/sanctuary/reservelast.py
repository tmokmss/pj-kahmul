import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from reserveextra import extra
from run import encode, rows, run
from select_run import compact

early = extra((3, 1040, 2, 8))
old = encode(Path("carryfinal.txt").read_text())
normal = early[:2200] + old[2200:] + encode(".120")


def last(c):
    a, t, f, s, h = c
    b = bytearray(early if a else normal)
    for i in range(10952, 11050):
        b[2 * i + 1] = int(i == t) + 2 * int(i == t + f)
        if i >= t:
            b[2 * i] = (1 if i < t + s else 2 if i < t + s + h else 0) | (
                128 if (i - t) % 2 == 0 else 0
            )
    return b


def test(c):
    r = next(rows(run(last(c), False)))
    return -r[1], r[15], r[2], c


if __name__ == "__main__":
    cases = list(
        product(
            range(2),
            range(10955, 10973),
            [34, 36, 38, 40, 42, 44, 46],
            [1, 3, 5],
            [1, 2],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    for a in range(2):
        z = [x for x in out if x[-1][0] == a]
        print(len(z), Counter(x[0] for x in z), z[:1])
    Path(".local/reservelast").write_text(json.dumps(out))
    if out[0][0] == -91 and out[0][2] < 6614:
        b = last(out[0][-1])
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("reservelast.txt").write_text(compact(b[: 2 * n]))
