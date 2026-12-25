import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastcarry import carry
from blastrock import fast
from run import rows, run
from select_run import compact

starts = [fast, carry((2407, 2435, 2451))]


def move(c):
    k, j, h, end = c
    v = bytearray(starts[k][:6358])
    for i in range(2625, 2703):
        v[2 * i] = (v[2 * i] & 128) + (
            66 if j <= i < j + h or j + h + 3 <= i < end else 2 if i < end + 3 else 8
        )
    return v


def test(c):
    v = move(c)
    r = next(rows(run(v, False)))
    if r[1] != 82 or r[2] >= 1830:
        return
    t = next(x[0] for x in rows(run(v)) if x[1] == 82)
    e = next(rows(run(v[: 2 * t] + fast[6358:], False)))
    return -e[1], e[2], t, r[7], c


if __name__ == "__main__":
    assert move((0, 2626, 6, 2679)) == fast[:6358]
    cases = list(product(range(2), range(2625, 2632), range(1, 10), range(2670, 2688)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(x[0] == -91 for x in out), out[:3])
    Path(".local/rockdoor").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        _, _, t, _, c = out[0]
        Path("rockdoor.txt").write_text(compact(move(c)[: 2 * t] + fast[6358:]))
