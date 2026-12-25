import random
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import rows, run
from select_run import compact
from slitlink import link

prefix = link(((5060, 25, 5067, 2), 13))


def jump(c):
    stop, j, d, s = c
    b = bytearray(prefix[:11060])
    for i in range(5420, 5530):
        b[2 * i] = (
            1
            | (64 if i < stop or j <= i < j + d or i > j + d else 0)
            | (128 if i >= s and i % 4 == 1 else 0)
        )
        b[2 * i + 1] = 2 if i == s else 0
    return b


def test(c):
    r = next(rows(run(jump(c), False)))
    if "901," in r[-1].split("|")[0]:
        return r[2], r[12], -r[7], r[3] // 512, c


if __name__ == "__main__":
    g = random.Random(7453)
    cases = [
        (
            g.randint(5420, 5447),
            g.randint(5448, 5472),
            g.randint(12, 35),
            g.randint(5450, 5494),
        )
        for _ in range(2000)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(cases),
        len(out),
        Counter(z[1] for z in out),
        out[:1],
        [z for z in out if z[1] == 1][:1],
    )
    Path(".local/slitjump").write_text(repr(out))
    if out:
        z = out[0]
        Path("slitjump.txt").write_text(compact(jump(z[-1])[: 2 * (1944 + z[0])]))
