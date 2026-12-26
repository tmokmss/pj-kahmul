import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from mesalate import encode, keyboard, route, rows, run, shoot


def hold(z, k, q):
    stop, wait, attack = q
    i = 2 * (k + stop)
    v = z[:i] + keyboard(encode(attack + str(wait) + " lj20")) + z[i:]
    assert keyboard(v) == v
    return v


def test(q):
    v = hold(z, 7671, q)
    a = list(rows(run(v[: 2 * 8110], seed=301042).split("@ 7670 ", 1)[1]))
    r = next((r for r in a if r[3] < 640 * 512 and r[7] > 0), None)
    return [r[2] if r else 9999, q, (r or a[-1])[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    d = next(
        d for d in json.loads(Path("mesacross.json").read_text()) if d[0] == 301042
    )
    z = shoot(route(d), 7408, (2, 4))
    jobs = list(product(range(-2, 17, 3), range(166, 237, 4), [".", "f", "uf"]))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] < 9999 for r in out), out[:1])
    Path("mesahold-search.json").write_text(json.dumps(out) + "\n")
