from ast import literal_eval
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from run import rows, run
from select_run import compact
from snackpress import base, fight

_, _, t, _, c = literal_eval(Path(".local/snackpress").read_text())[0]
prefix = fight(c)[: 2 * t] + base[13002:]


def fall(case):
    start, stop, back = case
    b = bytearray(prefix)
    for i in range(60, 144):
        b[2 * (t + i)] = (b[2 * (t + i)] & 128) | (
            4 if i < start else 2 if i < stop else 0 if i < back else 1
        )
    return b


def test(case):
    b = fall(case)
    r = next(rows(run(b[: 2 * (t + 219)], False)))
    if r[1] != 85 or r[2] >= 4285:
        return
    e = next(rows(run(b, False)))
    return -e[1], e[2], r[2], case


if __name__ == "__main__":
    cases = list(product(range(65, 80), range(109, 123), range(123, 130)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter(z[0] for z in out), out[:1])
    Path(".local/snackfall").write_text(repr(out))
    if out:
        b = fall(out[0][-1])
        end = next((r[0] for r in rows(run(b)) if r[1] == 91), t + 219)
        Path("snackfall.txt").write_text(compact(b[: 2 * end]))
