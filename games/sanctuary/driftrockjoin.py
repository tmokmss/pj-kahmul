from driftlift import new
from driftrock import Path, ThreadPoolExecutor, json, jump, rows, run
from select_run import compact


def join(q, k):
    return jump(q)[: 2 * k] + new[2 * 6589 :]


def test(r):
    _t, _h, q, e, _p = r
    v = join(q, e[0])
    a = next(rows(run(v, False)))
    return [-a[1], a[2], q, e[0], a[:17]]


if __name__ == "__main__":
    jobs = [
        r
        for r in json.loads(Path("driftrock-search.json").read_text())
        if r[0] < 1566 or r[0] == 1566 and r[1] == -40
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("driftjoin-search.json").write_text(json.dumps(out) + "\n")
    Path("driftjoin.txt").write_text(compact(join(*out[0][2:4])))
