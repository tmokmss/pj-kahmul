import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from archpixel import coast
from keymap import keyboard
from run import rows, run
from select_run import compact

base = coast(json.loads(Path("archpixel-search.json").read_text())[2][2])


def brake(q):
    start, turn, back = q
    z = bytearray(base)
    for i in range(10318, 10375):
        z[2 * i] = (z[2 * i] & 252) | (0 if i < start else 2 if turn <= i < back else 1)
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = brake(q)
    a = list(rows(run(z[:20964]).split("@ 10330 ", 1)[1]))
    hits = [r[2] for r in a if r[9] == 128]
    if a[-1][7] != 34 or a[-1][3] > 380 * 512:
        return
    r = next(rows(run(z, False)))
    return [-r[1], r[2], q, hits, a[-1][:15], r[:19]]


if __name__ == "__main__":
    assert brake((10322, 10342, 10360)) == base
    jobs = list(product(range(10320, 10326), range(10339, 10348), range(10356, 10365)))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    Path("archshock-search.json").write_text(json.dumps(out) + "\n")
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:1])
    if out and out[0][0] == -91:
        Path("archshock.txt").write_text(compact(brake(out[0][2])))
