from coverexit import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    os,
    rows,
    run,
)
from exitwait import cases, shots, wait
from select_run import compact


def wall(q):
    k, lead, n, t = q
    v = bytearray(wait((k, lead, n)))
    o = len(v) // 2 - 18028
    for i in range(12383, 12388):
        j = 2 * (o + i)
        for m in (j, j + 1):
            v[m] = v[m] & 191 | 64 * (i >= t)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    r = next(rows(run(wall(q), False)))
    return [r[1] != 91, r[2], q, r[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        (*r[2], t)
        for r in json.loads(Path("exitwait.json").read_text())
        if r[-1][16] == 510
        for t in range(12383, 12388)
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(not r[0] for r in out), out[:1])
    Path("exitwall.json").write_text(json.dumps(out) + "\n")
    v = wall((56, 3, 0, 12384))
    r = next(rows(run(v, False)))
    assert r[1:3] == [91, 5770]
    print(shots[56], cases[shots[56][0]], r[:17])
    Path("exitend.txt").write_text(compact(v[: 2 * r[0]]))
