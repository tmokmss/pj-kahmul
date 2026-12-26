import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownstreamcheck import best
from crownstreamlast import last
from run import rows, run

base = last((15293, 4, 1))


def walk(q):
    a, b, c = q
    v = bytearray(base[: 2 * 15690] + best[2 * 15695 :] + bytes(100))
    for i in range(15696, 15845):
        j = 2 * (i - 6)
        v[j] = (v[j] & 252) | (2 if a <= i < b else 1 if b <= i < c else 0)
    return bytes(v)


def test(q):
    v = walk(q)
    r = next(rows(run(v, False)))
    return [r[1] != 91, r[2] if r[1] == 91 else r[15], q, r[:17]]


if __name__ == "__main__":
    jobs = list(
        product(range(15706, 15727, 2), range(15780, 15800, 2), range(15820, 15841, 2))
    )
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(not t[0] for t in out), out[:1])
    Path("crownstreamwalk.json").write_text(json.dumps(out) + "\n")
