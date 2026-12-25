import ast
import random

from prearc import Path, ThreadPoolExecutor, a, rows, run, shoot


def start(z):
    b = shoot(z[-1])
    n = next(rows(run(b, False)))[2]
    r = next(r for r in rows(run(b + a[11390:12400])) if r[0] > 5695 and r[2] > n)
    return b + a[len(b) : 2 * (r[0] - 1)], r[2] - 1


def fire(s, c):
    i, j, k, t = c
    b, n = s[i]
    b = b + bytearray([1, 0] * 42)
    h = len(b) - 84
    b[h + 1] = 1
    for u in range(j, j + k):
        b[h + 2 * u] |= 64
    b[h + t * 2] |= 128
    return b, n


def test(c):
    b, _ = fire(starts, c)
    r = next(rows(run(b, False)))
    if any(
        q.startswith("322,336,184,") and q.strip().endswith(",2")
        for q in r[-1].split("|")
    ):
        return r[2], -r[14], c


def check(z):
    b, n = fire(starts, z[-1])
    r = next(
        r
        for r in rows(run(b))
        if r[2] > n
        and any(
            q.startswith("322,336,184,") and q.strip().endswith(",2")
            for q in r[-1].split("|")
        )
    )
    return r[2], r[0], r[14], z[-1]


if __name__ == "__main__":
    cases = [
        z for z in ast.literal_eval(Path(".local/prearc").read_text()) if z[0] < 1000
    ]
    g = random.Random(9875)
    with ThreadPoolExecutor(6) as pool:
        starts = list(pool.map(start, cases))
        options = [
            (
                g.randrange(len(starts)),
                g.randrange(8),
                g.randint(1, 10),
                g.randint(1, 17),
            )
            for _ in range(1000)
        ]
        results = sorted(filter(None, pool.map(test, options)))
        out = sorted(pool.map(check, results))
    print(len(out), sum(z[0] <= 3750 for z in out), out[:2])
    Path(".local/prefinish").write_text(repr(out))
