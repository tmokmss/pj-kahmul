import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arcearly import change, compact, keyboard, rows, run, w

base = change(((3, 1, 1, 5592), 5922, 12))


def phase(c):
    offset, start, height, end = c
    v = base.copy()
    for i in range(6008, 6166):
        j = 2 * i
        k = 2 * (i - offset)
        v[j] = (v[j] & 3) | (base[k] & 140)
        v[j + 1] = base[k + 1] & 131
        if start <= i < start + height or start + height < i < end:
            v[j] |= 64
            v[j + 1] |= 64
    assert keyboard(v) == v
    return v


def test(c):
    v = phase(c)
    p = next(rows(run(v, False)))
    if p[16] != 501:
        return
    t = next(r[0] for r in rows(run(v)) if r[16] == 501)
    q = next(rows(run(v[: 2 * t] + w[2 * 6179 :] + bytes(200), False)))
    return -q[1], q[2], t, c, q[0]


if __name__ == "__main__":
    cases = list(
        product(
            range(-6, 5), range(6052, 6067, 2), range(1, 8, 2), range(6109, 6126, 3)
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(r[0] == -91 for r in out), out[:4])
    Path(".local/arcphase").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        _, _, t, c, n = out[0]
        Path("arcphase.txt").write_text(
            compact((phase(c)[: 2 * t] + w[2 * 6179 :])[: 2 * n])
        )
