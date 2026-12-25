from detach import off, on
from orbitreturncheck import (
    Path,
    ThreadPoolExecutor,
    best,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
)
from select_run import compact


def fall(c):
    i, shot, brake, n = c
    v = bytearray(best[: 2 * i] + keyboard(encode("rji")) + off)
    for t in range(26):
        v += keyboard(
            encode(
                ("l" if t >= brake else "r")
                + ("d" if t >= shot else "")
                + ("s" if t % 2 == 0 else "")
                + ("i" if t == n else "")
            )
        )
        if t == n:
            v += on
    return v


def test(c):
    b = fall(c)
    p = next(rows(run(b, False)))
    if p[4] < 217 * 512 or p[7] != 40:
        return
    v = b + best[5931 * 2 :]
    q = next(rows(run(v, False)))
    return [-q[1], q[2], c, p[:15], q[:15]]


if __name__ == "__main__":
    jobs = list(product(range(5890, 5896), range(0, 20, 2), range(4, 27, 2), [10]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:3])
    Path("exitfall-search.json").write_text(json.dumps(out) + "\n")
    v = fall((5895, 0, 12, 10)) + best[5931 * 2 :]
    assert keyboard(v) == v
    Path("exitfall.txt").write_text(compact(v))
