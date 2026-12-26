from landcheck import fast
from landmatch import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    match,
    product,
    rows,
    run,
)

source = match((0, 11267, 46))


def cover(q):
    i, n, g, d = q
    v = bytearray(source)
    for t in range(min(i, 12388), 12438):
        y = d if i <= t < i + n * g and (t - i) % g == 0 else 0
        v[2 * t] = v[2 * t] & 67 | y
        v[2 * t + 1] = v[2 * t + 1] & 127 | y & 128
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = cover(q)
    r = next(rows(run(v[: 2 * 13066], False)))
    if r[7] < 22:
        return
    e = next(rows(run(v, False)))
    w = v[: 2 * 13282] + fast[2 * 13319 :] + bytes(160)
    z = next(rows(run(w, False)))
    return [r[15], q, r[:17], e[:17], z[:17]]


if __name__ == "__main__":
    jobs = list(
        product(range(12388, 12404, 2), range(1, 20), [2, 3, 4], [128, 132, 136])
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[-1][1] == 91 for t in out), out[:1])
    Path("landcover.json").write_text(json.dumps(out) + "\n")
