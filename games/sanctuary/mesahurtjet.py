import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from crownalignseed import best
from keymap import keyboard
from run import rows, run


def hurt(q):
    cut, start, phase = q
    v = bytearray(best)
    for i in range(9314, 9350):
        v[2 * i] = 1 | 64 * (i >= start) | 128 * (i % 2 == phase)
        v[2 * i + 1] = v[2 * i] & 192
    v[2 * cut] |= 160
    v[2 * cut + 1] |= 144
    v[2 * cut + 2 : 2 * cut + 2] = bytes((0, 0, 0, 8))
    return bytes(v)


def test(q):
    v = hurt(q)
    assert keyboard(v) == v
    r = next(rows(run(v[: 2 * 9345], False)))
    if r[7] < 30:
        return
    return [r[3] + abs(r[4] - 192 * 512), q, r[:15]]


if __name__ == "__main__":
    jobs = [
        q for q in product(range(9314, 9335), range(9319, 9343), [0, 1]) if q[0] < q[1]
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(
        len(jobs),
        len(out),
        sum(t[2][3] <= 1120 * 512 and t[2][4] <= 193 * 512 for t in out),
        out[:1],
    )
    Path("mesahurtjet.json").write_text(json.dumps(out) + "\n")
