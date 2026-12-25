from lower import encode
from prefinish import Path, ThreadPoolExecutor, a, fire, random, rows, run, start
from select_run import compact

state = start(((5567, 5627, 5632, 5598),))
src = fire([state], (0, 0, 6, 3))[0]


def route(c):
    t, j, k, l, d = c
    b = src[: 2 * t]
    b[2 * 5990 + 1] = 2
    b += encode(f"ujf{j} r rjf{k} lf{l} uf170")
    return b[: 2 * (6280 - d)] + a[12560:]


def test(c):
    b = route(c)
    r = next(rows(run(b[: 2 * (6495 - c[-1])], False)))
    if r[7] and r[3] <= 180 * 512 and r[11] == 12:
        z = next(rows(run(b, False)))
        return -int(z[1] == 91), z[2] if z[1] == 91 else -z[2], z[1], -r[7], r[12], c


if __name__ == "__main__":
    g = random.Random(5153)
    cases = [
        (
            g.randint(6016, 6037),
            g.randint(12, 25),
            g.randint(11, 23),
            g.randint(7, 25),
            g.randint(71, 105),
        )
        for _ in range(1500)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[2] == 87 for z in out), out[:2])
    Path(".local/prereturn").write_text(repr(out))
    if out and out[0][0] < 0:
        b = route(out[0][-1])
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("prereturn.txt").write_text(compact(b[: 2 * n]))
