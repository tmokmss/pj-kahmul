import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from crownburst import burst, keyboard, rows, run, v
from select_run import compact

cases = json.loads(Path("crownburst-search.json").read_text())


def cast(i):
    t, q, r = cases[i]
    z = burst(q)
    n = (len(z) - len(v)) // 2
    skip = r[2] - 4182 + 4148 - t
    z = z[: 2 * (13940 + n)] + z[2 * (13940 + n + skip) :]
    assert keyboard(z) == z
    return z


def test(i):
    z = cast(i)
    b = list(rows(run(z)))
    p = next((r for r in b if r[16] == 101 and r[1] == 87), None)
    hits = [r[:17] for r in b if r[0] > 14200 and r[7] != b[r[0] - 1][7]]
    return [-b[-1][1], b[-1][2], i, p[:19] if p else None, hits, b[-1][:17]]


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, range(len(cases))))
    print(len(out), sum(r[0] == -91 for r in out), out[0][:4], out[0][4][:1])
    Path("crowncast-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("crowncast.txt").write_text(compact(cast(out[0][2])))
