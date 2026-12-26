import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesahold import encode, keyboard, route, rows, run, shoot


def brace(z, k, q):
    n, wait, duration, attack = q
    i = 2 * (k + 264)
    stop = "rj" + str(n) + " " if n else ""
    v = (
        z[:i]
        + keyboard(
            encode(stop + attack + str(wait) + " lj" + str(duration) + " l lj50")
        )
        + z[i:]
    )
    assert keyboard(v) == v
    return v


def test(q):
    v = brace(z, 7408, q)
    a = list(rows(run(v[: 2 * 8100], seed=301042).split("@ 7670 ", 1)[1]))
    r = next((r for r in a if r[3] < 640 * 512 and r[7] > 0), None)
    return [-r[7] if r else 0, r[2] if r else 9999, q, (r or a[-1])[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    d = next(
        d for d in json.loads(Path("mesacross.json").read_text()) if d[0] == 301042
    )
    z = shoot(route(d), 7408, (2, 4))
    jobs = list(
        product([0, 1, 3, 6], range(165, 226, 4), [2, 5, 8, 12], [".", "f", "uf"])
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] <= -23 for r in out), out[:1])
    Path("mesabrace-search.json").write_text(json.dumps(out) + "\n")
