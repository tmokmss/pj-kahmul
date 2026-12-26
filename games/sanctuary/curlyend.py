import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlyturn import offset, rows, run, turn
from keymap import keyboard

bases = [turn(t[2]) for t in json.loads(Path("curlyturn.json").read_text())[:3]]


def end(q):
    b, i, d, sw = q
    v = bytearray(bases[b])
    v[2 * (offset + 17687) + 1] &= 254
    k = 2 * (offset + i)
    v[k:k] = bytes([d | 128, 128 | (d & 64), d, d & 64])
    v[2 * (offset + sw) + 1] |= 1
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    w = end(q)
    r = next(rows(run(w[: 2 * (17806 + offset)], False)))
    if r[7] == 0:
        return
    return [r[15], q, r[:19]]


if __name__ == "__main__":
    jobs = list(
        product(
            range(3),
            [17682, 17687, 17689, 17694, 17697, 17700],
            [0, 1, 2, 65, 66],
            range(17685, 17697),
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("curlyend.json").write_text(json.dumps(out) + "\n")
