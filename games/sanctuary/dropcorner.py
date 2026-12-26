import json
from concurrent.futures import ThreadPoolExecutor
from itertools import pairwise, product
from pathlib import Path

from dropwell import head
from keymap import keyboard
from run import encode, rows, run
from select_run import compact


def approach(q):
    turn, delay, hold, wait = q
    z = (
        head
        + encode(f"r{turn} l{delay} djo")
        + encode("ljo") * (hold - 1)
        + encode("l") * wait
        + encode("ljo l36")
    )
    assert z == keyboard(z)
    return z


def test(q):
    a = list(rows(run(approach(q)).split("@ 292 ", 1)[1]))
    return max((r[4] - p[4], q, p[:11], r[:11]) for p, r in pairwise(a) if r[4] >= p[4])


if __name__ == "__main__":
    jobs = list(product(range(30, 44), range(1, 9), range(1, 6), range(1, 12)))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, jobs), reverse=True)
    print(
        len(jobs), sum(r[0] > 1535 for r in out), sum(r[0] > 2048 for r in out), out[0]
    )
    Path("dropcorner-search.json").write_text(
        json.dumps([r for r in out if r[0] > 1535]) + "\n"
    )
    Path("dropcorner.txt").write_text(compact(approach(out[0][1])))
