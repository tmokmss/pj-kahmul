import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from detachshaft import best, shaft, w
from detachstair import step
from keymap import keyboard
from run import encode, rows, run

fast = encode(Path("detachshaft.txt").read_text())


def seed(s):
    out = []
    for b in [w, best, fast]:
        a = list(rows(run(b[:4400], seed=s)))
        out.append(
            [
                next((r[2] for r in a if r[1] == 81), None),
                next(rows(run(b, False, seed=s)))[:8],
            ]
        )
    return out


def test(c):
    j, x, y, z = c
    if j == 0:
        b = step((0, 250 + x, 3 + y, 72 + z))[:1146] + best[1146:]
    else:
        b = shaft((29 + x, 58 + y, 36 + z - y)) + w[1706:]
    return [c, next(rows(run(b, False)))[:9]]


if __name__ == "__main__":
    assert fast == keyboard(fast) == shaft((29, 58, 36)) + w[1706:]
    assert best == keyboard(best) == step((0, 250, 3, 72))[:1146] + best[1146:]
    with ThreadPoolExecutor(5) as pool:
        out = list(
            pool.map(test, product(range(2), range(-2, 3), range(-2, 3), range(-2, 3)))
        )
        seeds = dict(zip(range(237001, 237065), pool.map(seed, range(237001, 237065))))
    Path("detachcheck.json").write_text(
        json.dumps({"timing": out, "seeds": seeds}) + "\n"
    )
