import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from crowntailammo import ammo
from crowntailseed import best
from run import rows, run

pts = [
    (4106 - t, q)
    for t, m, q, _ in json.loads(Path("crowntailammo.json").read_text())
    if t < 4106 and m <= -24
]


def carry(p):
    n, q = p
    return ammo(q)[: 2 * (14627 - n)] + best[2 * 14627 :] + bytes(100)


def test(p):
    n, _ = p
    v = carry(p)
    a = list(rows(run(v)))
    assert next(r[0] for r in a if r[1] == 87 and r[16] == 101) == 14638 - n
    return [
        a[-1][1] != 91,
        a[-1][2],
        p,
        [a[i - n][:19] for i in (14638, 14880, 15130, 15313) if i - n < len(a)],
        a[-1][:17],
    ]


if __name__ == "__main__":
    with ThreadPoolExecutor(3) as pool:
        out = sorted(pool.map(test, pts))
    print(len(out), sum(not t[0] for t in out), out[0][:3], out[0][-1])
    Path("crowntailcarry.json").write_text(json.dumps(out) + "\n")
