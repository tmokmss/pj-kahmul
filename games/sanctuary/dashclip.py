import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from dashbridge import entries, link
from keymap import keyboard
from run import rows, run
from select_run import compact

starts = [
    r[-1] for r in json.loads(Path(".local/dashbridge").read_text()) if r[0] == -91
]


def clip(c):
    i, b, e, off = c
    t = entries[starts[i][0]][0] - 8933
    w = link(starts[i])
    for j in [10633, 10667]:
        w[2 * (j + t) + 1] &= 252
    w[2 * (b + t) + 1] |= 1
    w[2 * (e + t) + 1] |= 2
    for j in range(10620 + t - off, 10620 + t):
        w[2 * j] &= 127
        w[2 * j + 1] &= 127
    return w


def test(c):
    r = next(rows(run(clip(c), False)))
    return -r[1], r[2], -r[7], c


if __name__ == "__main__":
    cases = list(
        product(
            [0, 1, 3, 5],
            range(10630, 10636),
            range(10655, 10670, 2),
            [0, 2, 5, 8, 12, 15, 20, 26],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(r[0] == -91 for r in out), out[:3])
    Path(".local/dashclip").write_text(json.dumps(out))
    if out[0][0] == -91 and out[0][1] < 6394:
        w = clip(out[0][-1])
        n = next(r[0] for r in rows(run(w)) if r[1] == 91)
        assert keyboard(w) == w
        Path("dashclip.txt").write_text(compact(w[: n * 2]))
