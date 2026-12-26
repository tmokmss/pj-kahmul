import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from gapcarry import v
from gaplink import link
from run import rows, run
from select_run import compact

cases = sorted(
    {tuple(r[2][:2]) for r in json.loads(Path("gaplink-search.json").read_text())}
)


def align(c):
    n, d, t = c
    return link((*cases[n], 3))[: 2 * t] + v[2 * (9458 + d) :]


def test(c):
    b = align(c)
    p = next(rows(run(b[: 2 * (9900 + c[2] - 9458 - c[1])], False)))
    if "390," in p[-1] or "402," in p[-1]:
        q = next(rows(run(b, False)))
        return [-q[1], q[2], c, p[:15], q[:15]]


if __name__ == "__main__":
    jobs = list(product(range(len(cases)), range(-4, 5), [9432]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("gapalign-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("gapalign.txt").write_text(compact(align(out[0][2])))
