import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from bypasspilot import prefixes, trial
from gateproof import best
from run import encode, rows, run
from seamfall import aligned
from seamglide import glide


def test(c):
    if isinstance(c, int):
        return c, *[next(rows(run(v, False, seed=c)))[:8] for v in (best, aligned)]
    x, y, z = c
    v = bytearray(aligned)
    w = bytearray(aligned)
    for i in range(4313, 4371):
        v[2 * i] = v[2 * i] & 191 | 64 * (
            i < 4326 + x or 4337 + y <= i and i != 4367 + z
        )
    for i in range(6288, 6358):
        w[2 * i] = w[2 * i] & 252 | (
            2 if 6293 + x <= i < 6334 + y else 1 if i >= 6349 + z else 0
        )
    if c == (0, 0, 0):
        assert v == w == aligned
    return c, *[next(rows(run(q, False)))[:8] for q in (v, w)]


def pilot(seed):
    _, _, (entry, used, s) = trial(seed)
    head = encode(prefixes[1] + s)
    out = []
    for v, t in [(best, 4418), (aligned, 4393)]:
        b = head + v[6358:]
        i = len(head) + 2 * (t - 3179)
        if used is not None:
            b = b[:i] + encode("l") + b[i + 434 :]
        a = list(rows(run(b, seed=seed)))
        out.append(
            [
                a[i // 2][:9] if len(a) > i // 2 else None,
                a[-1][:8],
                min((r[3] for r in a if r[1] == 82), default=None),
                next((r[2] for r in a if r[1] == 82 and r[3] <= 1420 * 512), None),
            ]
        )
    return seed, entry, used, *out


if __name__ == "__main__":
    assert aligned == encode(Path("seamfall.txt").read_text())
    assert glide((13, 20, -3, 1)) == aligned[:8786]
    test((0, 0, 0))
    with ThreadPoolExecutor(5) as pool:
        checks = list(pool.map(test, product(range(-2, 3), repeat=3)))
        seeds = list(pool.map(test, range(204001, 204129)))
        adaptive = list(pool.map(pilot, range(205001, 205065)))
    print([Counter(r[j][2] for r in checks if r[j][1] == 91) for j in [1, 2]])
    print(Counter((x[1], y[1]) for _, x, y in seeds))
    print(
        Counter(
            (bool(x[0]), bool(y[0]), x[1][1], y[1][1]) for _, _, _, x, y in adaptive
        )
    )
    print(Counter(x[0][2] - y[0][2] for _, _, _, x, y in adaptive if x[0] and y[0]))
    Path("seamproof.json").write_text(
        json.dumps({"checks": checks, "seeds": seeds, "adaptive": adaptive}) + "\n"
    )
