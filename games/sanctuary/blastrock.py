import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from blastcause import fast
from run import rows, run


def move(c):
    v = bytearray(fast)
    if len(c) == 2:
        start, stop = c
        for i in range(2349, 2416):
            v[2 * i] = (v[2 * i] & ~64) + 64 * (start <= i < stop)
    else:
        t, h, j = c
        for i in range(1595, 1720):
            v[2 * i] = (v[2 * i] & ~64) + 64 * (
                i == t or t + 2 <= i < t + 2 + h or i == j or i >= j + 2
            )
    return v


def test(c):
    v = move(c)
    r = next(rows(run(v[:6358], False)))
    if r[1] != 82:
        return
    t = next(x[0] for x in rows(run(v[:6358])) if x[1] == 82)
    a = next(rows(run(v[: 2 * t] + fast[6358:], False)))
    return -a[1], t, r[7], a[2], c


if __name__ == "__main__":
    assert move((1604, 50, 1703)) == move((2351, 2398)) == fast
    with ThreadPoolExecutor(6) as pool:
        out = []
        for cases in [
            product(range(2349, 2360), range(2388, 2407)),
            product(range(1595, 1610), [36, 42, 46, 48, 50], range(1693, 1711)),
        ]:
            data = sorted(filter(None, pool.map(test, cases)))
            print(
                len(data), data[:2], min((x[1] for x in data), default=None), flush=True
            )
            out.append(data)
    Path("blastrock.json").write_text(json.dumps(out) + "\n")
