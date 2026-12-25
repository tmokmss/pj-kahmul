import json
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path

from gatepress import press
from run import rows, run
from select_run import compact


def adjust(c, d):
    v = press(c)
    return v[:12500] + bytes(2 * d) + v[12500:] + bytes(100)


def test(c):
    v = press(c)
    a = next(rows(run(v[:12510], False)))
    if a[15] != 0:
        return
    r = list(rows(run(v[:12510])))
    t = next((x[0] for x in r[6240:] if x[15] == 0), None)
    if t is None:
        return
    d = max(0, t - 6249)
    e = next(rows(run(adjust(c, d), False)))
    return -e[1], e[2], d, e[15], c


if __name__ == "__main__":
    pairs = [
        r[-1] for r in json.loads(Path(".local/gatepress").read_text()) if r[1] == 6488
    ]
    cases = sorted(
        {
            tuple(sorted(a + b))
            for a, b in combinations(pairs, 2)
            if len(set(a + b)) == 4
        }
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/gatefour").write_text(json.dumps(out))
    if out and out[0][0] == -91 and out[0][1] < 6488:
        v = adjust(out[0][-1], out[0][2])
        t = next(r[0] for r in rows(run(v)) if r[1] == 91)
        Path("gatefour.txt").write_text(compact(v[: 2 * t]))
