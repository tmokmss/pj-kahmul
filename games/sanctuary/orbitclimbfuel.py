import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from orbitclimbcut import climb
from run import rows, run


def fuel(q):
    params, stop = q
    n = params[1]
    z = bytearray(climb(params))
    for k in range(15214, 15229):
        for j in (0, 1):
            i = 2 * (k - n) + j
            z[i] = (z[i] & 191) | 64 * (k < stop)
    return bytes(z)


def test(q):
    n = q[0][1]
    z = fuel(q)
    r = next(rows(run(z[: 2 * (15319 - n)], False)))
    if r[7] == 0:
        return
    hp = [
        max(0, int(k) - 899) for k in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21\b", r[-1])
    ]
    return [sum(hp), -r[7], q, r[:19], hp]


if __name__ == "__main__":
    inputs = json.loads(Path("orbitclimbcut.json").read_text())
    jobs = [
        (q, k)
        for _, _, q, r, _ in inputs
        for k in {15229, 15218, max(15214, min(15229, 15206 + r[8]))}
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("orbitclimbfuel.json").write_text(json.dumps(out) + "\n")
