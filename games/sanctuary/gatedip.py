import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gatephase import phase
from keymap import keyboard
from run import rows, run


def dip(q):
    i, j, n, delay, count = q
    v = phase((0, i, j, n))
    for t in range(i + delay, i + delay + count):
        v[2 * t] &= 191
        v[2 * t + 1] &= 191
    assert keyboard(v) == v
    return v


def test(q):
    v = dip(q)
    p = next(rows(run(v[: 2 * 12063], False)))
    hp = {
        int(x.split(",")[1]): int(x.split(",")[3])
        for x in p[-1].split(" |")
        if x.startswith(("322,336,", "322,368,"))
    }
    if hp.get(336, 1000) > 988:
        return
    return [max(hp.values()), hp[336], hp[368], q, p[:10]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(
            range(11666, 11676), range(11680, 11694), [0, 3, 5, 8], [1, 5, 9], [1, 2, 3]
        )
        if q[0] + q[3] + q[4] < q[1] and q[1] - q[0] >= 12
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    Path("gatedip.json").write_text(json.dumps(out) + "\n")
    print(len(jobs), len(out), out[:2])
