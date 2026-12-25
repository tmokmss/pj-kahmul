import random

from orbitdirect import (
    Counter,
    Path,
    ThreadPoolExecutor,
    ast,
    compact,
    direct,
    rows,
    run,
)


def jump(c):
    case, s, k, t, l = c
    b = direct(case)
    for n in range(s, s + k):
        b[2 * n] |= 64
    for n in range(t, t + l):
        b[2 * n] |= 8
    return b


def test(c):
    r = next(rows(run(jump(c), False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else r[15], -r[7], r[16], c


if __name__ == "__main__":
    g = random.Random(582)
    options = [
        z[-1] for z in ast.literal_eval(Path(".local/orbitdirect").read_text())[:80]
    ]
    options.extend([((1, 0, 0, 11176, 1), 11198, 11248)] * 40)
    cases = [
        (
            g.choice(options),
            g.randint(11223, 11255),
            g.randint(1, 19),
            g.randint(11216, 11260),
            g.randint(5, 65),
        )
        for _ in range(1800)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(z[3] for z in out), out[:2])
    Path(".local/orbitjump").write_text(repr(out))
    if out[0][0] < 0:
        b = jump(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("orbitjump.txt").write_text(compact(b[: 2 * t]))
