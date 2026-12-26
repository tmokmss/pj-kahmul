import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from mesacross import trial
from mesalate import route, shoot
from run import rows, run


def outcome(a, t):
    hit = next(
        (r[2] - t for r in a if re.search(r"\|322,672,200,\d+,2\b", r[-1])), None
    )
    passed = next(
        (r[2] - t for r in a if r[1] == 82 and r[3] < 640 * 512 and r[7] > 0), None
    )
    return [hit, passed, a[-1][:15]]


def compare(s):
    d = trial(s)
    if len(d) == 3:
        return [s, None]
    z = route(d)
    a = list(rows(run(z, seed=s)))
    hit = next((r[2] for r in a if re.search(r"\|322,864,184,\d+,2\b", r[-1])), None)
    if hit is None:
        return [s, d[2]]
    state = next((r for r in a if r[2] == hit + 241 and r[1] == 82), None)
    if state is None or state[11] != 12:
        return [s, d[2], hit]
    start = state[0] + 6
    v = shoot(z, start, (2, 4))
    b = list(rows(run(v, seed=s)))
    assert a[: state[0] + 1] == b[: state[0] + 1]
    return [s, d[2], hit, state[:15], outcome(a, hit), outcome(b, hit)]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(3) as pool:
        out = list(pool.map(compare, range(302001, 302065)))
    ok = [d for d in out if len(d) == 6]
    print(len(ok), [(d[0], d[4][:2], d[5][:2]) for d in ok])
    Path("mesalatetest.json").write_text(json.dumps(out) + "\n")
