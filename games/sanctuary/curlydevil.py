import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlyrapidjoin import join, keyboard, new, rows, run

base = join((16583, 16623, "122"))
offset = (len(base) - len(new)) // 2


def change(q):
    i, d = q
    v = bytearray(base)
    k = 2 * (i + offset)
    v[k] = (v[k] & 115) | d
    v[k + 1] = (v[k + 1] & 127) | (d & 128)
    return bytes(v)


def test(q):
    v = change(q)
    r = next(rows(run(v[: 2 * (offset + 16914)], False)))
    if r[7] < 14 or not r[9]:
        return
    a = list(rows(run(v)))
    p = next((x[:19] for x in a if x[1] == 87 and x[16] == 400), None)
    return [-a[-1][1], -int(bool(p)), -r[7], q, r[:17], p, a[-1][:17]]


if __name__ == "__main__":
    assert keyboard(base) == base
    jobs = [
        q for q in product(range(16629, 16903), [0, 128, 132, 136]) if change(q) != base
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(bool(r[5]) for r in out), out[:1])
    Path("curlydevil.json").write_text(json.dumps(out) + "\n")
