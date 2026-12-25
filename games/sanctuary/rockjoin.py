import ast

from rockstep import Path, ThreadPoolExecutor, base, encode, route, rows, run
from select_run import compact


def resume(z):
    b = route(z[-1])[:4690] + encode("f310")
    r = next(
        (r for r in rows(run(b)) if r[0] > 2345 and r[-1].startswith("Ended")), None
    )
    if r:
        return -r[8], r[0] - 1, z[-1]


def join(c):
    _, t, s = c
    return route(s)[:4690] + encode("f310")[: 2 * (t - 2345)] + base[5190:]


def test(c):
    b = join(c)
    r = next(rows(run(b[: 2 * (c[1] + 860)], False)))
    if r[1] == 82:
        return r[2], -r[7], c


if __name__ == "__main__":
    starts = [
        z
        for z in ast.literal_eval(Path(".local/rockstep").read_text())
        if -z[0] >= 1512 * 512
    ]
    with ThreadPoolExecutor(6) as pool:
        inputs = sorted(filter(None, pool.map(resume, starts)))
        out = sorted(filter(None, pool.map(test, inputs)))
    print(len(inputs), inputs[:1], len(out), out[:2])
    Path(".local/rockresume").write_text(repr(inputs))
    Path(".local/rockjoin").write_text(repr(out))
    if out:
        b = join(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 82)
        Path("rockjoin.txt").write_text(compact(b[: 2 * t]))
