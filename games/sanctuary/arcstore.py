import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from arcphase import compact, keyboard, phase, rows, run, w


def store(c):
    t, x, i, h, a = c
    v = phase(x)[: 2 * t] + w[2 * 6179 :] + bytes(200)
    j = i + t - 6179
    v[2 * j - 1] |= 1
    v[2 * j - 2] &= 127
    v[2 * j - 1] &= 127
    v[2 * j] |= 128 + a
    v[2 * j + 1] |= 128
    v[2 * (j + h) + 1] |= 2
    assert keyboard(v) == v
    return v


def test(c):
    p = next(rows(run(store(c), False)))
    return -p[1], p[2], c, p[0], p[7]


if __name__ == "__main__":
    cases = [
        (6170, (4, 6064, 5, 6115), i, h, a)
        for i, h, a in product(
            [*range(7616, 7717), *range(8716, 8780)], range(1, 4), [0, 4]
        )
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(r[0] == -91 for r in out), out[:4])
    Path(".local/arcstore").write_text(json.dumps(out))
    if out[0][0] == -91:
        _, _, case, n, _ = out[0]
        v = store(case)
        end = next(p[0] for p in rows(run(v)) if p[1] == 91)
        Path("arcstore.txt").write_text(compact(v[: 2 * end]))
