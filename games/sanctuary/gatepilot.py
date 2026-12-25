import json
import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from bypasspilot import prefixes, trial
from gateproof import best, new
from run import encode, rows, run


def test(seed):
    _, _, (entry, used, s) = trial(seed)
    head = encode(prefixes[1] + s)
    out = []
    for v, d in [(new, 0), (best, 16)]:
        b = head + v[6358:]
        if used is not None:
            i = len(head) + 2 * (4434 - d - 3179)
            b = b[:i] + encode("l") + b[i + 434 :]
        r = next(rows(run(b[: len(head) + 2 * (321 - d)], False, seed=seed)))
        m = re.search(r"322,1648,56,(\d+),(\d+)", r[-1])
        e = next(rows(run(b, False, seed=seed)))
        out.append([r[:15], m.groups() if m else None, e[:8]])
    return seed, entry, used, *out


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(5) as pool:
        data = list(pool.map(test, range(201001, 201065)))
    print(
        Counter(
            (e[1], a[1] and a[1][1], b[1] and b[1][1], a[2][1], b[2][1])
            for _, e, _, a, b in data
        )
    )
    print(Counter(a[0][2] - b[0][2] for _, _, _, a, b in data))
    Path("gatepilot.json").write_text(json.dumps(data) + "\n")
