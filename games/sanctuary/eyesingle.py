from eyevolley import (
    Path,
    ThreadPoolExecutor,
    close,
    fast,
    json,
    keyboard,
    product,
    rows,
    run,
)

paths = [close(q)[:33260] + fast[33266:] for q in ((16608, 39), (16617, 67))]


def single(q):
    k, i, d = q
    v = bytearray(paths[k])
    j = 2 * (i - 3)
    if d == -1:
        v[j] &= 127
        v[j + 1] &= 127
    else:
        v[j] = v[j] & 115 | 128 | d
        v[j + 1] |= 128
    assert keyboard(v) == v
    return v


def test(q):
    v = single(q)
    p = next(rows(run(v[: 2 * 17073], False)))
    if p[7] < 4 or p[16] < 400:
        return
    r = next(rows(run(v, False)))
    return [r[1] != 91, -r[2], q, p[:17], r[:17]]


if __name__ == "__main__":
    jobs = []
    for k, start, end in [(0, 16890, 17040), (1, 16800, 17044)]:
        for i, d in product(range(start, end), [-1, 0, 4, 8]):
            j = 2 * (i - 3)
            v = paths[k]
            if v[j] & 32 or v[j - 2] & 128 or single((k, i, d)) == v:
                continue
            jobs.append((k, i, d))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(not r[0] for r in out), out[:1])
    Path("eyesingle.json").write_text(json.dumps(out) + "\n")
