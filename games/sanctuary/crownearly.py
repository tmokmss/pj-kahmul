import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crowncast import cast, compact, keyboard, rows, run

src = cast(0)


def swap(q):
    i, j, h, l = q
    z = bytearray(src)
    for k in range(14750, 14896):
        z[2 * k + 1] = (z[2 * k + 1] & 252) + (k in (i, h)) + 2 * (k in (j, l))
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = swap(q)
    r = next(rows(run(z[: 2 * 14947], False)))
    if r[16] != 400:
        return
    e = next(rows(run(z, False)))
    return [-e[1], e[2], q, r[:17], e[:17]]


if __name__ == "__main__":
    assert swap((14761, 14773, 14878, 14881)) == src
    jobs = [
        (i, j, h, l)
        for i, j, h, l in product(
            range(14759, 14764),
            range(14770, 14776),
            range(14875, 14882),
            range(14879, 14886),
        )
        if h < l
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("crownearly-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("crownearly.txt").write_text(compact(swap(out[0][2])))
