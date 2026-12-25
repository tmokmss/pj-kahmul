import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from arcchest import chest, rows, run, w
from select_run import compact


def join(c, d):
    return chest(c)[: 2 * (c[-1] + 364 + d)] + w[2 * 5969 :] + bytes(200)


def test(pair):
    c, d = pair
    v = join(c, d)
    p = next(rows(run(v, False)))
    return -p[1], p[2], c, d, p[0], p[7]


if __name__ == "__main__":
    cases = [
        (c, d)
        for x, t, _, _, c, hp in json.loads(Path(".local/arcchest").read_text())
        if x < 177000
        for d in range(-4, 5)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(len(cases), sum(r[0] == -91 for r in out), out[:4])
    Path(".local/arcjoin").write_text(json.dumps(out))
    if out[0][0] == -91:
        _, _, c, d, t, _ = out[0]
        Path("arcjoin.txt").write_text(compact(join(c, d)[: 2 * t]))
