import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from relaygap import gap
from select_run import compact
from speedlimits import keyboard, rows, run, v

starts = [r[-1] for r in json.loads(Path(".local/relaygap").read_text()) if r[0] <= 966]


def join(c):
    i, shift, b, n = c
    w = gap(starts[i])[: 2 * (5030 - shift)] + v[10060:]
    for j in range(b, b + n):
        w[j * 2] &= 127
        w[j * 2 + 1] &= 127
    assert keyboard(w) == w
    return w + bytes(200)


def test(c):
    r = next(rows(run(join(c), False)))
    return -r[1], r[2], r[15], c


if __name__ == "__main__":
    cases = list(
        product(range(len(starts)), [1, 2], range(4880, 5010, 10), range(0, 22, 4))
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(r[0] for r in out), out[:3])
    Path(".local/relayjoin").write_text(json.dumps(out))
    if out[0][0] == -91 and out[0][1] < 6394:
        w = join(out[0][-1])
        n = next(r[0] for r in rows(run(w)) if r[1] == 91)
        Path("relayjoin.txt").write_text(compact(w[: 2 * n]))
