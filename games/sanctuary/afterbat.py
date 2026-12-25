import random
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from aftereye import attack
from run import encode, rows, run

shot = attack((9779, 9818, 9772, 4, 2, 1, 1))


def adjust(c):
    t, k, d, wait = c
    b = bytearray(shot)
    for i in range(9866, 10126):
        b[2 * i] = (b[2 * i] & ~12) | (d if t <= i < t + k else 4)
    return (
        b[:19732] + encode("." * wait) + b[19732:] + encode(".100")
        if wait
        else b + encode(".100")
    )


def test(c):
    r = next(rows(run(adjust(c), False)))
    return r[1], r[2], r[16], c


if __name__ == "__main__":
    g = random.Random(321)
    cases = [
        (g.randint(9870, 10050), g.randint(3, 158), g.choice([0, 8]), g.randrange(2))
        for _ in range(1450)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(z[2] for z in out), [x for x in out if x[0] == 91][:1])
    Path(".local/afterbat").write_text(repr(out))
