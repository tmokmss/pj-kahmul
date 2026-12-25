import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from dashearly import early
from dashjoin import connect
from keymap import keyboard
from run import rows, run
from select_run import compact

entries = json.loads(Path(".local/dashearly").read_text())


def link(c):
    i, t, k = c
    n, _, r, p = entries[i]
    w = connect(early(p)[: n * 2], r)
    if not w:
        return
    for j in range(n + 12, n + 12 + t * 6, 6):
        w[j * 2] |= 128 + k
        w[j * 2 + 1] |= 128
    return w + bytes(250)


def trial(c):
    w = link(c)
    if not w:
        return
    r = next(rows(run(w, False)))
    return -r[1], -r[16], r[15], r[2], c


if __name__ == "__main__":
    cases = [(i, 0, 4) for i in range(len(entries))]
    cases.extend(
        (i, t, k)
        for i, (n, a, r, p) in enumerate(entries)
        if a == -25 or n == 8921
        for t in range(1, 10)
        for k in [0, 4]
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(trial, cases)))
    print(len(out), out[:4])
    Path(".local/dashbridge").write_text(json.dumps(out))
    if out[0][0] == -91:
        w = link(min((r for r in out if r[0] == -91), key=lambda r: r[3])[-1])
        n = next(r[0] for r in rows(run(w)) if r[1] == 91)
        assert keyboard(w) == w
        Path("dashbridge.txt").write_text(compact(w[: n * 2]))
