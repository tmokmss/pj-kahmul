import json
from concurrent.futures import ThreadPoolExecutor
from itertools import pairwise, product
from pathlib import Path

from speedlimits import encode, keyboard, rows, run, v


def build(c):
    i, n, t, k = c
    keys = encode(f"jo . ujo{n} . rjo{t} .")
    a = i + len(keys) // 2
    w = bytearray(v)
    w[2 * i : 2 * a] = keys
    for j in range(a, 10627):
        w[2 * j] = (
            (w[2 * j] & 128) | 64 | (4 if j < a + 2 else 0) | (1 if j >= a + k else 0)
        )
        w[2 * j + 1] |= 64
    assert keyboard(w) == w
    return w


def test(c):
    r = next(rows(run(build(c)[:21340], False)))
    if r[15] < 1184 and r[16] >= 421:
        return r[15], c


if __name__ == "__main__":
    cases = list(
        product(range(10549, 10562, 2), range(3, 13), range(1, 6), range(10, 27, 3))
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    Path(".local/speedlift").write_text(json.dumps(out))
    print(len(cases), len(out), out[:4], flush=True)
    res = []
    for hp, c in out:
        a = list(rows(run(build(c))))
        p, q = max(pairwise(a[c[0] : 10631]), key=lambda x: abs(x[1][3] - x[0][3]))
        if abs(q[3] - p[3]) > 1535:
            res.append([hp, c, p[:11], q[:11], a[10630][:17], a[-1][:17]])
            if len(res) >= 3:
                break
    print(res)
    Path("speedlift.json").write_text(
        json.dumps({"total": len(cases), "hits": len(out), "examples": res}, indent=1)
        + "\n"
    )
