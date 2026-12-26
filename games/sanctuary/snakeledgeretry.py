import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import encode
from snakeledgecheck import cross, entry, hold, measure, rows, run


def retry(s):
    _, v = cross(s)
    if v is None:
        return [s]
    r = next(rows(run(v, False, seed=s)))
    if r[1] != 82 or not r[7] or not r[10] & 8 or r[11] != 1 or r[12] < 2:
        return [s, r[:15]]
    first = hold((0, 1, 20, 0))[len(entry) :]
    initial = measure(v + first, s)
    if initial[1] or not initial[2][7]:
        return [s, r[:15], initial, initial]
    z = v + first + encode("l30")
    a = list(rows(run(z, seed=s)))
    landing = next(
        (p for p in a[len(v) // 2 :] if p[3] <= 1886 * 512 and p[10] & 8 and p[7]), None
    )
    if not landing:
        return [s, r[:15], initial, initial]
    return [s, r[:15], initial, measure(z[: 2 * landing[0]] + first, s)]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(retry, range(348001, 348065)))
    print(
        len(out),
        sum(len(t) == 4 for t in out),
        [sum(len(t) == 4 and bool(t[i][1]) for t in out) for i in (2, 3)],
    )
    Path("snakeledgeretry.json").write_text(json.dumps(out) + "\n")
