import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from dropcenter import new
from keymap import keyboard
from run import encode, rows, run


def spray(q):
    start, stop, mask = q
    z = bytearray(new[: start * 2])
    for k in range(start, stop):
        if mask >> (k % 4) & 1:
            j = new[2 * k] & 64
            z += keyboard(bytes([161 + j, 0]) + encode("jo e" if j else ". e"))
        else:
            z += new[k * 2 : k * 2 + 2]
    z += new[2 * stop :]
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = spray(q)
    off = len(z) - len(new)
    r = next(rows(run(z[: 18156 + off], False)))
    if r[2] != 2502 or r[7] < 47 or r[5] != -1535:
        return
    t = next(rows(run(z[: 18212 + off], False)))
    return [t[3], q, r[:15], t[:15]]


if __name__ == "__main__":
    jobs = [
        (i, j, m)
        for i, j, m in product(range(8802, 8832, 2), range(8806, 8834, 3), range(1, 16))
        if i < j
    ]
    jobs += list(product(range(9052, 9058), [9058, 9059], range(1, 16)))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("mesafront-search.json").write_text(json.dumps(out) + "\n")
