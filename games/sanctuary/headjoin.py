import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from headshot import base, shot
from run import encode, rows, run
from select_run import compact


def patterns():
    out = {}
    for s in product([2, 0], repeat=12):
        x = v = 0
        for i in s + (0,) * 10:
            v = max(0, v + (34 if i else -51))
            if v > 51:
                x += v
        out.setdefault(x, s)
    return out


steps = patterns()


def join(z):
    n, _, x, _, _, c = z
    extra = x - 259352
    l = next((i for i in range(16) if 1105 - extra + 782 * i in steps), None)
    if l is None:
        return
    b = shot(c)[: 2 * n] + base[18498:]
    b[2 * n : 2 * (n + 211 + l)] = encode("l" + str(211 + l))
    for i, key in enumerate(steps[1105 - extra + 782 * l]):
        b[2 * (n + 285 + i)] = key
    return b


def test(z):
    b = join(z)
    if not b:
        return
    a = next(rows(run(b[: 2 * (z[0] + 345)], False)))
    r = next(rows(run(b, False)))
    return -r[1], r[2], a[3], z


if __name__ == "__main__":
    cases = [z for z in json.loads(Path(".local/headshot").read_text()) if z[1] == 21]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(
        len(cases),
        len(out),
        Counter(z[2] for z in out),
        Counter(z[0] for z in out),
        out[:1],
    )
    Path(".local/headjoin").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        Path("headjoin.txt").write_text(compact(join(out[0][-1])))
