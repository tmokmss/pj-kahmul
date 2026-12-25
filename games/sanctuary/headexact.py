import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from headjoin import steps
from headshot import base, shot
from run import encode, rows, run


def exact(z):
    n, _, x, _, _, c = z
    v = 0
    for length in range(1, 240):
        v = max(0, v + (85 if v < 812 else 0) - 51)
        x -= v if v > 51 else 0
        if length < 210:
            continue
        stop = x - sum(range(v - 51, 51, -51))
        if 95081 - stop in steps:
            break
    else:
        raise ValueError(z)
    b = shot(c)[: 2 * n] + base[18498:]
    b[2 * n : 2 * (n + length)] = encode("l" + str(length))
    for i, key in enumerate(steps[95081 - stop]):
        b[2 * (n + 285 + i)] = key
    return b


def test(z):
    b = exact(z)
    a = next(rows(run(b[: 2 * (z[0] + 345)], False)))
    assert a[3] == 95081, (z, a[3])
    r = next(rows(run(b[: 2 * (z[0] + 598)], False)))
    if r[16] == 222:
        e = next(rows(run(b, False)))
        return -e[1], e[2], r[15], z


if __name__ == "__main__":
    cases = [z for z in json.loads(Path(".local/headshot").read_text()) if z[1] == 21]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), Counter((z[0], z[2]) for z in out), out[:1])
    Path(".local/headexact").write_text(json.dumps(out))
