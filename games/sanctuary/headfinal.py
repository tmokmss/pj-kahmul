import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from headeye import aim
from run import encode, rows, run
from select_run import compact

start = json.loads(Path(".local/headeye").read_text())[0][-1]
src = aim(start)


def final(c):
    t, f, l, h = c
    b = src + encode(".60")
    for i in range(10952, 11040):
        b[2 * i + 1] = int(i == t) + 2 * int(i == t + f)
        if i >= t:
            b[2 * i] = (1 if i < t + l else 2 if i < t + l + h else 0) | (
                128 if (i - t) % 2 == 0 else 0
            )
    return b


def test(c):
    r = next(rows(run(final(c), False)))
    return -r[1], r[15], r[2], r[3], c


if __name__ == "__main__":
    cases = list(
        product(
            range(10956, 10971), [32, 34, 36, 38], [3, 5, 6, 7, 8, 9, 10, 12], [0, 1, 2]
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(z[0] for z in out), out[:1])
    Path(".local/headfinal").write_text(json.dumps(out))
    if out[0][0] == -91:
        b = final(out[0][-1])
        n = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("headfinal.txt").write_text(compact(b[: 2 * n]))
