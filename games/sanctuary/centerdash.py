from centerfall import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    record,
    rows,
    run,
)
from run import encode
from select_run import compact


def dash(c):
    a, t, n, k = c
    b = record[: 2 * a] + keyboard(encode(f"r{t - a} rji . e rj{n} r dji . e"))
    return b + encode(f"r{k - t - n - 3}") + record[1606:]


def test(c):
    b = dash(c)
    d = (len(b) - len(record)) // 2
    p = next(rows(run(b[: 2 * (1388 + d)], False)))
    if p[4] < 1300 * 512 or p[11:13] != [10, 2] or p[13] < 40 or p[14] < 28:
        return
    q = next(rows(run(b, False)))
    return [-q[1], q[2], c, p[:15], q[:15]]


if __name__ == "__main__":
    jobs = [
        c
        for c in product(range(771, 782), range(776, 786), range(1, 8), range(790, 803))
        if c[0] < c[1] and sum(c[1:3]) + 3 < c[3]
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("centerdash-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        b = dash(out[0][2])
        assert keyboard(b) == b
        Path("centerdash.txt").write_text(compact(b))
