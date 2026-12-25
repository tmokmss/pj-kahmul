import random
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from ceilingcheck import best
from run import encode, rows, run
from select_run import compact


def fly(c):
    t, j, k, h, p, q = c
    b = bytearray(best[: 2 * t] + encode(f"rjf{j} rf{k} rjf{h} rf{p} df60"))
    b[2 * t - 2] &= ~64
    n = t + j + k + h + p
    for i in range(q):
        b[2 * (n + i)] |= 64
    return b


def test(c):
    r = next(rows(run(fly(c)[:5812], False)))
    if r[7] >= 40 and "901," in r[-1].split("|")[0]:
        return r[2], r[3] // 512, -r[8], c


def join(z):
    return fly(z[-1])[: 2 * (z[0] + 999)] + best[5812:]


def finish(z):
    r = next(rows(run(join(z), False)))
    if r[1] == 91:
        return r[2], z


if __name__ == "__main__":
    g = random.Random(606)
    cases = [
        (
            g.randint(2815, 2826),
            g.randint(7, 17),
            g.randint(1, 5),
            g.randint(33, 47),
            g.randint(1, 10),
            g.choice([0, 4, 15]),
        )
        for _ in range(2600)
    ]
    cases.append((2826, 9, 3, 38, 1, 0))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
        wins = sorted(filter(None, pool.map(finish, out[:100])))
    print(len(out), Counter(x[0] for x in out), out[:1], len(wins), wins[:1])
    Path(".local/hillrelease").write_text(repr(out))
    if wins:
        Path("hillrelease.txt").write_text(compact(join(wins[0][-1])))
