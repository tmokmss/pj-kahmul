from itertools import product

from coverflight import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    new,
    os,
    reset,
    rows,
    run,
)


def route(i, n):
    w = reset(new, i, 0)
    return (
        w[: 2 * (5168 - n)] + w[2 * 5168 : 2 * 5388] + bytes([2, 0]) * n + w[2 * 5388 :]
    )


def jump(v, t):
    w = bytearray(reset(v, t, 0))
    w[2 * t : 2 * t + 2] = bytes([98, 80])
    w[2 * (t + 2) : 2 * 5473] = bytes([66, 64]) * (5471 - t)
    assert keyboard(w) == w
    return bytes(w)


def test(q):
    v = route(*q)
    a = list(rows(run(v[: 2 * 5445])))
    t = next((p[0] for p in a[5388:] if p[10] & 8), None)
    if not t:
        return
    w = jump(v, t)
    r = next(rows(run(w[: 2 * 5473], False)))
    assert r[2] == 1157
    z = None
    if r[3] > 634443 and r[7] == 40:
        z = next(rows(run(w, False)))[:11]
    return [q, t, r[:11], z]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [(i, n) for i, n in product(range(5121, 5167), range(1, 11)) if i + n < 5167]
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(
        len(jobs),
        len(out),
        sum(bool(r[3]) for r in out),
        max(out, key=lambda r: (r[2][7], r[2][3])),
    )
    Path("coverrock.json").write_text(json.dumps(out) + "\n")
