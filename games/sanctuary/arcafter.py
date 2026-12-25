import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arcfire import w
from arcturn import turn
from run import rows, run


def resume(c):
    r, u, f, s, delay = c
    v = turn((r, u, f, s))
    t = next(
        p[0] for p in rows(run(v[:11200])) if p[0] > 5300 and p[-1].startswith("Ended")
    )
    return v[: t * 2] + w[2 * 5573 : 2 * 5575] + bytes([65, 64]) * delay + w[
        2 * 5575 :
    ], t


def check(c):
    v, t = resume(c)
    p = next(rows(run(v[: 2 * (t + 23)], False)))
    bombs = {
        int(s.split(",")[1]): int(s.split(",")[3])
        for s in p[-1].split("|")
        if s.startswith("322,")
    }
    if bombs[336] > 968 or bombs[368] > 968:
        return
    a = list(rows(run(v[:12100])))
    onset = next(
        p[2]
        for p in a[5200:]
        if "322,336,184," in p[-1]
        and any(
            s.startswith("322,336,184,") and s.strip().endswith(",2")
            for s in p[-1].split("|")
        )
    )
    passed = next((p[2] for p in a[t:] if p[3] < 320 * 512), 9999)
    return onset, passed, t, c, a[-1][:8]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = list(
        product(
            range(5210, 5216),
            range(2, 5),
            range(5208, 5215),
            range(5216, 5220),
            range(3),
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(check, cases)))
    print(len(cases), len(out), out[:2], sorted(out, key=lambda x: x[1])[:2])
    Path(".local/arcafter").write_text(json.dumps(out))
