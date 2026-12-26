import json
import re
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownpulse import v
from keymap import keyboard
from run import rows, run
from select_run import compact
from winglift import lift


def test(q):
    z = lift(q, v, 14516)
    r = next(rows(run(z[: 2 * 14952], False)))
    if r[16] != 400 and r[16] != 401:
        hp = [int(x) for x in re.findall(r"\|342,\d+,\d+,(\d+)", r[-1])]
        if len(hp) != 8 or max(hp) >= 900:
            return
        return [99999, q, r[:19], []]
    a = next(
        p for p in rows(run(z[: 2 * 14953]).split("@ 14920 ", 1)[1]) if p[16] == 400
    )
    w = z[: 2 * 15100] + z[2 * (15100 + 14953 - a[0]) :]
    assert keyboard(w) == w
    p = next(rows(run(w, False)))
    return [a[0], q, a[:19], p[:19]]


if __name__ == "__main__":
    jobs = [
        (s, e, j, f)
        for s, e, j in product(range(403, 413), range(406, 416), range(401, 408))
        if j < s < e
        for f in range(s + 1, e + 1)
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] < 14953 for x in out), out[:1])
    Path("orbitlift-search.json").write_text(json.dumps(out) + "\n")
    for i, q, _, p in out:
        if p and p[1] == 91:
            z = lift(q, v, 14516)
            Path("orbitlift.txt").write_text(
                compact(z[: 2 * 15100] + z[2 * (15100 + 14953 - i) :])
            )
            break
