import json
import os
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gatevolley import rise
from keymap import keyboard
from run import rows, run


def burst(q):
    start, up, i, j = q
    v = rise((start, up))
    for t in i, j:
        k = t + 4 * (t >= 11640 + start + up)
        v[2 * k] |= 128
        v[2 * k + 1] |= 128
    assert keyboard(v) == v
    return v


def test(q):
    v = burst(q)
    p = next(rows(run(v[: 2 * 11715], False)))
    hp = {
        int(x.split(",")[1]): int(x.split(",")[3])
        for x in p[-1].split(" |")
        if x.startswith(("322,336,", "322,368,"))
    }
    return [max(hp.values()), hp[336], hp[368], q, p[:9]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (s, u, i, j)
        for (s, u), p in json.loads(Path("gatevolley.json").read_text())
        if 168 <= p[4] // 512 <= 173
        for i, j in product(range(11640 + s + u, 11668), range(11670, 11687))
        if j - i >= 12
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    Path("gateburst.json").write_text(json.dumps(out) + "\n")
    print(len(out), out[:1])
