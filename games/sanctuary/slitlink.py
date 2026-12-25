from ast import literal_eval
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import rows, run
from select_run import compact
from slitrelease import release
from slitshot import base


def link(c):
    a, d = c
    return release(a)[: 2 * (5133 - d)] + base[10266:]


def test(c):
    b = link(c)
    r = next(rows(run(b, False)))
    e = next(rows(run(b[: 2 * (5550 - c[1])], False)))
    return (
        -r[1],
        r[2],
        r[3] // 512,
        -int("901," in e[-1].split("|")[0]),
        e[2],
        e[7],
        e[12],
        c,
    )


if __name__ == "__main__":
    cases = list(
        product(
            [
                z[-1]
                for z in literal_eval(Path(".local/slitrelease").read_text())
                if z[0] == -2 and z[2] == -21
            ],
            range(8, 14),
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(
        len(cases),
        Counter(z[0] for z in out),
        Counter((z[3], z[5], z[6]) for z in out).most_common(6),
        out[:1],
    )
    Path(".local/slitlink").write_text(repr(out))
    if out[0][0] == -91:
        b = link(out[0][-1])
        end = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("slitlink.txt").write_text(compact(b[: 2 * end]))
