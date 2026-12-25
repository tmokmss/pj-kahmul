from concurrent.futures import ThreadPoolExecutor

from ballentry import move
from run import encode
from stairfull import Path, a, ast, best, compact, route, rows, run

src = route(best)[: 2 * 8074]


def enter(c):
    return src + move(c[3])[2 * 8087 :] + encode("rf1100")


def join(c, t):
    return enter(c)[: 2 * t] + a[2 * 9192 :]


def test(c):
    b = enter(c)
    t = (
        next(
            r[0]
            for r in rows(run(b))
            if r[1] == 87 and r[0] > 8300 and r[-1].startswith("Ended")
        )
        - 1
    )
    r = next(rows(run(join(c, t), False)))
    return -int(r[1] == 91), r[2] if r[1] == 91 else -r[2], t, c


if __name__ == "__main__":
    starts = ast.literal_eval(Path(".local/ballentry").read_text())
    cases = sorted(
        set(
            starts[:115]
            + sorted(
                [z for z in starts if z[0] < 130], key=lambda z: abs(z[1] - 185001)
            )[:100]
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(z[0] < 0 for z in out), out[:2])
    Path(".local/entryjoin").write_text(repr(out))
    if out[0][0] < 0:
        t, c = out[0][-2:]
        b = join(c, t)
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("entryjoin.txt").write_text(compact(b[: 2 * n]))
