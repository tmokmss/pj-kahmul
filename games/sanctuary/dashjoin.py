import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from dashside import attack
from headjoin import steps
from keymap import keyboard
from run import encode, rows, run
from snakesupply import base


def build(side, z):
    _n, _ammo, r, seq = z
    v = bytes(
        attack((8776, 8825, 1, 7) if side else (8785, 8825, 0, 7))[: 8841 * 2]
    ) + encode(seq)
    return connect(v, r)


def connect(v, r):
    x = r[3]
    speed = abs(r[5])
    x += (1 if r[5] > 0 else -1) * sum(range(speed - 51, 51, -51))
    speed = 0
    for length in range(1, 233):
        speed = max(0, speed + (85 if speed < 812 else 0) - 51)
        x -= speed if speed > 51 else 0
        stop = x - sum(range(speed - 51, 51, -51))
        if stop > 95081:
            continue
        for d in range(17):
            gap = 95081 - stop + 64 * (d + 1)
            if gap not in steps:
                continue
            b = bytearray(690)
            if r[11] == 10:
                b[1] = 2
            hop = keyboard(encode("j l2" + (" ." + str(d) if d else "") + " r2"))
            b[40 : 40 + len(hop)] = hop
            b[120 : 120 + 2 * length] = encode("l" + str(length))
            for i, key in enumerate(steps[gap]):
                b[2 * (313 + i)] = key
            return v + b + base[2 * (8933 + 345) :]


def test(case):
    side, z = case
    v = build(side, z)
    if not v:
        return
    n = z[0]
    r = next(rows(run(v[: 2 * (n + 345)], False)))
    if (r[3], r[5], r[11]) != (95081, 0, 12):
        return "miss", r[:15]
    end = next(rows(run(v, False)))
    return "ok", end[:17]


if __name__ == "__main__":
    cases = [
        (side, z)
        for side in [0, 1]
        for z in json.loads(Path(f".local/dash{side}").read_text())[1]
    ]
    with ThreadPoolExecutor(6) as pool:
        out = list(pool.map(test, cases))
    from collections import Counter

    print(Counter((r[0], r[1][1], r[1][2]) if r else None for r in out).most_common(10))
    Path(".local/dashjoin").write_text(json.dumps(list(zip(out, cases))))
