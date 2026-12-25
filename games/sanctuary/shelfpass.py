import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import rows, run
from select_run import compact
from shelfjet import base, fly


def connect(c):
    z, d, j = c
    b = fly(z[-1]) + base[2 * (5360 + d) :]
    for i in range(5399, 5406):
        b[2 * (i - d)] = 1 + 64 * (i >= 5402 + j)
    return b


def test(c):
    b = connect(c)
    d = c[1]
    r = next(rows(run(b[: 2 * (5465 - d)], False)))
    if "901," in r[-1][:30]:
        e = next(rows(run(b, False)))
        return -e[1], e[2], r[2], r[7], r[12], r[3], c


if __name__ == "__main__":
    opts = json.loads(Path(".local/shelfjet").read_text())
    cases = []
    for z in opts:
        x, y, h, f, a = z
        d = round((693 - x / 512) / 3)
        if 6 <= d <= 12 and f >= 23 - d:
            for k in range(d - 1, min(13, d + 2)):
                for j in range(-2, 4):
                    cases.append((z, k, j))
    print(len(cases), flush=True)
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(out),
        Counter((z[0], z[3]) for z in out),
        out[:1],
        min(out, key=lambda z: z[2], default=None),
    )
    Path(".local/shelfpass").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        Path("shelfpass.txt").write_text(compact(connect(out[0][-1])))
