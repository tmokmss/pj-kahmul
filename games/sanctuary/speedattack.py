import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from speedlimits import keyboard, rows, run, v
from speedplatform import flight

contacts = [
    (c, b[0])
    for d, c, a, b in json.loads(Path(".local/speedplatform").read_text())
    if d > 1535
]


def attack(c):
    i, k, keep = c
    a, t = contacts[i]
    w = bytearray(v)
    w[: 2 * t] = flight(a)[: 2 * t]
    if not keep:
        w[2 * t - 2 : 2 * t] = bytes(2)
    for j in range(t, 10627):
        w[2 * j] = w[2 * j] & 128
        w[2 * j + 1] &= 128
        if j == t:
            continue
        if j <= t + 45:
            w[2 * j] |= 68
            w[2 * j + 1] |= 64
        if j >= t + 1 + k:
            w[2 * j] |= 1 if j < t + 1 + k + 24 else 2
    assert keyboard(w) == w
    return w + bytes(300)


def test(c):
    w = attack(c)
    r = next(rows(run(w[:21260], False)))
    if r[0] < 10630 or not r[7]:
        return [c, r[:17], None]
    return [c, r[:17], next(rows(run(w, False)))[:17]]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = list(
            pool.map(test, product(range(len(contacts)), [0, 12, 24, 36, 48], [0, 1]))
        )
    Path(".local/speedattack").write_text(json.dumps(out))
    summary = []
    for keep in (0, 1):
        results = [x for x in out if x[0][-1] == keep]
        alive = [x for x in results if x[2]]
        near = [
            x
            for x in alive
            if abs(x[1][3] - 186460) < 8192 and abs(x[1][4] - 65506) < 8192
        ]
        best = sorted(alive, key=lambda x: (-x[2][1], x[2][15], x[2][2]))[:2]
        summary.append(
            {
                "keep": keep,
                "total": len(results),
                "alive": len(alive),
                "near": len(near),
                "clear": sum(x[2][1] == 91 for x in alive),
                "best": best,
            }
        )
    print(summary)
    Path("speedattack.json").write_text(json.dumps(summary, indent=1) + "\n")
