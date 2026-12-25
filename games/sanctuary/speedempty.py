import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from select_run import compact
from speedburst import burst
from speedlimits import keyboard, rows, run, v

base = (3, 13, 11, 10630, 1)


def inputs(c):
    k, s, b, e = c
    w = burst((3, k, s, 10630, 1))
    w[2 * 10626 : 2 * 10670] = v[2 * 10626 : 2 * 10670]
    for i in range(10626, 10670):
        w[2 * i + 1] &= 252
    w[2 * b + 1] |= 1
    w[2 * e + 1] |= 2
    assert keyboard(w) == w
    return w


def test(c):
    r = next(rows(run(inputs(c), False)))
    return -r[1], r[2], r[15], c


def measure(w):
    a = list(rows(run(w)))
    return [a[10563][:11], a[10564][:11], a[10630][:17], a[-1][:17]]


if __name__ == "__main__":
    w = burst(base)
    ctrl = w.copy()
    ctrl[2 * 10563 : 2 * 10564] = bytes(2)
    data = {
        "original": measure(w),
        "release": measure(ctrl),
        "quiet": measure(burst((3, 13, 0, 10630, 1))),
    }
    print(data, flush=True)
    cases = list(
        product(
            range(10, 15),
            range(0, 23, 2),
            range(10625, 10632),
            [10661, 10663, 10665, 10667],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    data["total"] = len(out)
    data["clear"] = dict(Counter(x[1] for x in out if x[0] == -91))
    data["best"] = out[:3]
    data["seed_end"] = dict(
        Counter(
            next(rows(run(w, False, seed=seed)))[1] for seed in range(227001, 227065)
        )
    )
    print(data["clear"], out[:2])
    Path("speedempty-check.json").write_text(json.dumps(data, indent=1) + "\n")
    if out[0][0] == -91 and out[0][1] < 6406:
        w = inputs(out[0][-1])
        n = next(r[0] for r in rows(run(w)) if r[1] == 91)
        Path("speedempty.txt").write_text(compact(w[: 2 * n]))
