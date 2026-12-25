import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gateproof import best
from run import rows, run
from select_run import compact


def boost(c):
    j, k, t, n = c
    v = bytearray(best)
    for i in range(4041, 4094):
        v[2 * i] = v[2 * i] & 128 | (
            9 if i < j else 1 if i == j + k or t - n <= i < t else 65
        )
    return v


def test(c):
    v = boost(c)
    a = next(rows(run(v[:8178], False)))
    if "900," not in a[-1][:22]:
        return
    d = 2711 - a[2]
    w = v[: 2 * (4094 - d)] + best[8188:] + bytes(50)
    e = next(rows(run(w, False)))
    return -e[1], e[2], -d, a[3], a[4], a[8], c


if __name__ == "__main__":
    cases = list(
        product(range(4041, 4055), range(1, 9), range(4078, 4086), range(1, 5))
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:2])
    Path(".local/seamboost").write_text(json.dumps(out))
    if out and out[0][0] == -91 and out[0][1] < 6478:
        z = out[0]
        v = boost(z[-1])[: 2 * (4094 + z[2])] + best[8188:]
        Path("seamboost.txt").write_text(compact(v))
