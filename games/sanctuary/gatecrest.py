import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gatedip import dip
from keymap import keyboard
from run import rows, run


def crest(q):
    i, j, n, k = q
    v = dip((i, j, n, 3, k))
    v[2 * 11660 : 2 * 11662] = bytes([65, 64, 1, 0])
    assert keyboard(v) == v
    return v


def test(q):
    v = crest(q)
    p = next(rows(run(v[: 2 * 12074], False)))
    hp = {
        int(x.split(",")[1]): int(x.split(",")[3])
        for x in p[-1].split(" |")
        if x.startswith(("322,336,", "322,368,"))
    }
    if hp.get(336, 1000) > 976:
        return
    a = list(rows(run(v[: 2 * 12074])))
    r = next((r for r in a[11700:] if r[2] == 2957), None)
    if not r:
        return
    at = {
        int(x.split(",")[1]): int(x.split(",")[3])
        for x in r[-1].split(" |")
        if x.startswith(("322,336,", "322,368,"))
    }
    return [max(at.values()), at[336], at[368], q, r[:10], hp[336], hp[368]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(
            range(11665, 11676), range(11680, 11694), [0, 3, 5, 8], [3, 4, 5]
        )
        if q[1] - q[0] >= 11
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    Path("gatecrest.json").write_text(json.dumps(out) + "\n")
    print(len(jobs), len(out), out[:2])
