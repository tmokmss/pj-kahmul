import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from mesatandem import tandem
from run import rows, run
from select_run import compact

src = tandem((0, 14, 8, 9748, 9767))


def change(q):
    v = bytearray(src)
    for k, d in q:
        v[2 * k] = (v[2 * k] & 115) | d
        v[2 * k + 1] = (v[2 * k + 1] & 127) | (d & 128)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    z = change(q)
    r = next(rows(run(z[:21970], False)))
    e = next(rows(run(z, False))) if r[16] == 501 else None
    return [-(e[1] if e else 0), r[15], q, r[:17], e[:15] if e else []]


if __name__ == "__main__":
    jobs = [
        [(i, d)]
        for i, d in product(range(10570, 10984), [0, 128, 132, 136])
        if src[2 * i] & 140 != d and not (10637 <= i <= 10696 or 10722 <= i <= 10872)
    ]
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("presscycle-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("presscycle.txt").write_text(compact(change(out[0][2])))
