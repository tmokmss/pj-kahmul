import json
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from headgreen import change
from run import rows, run
from select_run import compact


def switch(c):
    z, t, k, d = c
    b = change(z)
    b[2 * t + 1] = d
    b[2 * (t + k) + 1] = 3 - d
    return b


def test(c):
    b = switch(c)
    r = next(rows(run(b[:20626], False)))
    if r[7]:
        hp = sum(
            max(int(i) - 899, 0) for i in re.findall(r"\|342,\d+,\d+,(\d+),", r[-1])
        )
        return hp, r[16], -r[7], r[12], c


if __name__ == "__main__":
    a = json.loads(Path(".local/headgreen").read_text())
    unique = {}
    for z in a:
        key = tuple(z[-1][0][-1]), z[3], z[-1][1] // 15
        unique.setdefault(key, z[-1])
    cases = []
    for z in unique.values():
        b = change(z)
        t = next(
            (
                r[0]
                for r in rows(run(b[:20336]))
                if r[0] > 10100 and r[11] == 12 and r[12] > 1
            ),
            None,
        )
        if t:
            cases.extend(product([z], range(t - 6, t - 1), range(1, 8), [1, 2]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[1] for z in out), out[:2], flush=True)
    Path(".local/headxp").write_text(json.dumps(out))
    for v in out:
        if v[0]:
            break
        b = switch(v[-1])
        r = next(rows(run(b, False)))
        if r[1] == 91:
            print(r[2], v)
            Path("headxp.txt").write_text(compact(b))
            break
