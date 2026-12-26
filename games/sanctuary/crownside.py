import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from pressstockcheck import best
from run import rows, run


def turn(q):
    start, end, swap = q
    v = bytearray(best)
    for i in range(13812, 13860):
        v[2 * i] = (v[2 * i] & 251) | 4 * (not start <= i < end)
        if i % 2:
            v[2 * i + 1] = (v[2 * i + 1] & 252) + (
                (1 if i % 4 == 1 else 2) if i < swap else 0
            )
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = turn(q)
    r = next(rows(run(v[: 2 * 13886], False)))
    if r[-1].startswith("WaitTicks(900,"):
        return [int(r[-1].split(",")[2].split(")")[0]), q, r[:15]]


if __name__ == "__main__":
    assert turn((13828, 13836, 13852)) == best
    jobs = [
        q
        for q in product(
            range(13814, 13837, 2), range(13822, 13847, 2), range(13836, 13861, 4)
        )
        if q[0] < q[1]
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] < 299 for r in out), out[:1])
    Path("crownside-search.json").write_text(json.dumps(out) + "\n")
