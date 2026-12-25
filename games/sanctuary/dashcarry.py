import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from dashjoin import build
from keymap import keyboard
from run import rows, run
from select_run import compact

data = json.loads(Path(".local/dashjoin").read_text())
sources = {}
seen = set()
for i, (result, case) in enumerate(data):
    if not result or case[1][0] != 8927:
        continue
    tick = result[1][2]
    if tick in seen:
        continue
    seen.add(tick)
    sources[i] = build(*case)
    if result[1][16] == 421:
        break


def shift(c):
    i, start, count, interval = c
    w = bytearray(sources[i] + bytes(220))
    for t in range(start, start + count * interval, interval):
        w[2 * t] |= 132
        w[2 * t + 1] |= 128
    return w


def test(c):
    v = shift(c)
    r = next(rows(run(v, False)))
    return -r[1], r[2], r[15], r[7], c


if __name__ == "__main__":
    cases = list(product(sources, [8940, 9020, 9130, 9530], range(1, 24), [2, 4, 6, 8]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), out[:4], sum(x[0] == -91 for x in out))
    Path(".local/dashcarry").write_text(json.dumps(out))
    if out[0][0] == -91:
        w = shift(out[0][-1])
        n = next(r[0] for r in rows(run(w)) if r[1] == 91)
        assert keyboard(w) == w
        Path("dashcarry.txt").write_text(compact(w[: 2 * n]))
