import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from driftboost import boost, new
from run import rows, run
from select_run import compact


def sync(z):
    a = z[2] + 215
    return boost(z[-1])[: 2 * a] + new[942:]


def test(z):
    b = sync(z)
    r = next(rows(run(b, False)))
    return -r[1], r[2], z


if __name__ == "__main__":
    cases = json.loads(Path(".local/driftboost").read_text())
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(Counter((a, t) for a, t, z in out if a == -91), out[:1])
    Path(".local/driftsync").write_text(json.dumps(out))
    if out[0][0] == -91 and out[0][1] < 6595:
        Path("driftsync.txt").write_text(compact(sync(out[0][-1])))
