import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesapickup import offset, omit
from run import rows, run

samples = {}
for x, y, q, r in json.loads(Path("mesapickup-search.json").read_text()):
    if x < 2588 and y < 2666:
        samples.setdefault((x, y), q)
paths = [omit(q) for q in samples.values()]


def defend(q):
    n, switch, phase = q
    z = bytearray(paths[n])
    for k in range(9277, 9320):
        i = 2 * (k + offset - 8)
        z[i] = (z[i] & 115) + 4 * (k < switch) + 128 * (k % 2 == phase)
        z[i + 1] = (z[i + 1] & 127) + 128 * (k % 2 == phase)
    assert keyboard(z) == z
    return bytes(z)


def test(q):
    z = defend(q)
    r = next(rows(run(z[: 2 * (9390 + offset - 8)], False)))
    if r[7] != 47 or r[3] != 475903:
        return
    return [q, r[:15]]


if __name__ == "__main__":
    jobs = list(product(range(len(paths)), range(9277, 9321), [0, 1]))
    with ThreadPoolExecutor(3) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), {r[0][0] for r in out}, out[:1])
    Path("mesaretreat-search.json").write_text(json.dumps(out) + "\n")
