import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run

v = encode(Path("dashcarry.txt").read_text())


def early(c):
    j, start, end, shift = c
    w = bytearray(v[: 2 * 8927])
    for i in range(8822, 8841):
        w[2 * i] &= 191
        w[2 * i + 1] &= 191
        if 8825 + shift <= i < 8825 + shift + j:
            w[2 * i] |= 64
            w[2 * i + 1] |= 64
    for i in range(start, end, 4):
        w[i * 2 + 1] |= 1
        w[i * 2 + 5] |= 2
    return w


def probe(c):
    w = early(c)
    r = next(rows(run(w[: 2 * 8926], False)))
    if not r[-1].startswith("WaitTicks(900,"):
        return
    n = 8926 - 299 + int(r[-1].split(")")[0].split(",")[-1])
    w = w[: n * 2]
    r = next(rows(run(w, False)))
    ammo = r[14] if r[11] == 10 else next(rows(run(w + encode("p"), False)))[14]
    return n, -ammo, r[:15], c


if __name__ == "__main__":
    cases = [
        (j, t, t + k, h)
        for j, t, k, h in product(
            range(3, 11), range(8810, 8839, 2), [4, 8, 12, 16, 20, 24], range(-2, 4)
        )
        if t + k <= 8842
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(probe, cases)))
    print(len(cases), len(out), out[:3])
    Path(".local/dashearly").write_text(json.dumps(out))
