import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from speedattack import attack, contacts
from speedlimits import keyboard, rows, run


def coast(c):
    i, k, off, d = c
    w = attack((i, 0, 1))
    t = contacts[i][1]
    for j in range(t + 1, 10627):
        w[2 * j] = (
            (w[2 * j] & 128) | 64 | (4 if j < t + off else 0) | (d if j > t + k else 0)
        )
        w[2 * j + 1] |= 64
    assert keyboard(w) == w
    return w


def test(c):
    w = coast(c)
    r = next(rows(run(w[:21260], False)))
    if r[0] != 10630 or r[7] == 0:
        return
    s = next(rows(run(w[:21340], False)))
    return [s[15], c, r[:17], s[:17]]


if __name__ == "__main__":
    candidates = [i for i, (_, t) in enumerate(contacts) if t > 10520]
    cases = list(product(candidates, range(2, 51, 3), [2, 27, 49], [1, 2]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    Path(".local/speedcoast").write_text(json.dumps(out))
    near = [
        x for x in out if abs(x[2][3] - 186460) < 8192 and abs(x[2][4] - 65506) < 8192
    ]
    summary = {
        "total": len(cases),
        "alive": len(out),
        "near": len(near),
        "best": out[:2],
    }
    print(summary)
    Path("speedcoast.json").write_text(json.dumps(summary, indent=1) + "\n")
