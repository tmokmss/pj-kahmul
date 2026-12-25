import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from gatestair import stairs
from phaseproof import new
from run import rows, run


def landing(c):
    v = stairs(c)
    a = list(rows(run(v[:7010])))
    t = next((r[0] for r in a[3460:] if r[8] == 50 and r[4] == 40960), None)
    if not t:
        return
    start = next(r[0] for r in a[3450:] if re.search(r"322,1648,56,\d+,2", r[-1]))
    x = a[t][3]
    return start, t, x, a[t][5], c


def join(z):
    start, t, x, _s, c = z
    v = stairs(c)
    j = max(t, t + round((x - 961320) / 798))
    return (
        v[: 2 * t]
        + bytes([1, 0]) * (j - t)
        + new[6988 : 2 * (3740 + start - 3500 + 3494 - j)]
        + new[7480:]
    )


def test(z):
    v = join(z)
    d = 3500 - z[0]
    a = next(rows(run(v[: 2 * (3847 - d)], False)))
    if (
        a[7] >= 19
        and "322,1584,200," in a[-1]
        and re.search("322,1584,200,\\d+,2", a[-1])
    ):
        r = next(rows(run(v, False)))
        return -r[1], r[2], a[3], a[4], z


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = [
        c
        for _, x, y, h, f, c in json.loads(Path(".local/gatestair").read_text())
        if h == 40 and f == 50 and y == 40960
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(landing, cases)))
        print(len(cases), len(out), out[:2], flush=True)
        Path(".local/gateland").write_text(json.dumps(out))
        hits = sorted(filter(None, pool.map(test, out)))
    print(len(hits), hits[:2])
    Path(".local/gatehits").write_text(json.dumps(hits))
