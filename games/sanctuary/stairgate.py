import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from select_run import compact
from stairtouch import path


def gate(q):
    i, j, k, l, d = q
    z = bytearray(path((4, j, k, 6)))
    for t in range(12213, 12219):
        z[t * 2 : t * 2 + 2] = encode("r" if t == i else "rjo")
    return (
        bytes(z[: 2 * 12285])
        + encode("rjo") * (l - 12285)
        + encode("r") * (d - l)
        + z[2 * 12294 :]
    )


def test(q):
    z = gate(q)
    p = next(rows(run(z, False)))
    if p[1] == 91:
        return [p[2], q, p[:19]]


if __name__ == "__main__":
    jobs = [
        (i, j, k, l, d)
        for i, j, k, l, d in product(
            range(12214, 12218),
            range(12250, 12254),
            range(12267, 12272),
            range(12286, 12293),
            range(12290, 12294),
        )
        if l < d
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("stairgate-search.json").write_text(json.dumps(out) + "\n")
    if out:
        z = gate(out[0][1])
        assert keyboard(z) == z
        Path("stairgate.txt").write_text(compact(z))
