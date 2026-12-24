import random

from quickaim import Path, ThreadPoolExecutor, cases, compact, rows, run
from quickgate import base
from quickpress import attack, encode


def alter(c):
    z, t, u = c
    b = attack(z[-1])
    for x in range(z[2] - t, z[2] - t + u):
        b[2 * x] &= 127
    return b


def complete(b, d, w):
    b = b[: 2 * d] + encode("u4 uf68 rf43 f8 l55 f41")
    if w == 10:
        b[2 * d + 1] = 2
    return b + base[2 * 6957 :]


def trial(c):
    b = alter(c)
    r = next(rows(run(b, False)))
    if r[15] or not r[7]:
        return
    z = next((z for z in rows(run(b)) if z[16] == 501), None)
    if not z or z[2] >= 4424:
        return
    r = next(rows(run(complete(b, z[0], z[11]), False)))
    return -int(r[1] == 91), z[2], -r[7], r[1], r[15], z[0], z[11], c


if __name__ == "__main__":
    g = random.Random(2210)
    trials = [
        (g.choice(cases[:24]), g.randint(13, 150), g.randint(5, 25)) for _ in range(900)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(trial, trials)))
    print(len(out), sum(z[0] < 0 for z in out), out[:2])
    Path(".local/spare").write_text(repr(out))
    if out and out[0][0] < 0:
        d, w, c = out[0][-3:]
        b = complete(alter(c), d, w)
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("spare.txt").write_text(compact(b[: 2 * t]))
