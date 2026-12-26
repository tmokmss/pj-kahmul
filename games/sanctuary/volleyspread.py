import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from volleygate import fast, fire, keyboard, rows, run


def spread(q):
    i, d, h, n, aim = q
    v = fire((i, i + d, h)) + fast[2 * 11723 : 2 * 12060]
    for j in range(11650 - 2 * n, 11650):
        b = aim if j % 2 == 0 else 0
        v[2 * j : 2 * j + 2] = bytes([1 | b, b & 128])
    assert keyboard(v) == v
    return v


def test(q):
    v = spread(q)
    r = next(rows(run(v, False)))
    if not r[7]:
        return
    hp = [int(re.search(rf"\|322,{x},184,(\d+),", r[-1])[1]) for x in (336, 368)]
    if max(hp) > 980:
        return
    if max(hp) > 968:
        return [9999, q, hp, r[:15]]
    a = list(rows(run(v)))
    t = next(
        (
            p[2]
            for p in a[11690:]
            if all(re.search(rf"\|322,{x},184,\d+,2\b", p[-1]) for x in (336, 368))
        ),
        9999,
    )
    return [t, q, hp, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(
        product(
            range(11679, 11689), [4, 5, 7, 10, 12], [11671], range(1, 16), [0, 128, 132]
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] < 2973 for r in out), out[:1])
    Path("volleyspread.json").write_text(json.dumps(out) + "\n")
