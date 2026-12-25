import random
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from leftjoin import join
from run import rows, run
from select_run import compact


def heal(c):
    t, k, d, s, h, a = c
    b = bytearray(join((t, k, d)))
    for i in range(s, s + h, 2):
        b[2 * i] |= a | 128
    return b


def test(c):
    b = heal(c)
    r = next(rows(run(b[:21956], False)))
    if r[7] >= 4 and 235 <= r[3] // 512 <= 295 and r[4] // 512 < 164:
        z = next(rows(run(b, False)))
        return -z[1], z[15], z[2], -r[7], c


if __name__ == "__main__":
    g = random.Random(912)
    cases = [
        (
            g.randrange(10405, 10565, 10),
            g.choice([114, 115]),
            g.choice([2, 3, 3, 4]),
            g.randint(10350, 10700),
            g.randint(8, 105),
            g.choice([0, 4, 4]),
        )
        for _ in range(1800)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:1])
    Path(".local/leftheal").write_text(repr(out))
    if out:
        b = heal(out[0][-1])
        end = next((r[0] for r in rows(run(b)) if r[1] == 91), 10978)
        Path("leftheal.txt").write_text(compact(b[: 2 * end]))
