import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from curlypulsecheck import new
from curlyshort import burst, fall, fast, keyboard, rows, run, short
from flarecheck import adjust, counted, folder, menu, replay
from select_run import compact


def change(n, i, delta):
    h, d = (3, 5) if n == 7 else (0, 4)
    first = 1646 + (delta if i == 0 else 0)
    v = fall(first, h)
    for j in range(1, n):
        gap = d + delta * ((j == i) - (j - 1 == i))
        v += bytes([2, 0]) * gap + burst(0)
    v += (
        bytes([2, 0]) * (55 - 3 * n - h - d * (n - 1) - delta * (i == n - 1))
        + fast[3850:]
    )
    u = bytearray(v)
    k = 2138 + (delta if i == n else 0)
    if k != 2139:
        u[len(v) - len(fast) + 2 * k] ^= 3
    assert keyboard(u) == u
    return bytes(u)


def test(job):
    v = change(*job)
    k = len(v) - len(fast)
    r = next(rows(run(v[: k + 4472], False)))
    return [job, r[:11], next(rows(run(v, False)))[:15] if r[1] == 81 else None]


if __name__ == "__main__":
    assert change(8, 0, 0) == new
    w = change(7, 0, 0)
    v = bytearray(short((7, 3, 5, 5)))
    v[len(v) - len(fast) + 4276] ^= 3
    assert v == w
    a = list(rows(run(w)))
    b = replay(menu(adjust(w)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(b) and b[-1][1:3] == [91, 5791]
    Path("curlyseven.txt").write_text(compact(w))
    jobs = [
        (n, i, t)
        for n in (7, 8)
        for i, t in product(range(n + 1), (-2, -1, 1, 2))
        if not (i == n and t == 2)
    ]
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, jobs))
    for n in (7, 8):
        group = [(q, r, p) for q, r, p in out if q[0] == n]
        print(
            n,
            len(group),
            sum(r[7] == 0 for q, r, p in group),
            [q[1:] for q, r, p in group if p and p[1] == 91],
        )
    Path("curlywindow.json").write_text(
        json.dumps({"story": b[-1][:17], "results": out}) + "\n"
    )
