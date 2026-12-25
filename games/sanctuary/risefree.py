from risegap import Path, ThreadPoolExecutor, base, encode, move, rows, run
from select_run import compact

src = move((440, 22, 4))[:954] + base[994:1188]


def route(c):
    i, j, k, l = c
    b = bytearray(src + encode(f"rf{i} rj{j} r rj{k} r{l}") + base[2 * 640 :])
    offset = len(b) - len(base)
    for t in range(640, 668):
        b[2 * t + offset] &= ~64
    return b


def test(c):
    b = route(c)
    d = (len(base) - len(b)) // 2
    r = next(rows(run(b[: 2 * (760 - d)], False)))
    if r[7] and r[11] == 10 and r[12] >= 2 and r[13] >= 1 and r[4] >= 460 * 512:
        z = next(rows(run(b, False)))
        return -int(z[1] == 91), z[2] if z[1] == 91 else -z[2], z[1], d, c


if __name__ == "__main__":
    import random

    g = random.Random(8752)
    cases = [
        (g.randint(1, 18), g.randint(1, 5), g.randint(12, 32), g.randint(3, 16))
        for _ in range(2400)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(z[0] < 0 for z in out), out[:2])
    Path(".local/risefree").write_text(repr(out))
    if out and out[0][0] < 0:
        b = route(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("risefree.txt").write_text(compact(b[: 2 * t]))
