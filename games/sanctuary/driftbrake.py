from driftlift import new
from driftvault import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    rows,
    run,
    vault,
)
from select_run import compact


def brake(q):
    j, f, b, l = q
    v = bytearray(vault((1, j, f, b)))
    for i in range(6068, 6068 + l):
        v[2 * i] -= 1
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = brake(q)
    a = list(rows(run(v[:13644]).split("@ 6062 ", 1)[1]))
    r = next((r for r in a if r[1] == 82), None)
    if r and r[7] == 40:
        return [r[2], q, r[:15]]


if __name__ == "__main__":
    jobs = list(product(range(6070, 6080), range(1, 9), [6322, 6324, 6326], [1, 3, 5]))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(out), sum(r[0] < 1566 for r in out), out[:1])
    Path("driftbrake-search.json").write_text(json.dumps(out) + "\n")
    for t, q, r in out:
        if t >= 1566:
            break
        v = brake(q)[: 2 * r[0]] + new[2 * 6589 :]
        e = next(rows(run(v, False)))
        if e[1] == 91:
            print(q, e[:17])
            Path("driftbrake.txt").write_text(compact(v))
            break
