import json

from highnext import Path, ThreadPoolExecutor, move, rows, run
from midlane import a
from select_run import compact


def connect(c):
    spec, delay = c
    return move(spec) + a[2 * (3891 + delay) :]


def test(c):
    b = connect(c)
    r = next(rows(run(b[: 2 * (4510 - c[1])], False)))
    if r[7] and r[3] < 1600 * 512:
        s = next(rows(run(b, False)))
        return -int(s[1] == 91), s[2] if s[1] == 91 else -s[2], s[1], -r[7], c


if __name__ == "__main__":
    starts = json.loads(Path("highcheck.json").read_text())["best"]
    cases = [(z[-1], delay) for z in starts for delay in range(12, 47)]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(out), sum(z[0] < 0 for z in out), out[:1])
    Path(".local/highmerge").write_text(repr(out))
    if out and out[0][0] < 0:
        b = connect(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("highmerge.txt").write_text(compact(b[: 2 * t]))
