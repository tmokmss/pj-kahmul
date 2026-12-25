import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from driftfall import base, drift
from run import rows, run
from select_run import compact


def join(z):
    return drift(z[-1])[: 2 * (215 + z[0])] + base[954:]


def test(z):
    b = join(z)
    a = next(rows(run(b[: 2 * (1432 + z[0])], False)))
    e = next(rows(run(b, False)))
    return -e[1], e[2], a[1], a[2], a[7], a[3] // 512, z


if __name__ == "__main__":
    cases = json.loads(Path(".local/driftfall").read_text())
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(
        len(cases),
        Counter((z[0], z[2]) for z in out),
        out[:1],
        min(out, key=lambda z: z[-1][0]),
    )
    Path(".local/driftjoin").write_text(json.dumps(out))
    if out[0][0] == -91 and out[0][1] < 6602:
        Path("driftjoin.txt").write_text(compact(join(out[0][-1])))
