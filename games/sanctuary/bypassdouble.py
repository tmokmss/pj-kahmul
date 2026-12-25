import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from bypassdive import base, dive
from run import encode, rows, run
from select_run import compact


def double(c):
    t, h, g, d, m, k = c
    return (
        dive((t, h, g, d, 30, 1))[: 2 * m]
        + encode("djs")
        + encode("rs") * k
        + encode("rjs49 rf90")
    )


def test(c):
    r = next(rows(run(double(c)[:2420], False)))
    if "901," in r[-1][:22] and r[2] < 880:
        return r[2], r[3], r[4], c


def exitkeys(z, d, t):
    return (
        double(z[-1])[: 2 * (312 + z[0])]
        + base[2684:3112]
        + encode("r") * (d - 10)
        + base[3112 : 2 * (1614 + t)]
        + base[3270:]
    )


def check(c):
    b = exitkeys(*c)
    a = next(rows(run(b[: -len(base[3338:])], False)))
    if a[1] == 81:
        e = next(rows(run(b, False)))
        return -e[1], e[2], a[2], c


if __name__ == "__main__":
    cases = [
        c
        for c in product(
            range(1098, 1106),
            range(2, 8),
            range(1, 4),
            range(1, 4),
            range(1111, 1118),
            range(8, 12),
        )
        if sum(c[:4]) + 2 <= c[4]
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
        print(len(cases), len(out), out[:2], flush=True)
        opts = list({tuple(z[:3]): z for z in out}.values())[:14]
        trials = [
            (z, d, t)
            for z in opts
            for d in range(14, 21)
            for t in range(14)
            if z[0] + d + t < 900
        ]
        hits = sorted(filter(None, pool.map(check, trials)))
    print(len(trials), len(hits), hits[:2])
    Path(".local/bypassdouble").write_text(json.dumps([out, hits]))
    if hits and hits[0][0] == -91:
        Path("bypassdouble.txt").write_text(compact(exitkeys(*hits[0][-1])))
