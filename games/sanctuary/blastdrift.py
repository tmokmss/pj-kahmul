import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from detach import off, on
from keymap import keyboard
from run import encode, rows, run

base = encode(Path("orbitshift.txt").read_text())


def fly(q):
    j, t, h, d = q
    v = bytearray(base[: 2 * 7736])
    for i in range(7736, t + h):
        x = 1 + 64 * (j <= i < 7752 or t <= i) + 128 * (i % 2 and i < 7761)
        v += bytes((x, x & 192))
    v[-2] |= 32
    v[-1] |= 16
    v += off + keyboard(encode("l li")) + on
    v += encode("lq")
    return bytes(v) + encode("l") * (d - 1) + encode("djo")


def test(q):
    v = fly(q)
    r = next(rows(run(v + encode("d35"), False)))
    if (
        r[7] == 18
        and 1571 * 512 <= r[3] <= 1596 * 512
        and r[10] & 8
        and r[11] == 1
        and r[4] > 140 * 512
    ):
        return [r[4], q, r[:15]]


if __name__ == "__main__":
    jobs = list(
        product(range(7737, 7752), range(7753, 7757), range(1, 10), range(13, 24))
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("blastdrift-search.json").write_text(json.dumps(out) + "\n")
