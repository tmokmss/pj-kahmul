from orbitfloor import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    rows,
    run,
    start,
    walk,
)
from select_run import compact
from shortorbit import base


def finish(c):
    n, delta, fire, switch = c
    v = bytearray(walk(("l", n, n + delta)) + base[2 * 14374 :] + bytes(120))
    j = start - 13976
    for i in range(14612, 14619):
        t = 2 * (i + j)
        v[t + 1] = v[t + 1] & 252 | int(i == switch)
        if i == fire:
            v[t] |= 128
            v[t + 1] |= 128
        if i == fire - 1:
            v[t] &= 127
            v[t + 1] &= 127
    return v


def test(c):
    v = finish(c)
    p = next(rows(run(v, False)))
    return [-p[1], p[2], c, p[:19]]


if __name__ == "__main__":
    positions = [
        c
        for d, c, p in json.loads(Path("orbitfloor-search.json").read_text())
        if d < 1800 and c[0] == "l"
    ]
    jobs = [
        (n, r - n, f, s)
        for (_, n, r), (f, s) in product(
            positions, product(range(14613, 14619), range(14612, 14619))
        )
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(r[0] == -91 for r in out), out[:1])
    Path("orbitreturn-search.json").write_text(json.dumps(out[:80]) + "\n")
    if out and out[0][0] == -91:
        v = finish(out[0][2])
        t = next(r[0] for r in rows(run(v)) if r[1] == 91)
        assert keyboard(v) == v
        Path("orbitreturn.txt").write_text(compact(v[: 2 * t]))
