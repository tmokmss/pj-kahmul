import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import encode, rows, run
from select_run import compact

base = encode(Path("blastpress.txt").read_text())


def jump(c):
    j, h, n, d = c
    v = bytearray(base[: 2 * (6042 - d)])
    for i in range(5954, 6042 - d):
        v[2 * i] = (v[2 * i] & 129) + 64 * (
            j <= i < j + h or j + h + 1 <= i < j + h + 1 + n
        )
    return v + base[12084:] + bytes(120)


def test(c):
    v = jump(c)
    r = next(rows(run(v[: 2 * (6047 - c[3])], False)))
    if r[16] != 101:
        return
    a = next(rows(run(v, False)))
    return -a[1], a[2], a[7], r[3:7], c


if __name__ == "__main__":
    assert jump((5979, 3, 41, 0)) == base + bytes(120)
    cases = [
        (j, h, n, d)
        for j, h, n, d in product(
            range(5954, 5979), range(1, 5), range(42, 51), range(1, 11)
        )
        if abs(d - (n - 41)) <= 1
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(r[0] == -91 for r in out), out[:3])
    Path(".local/blastjump").write_text(json.dumps(out))
    if out and out[0][0] == -91 and out[0][1] < 6417:
        v = jump(out[0][-1])
        n = next(r[0] for r in rows(run(v)) if r[1] == 91)
        Path("blastjump.txt").write_text(compact(v[: 2 * n]))
