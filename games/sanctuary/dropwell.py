import json
from concurrent.futures import ThreadPoolExecutor
from itertools import pairwise, product
from pathlib import Path

from dropcenter import new
from keymap import keyboard
from run import encode, rows, run

head = new[:432] + encode("djo r37 l18")


def test(q):
    turn, jump, dir1, dir2 = q
    z = head + encode(f"r{turn} l{jump} {dir1}jo {dir1}2 {dir2}jo {dir2}45")
    assert keyboard(z) == z
    a = list(rows(run(z).split("@ 290 ", 1)[1]))
    deep = max(a, key=lambda r: r[4])
    dy = max(b[4] - a[4] for a, b in pairwise(a))
    return [deep[4], q, deep[:11], dy]


if __name__ == "__main__":
    jobs = list(product(range(18, 49), range(1, 34, 2), "ld", "ldr"))
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, jobs), reverse=True)
    print(
        len(out), sum(y > 272 * 512 for y, *_ in out), max(r[-1] for r in out), out[0]
    )
    Path("dropwell-search.json").write_text(json.dumps(out) + "\n")
