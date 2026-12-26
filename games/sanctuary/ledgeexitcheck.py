import json
import os
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gapfallcheck import checkpoints
from keymap import keyboard
from ledgeexit import exit_keys
from ledgehop import hop, winner
from run import encode, rows, run

record = encode(Path("ledgeexit.txt").read_text())


def timing(c):
    j, k, n = c
    b = (
        hop((j, 1, 5, k))[: 2 * 8205]
        + winner[8214 * 2 : 2 * (8431 + n)]
        + winner[8466 * 2 :]
    )
    return b[: 2 * (10606 + n - 32)] + winner[2 * 10617 :]


def test(c):
    return [c, next(rows(run(timing(c), False)))[:15]]


def seed(s):
    return [next(rows(run(b, False, seed=s)))[:15] for b in (winner, record)]


if __name__ == "__main__":
    assert (
        record
        == keyboard(record)
        == exit_keys(((0, 0, 32), 10606))
        == timing((8162, 8187, 32))
    )
    assert all(x & 3 != 3 and x & 12 != 12 for x in record[::2])
    seeds = range(259001, 259065)
    with ThreadPoolExecutor(4) as pool:
        times = list(
            pool.map(test, product(range(8160, 8165), range(8185, 8190), range(30, 35)))
        )
        other = dict(zip(seeds, pool.map(seed, seeds)))
    os.environ["HAZARDS"] = "1"
    print(
        Counter(r[2] for c, r in times if r[1] == 91),
        Counter((p[1], q[1]) for p, q in other.values()),
    )
    Path("ledgeexitcheck.json").write_text(
        json.dumps(
            {
                "timing": times,
                "seeds": other,
                "before": checkpoints(winner),
                "after": checkpoints(record),
            }
        )
        + "\n"
    )
