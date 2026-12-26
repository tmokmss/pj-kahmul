from eyesingle import (
    Path,
    ThreadPoolExecutor,
    fast,
    json,
    keyboard,
    product,
    rows,
    run,
    single,
)

paths = [fast, single((0, 16923, 4))]


def chain(q):
    k, mask, extra = q
    v = paths[k]
    j = 2 * (17051 - 3 * k)
    b = bytearray()
    for t in range(9):
        d = 2 if t in (1, 3) else 1 + (mask >> (t // 2 if t < 5 else t - 2) & 1)
        if 5 <= t <= 7 or extra <= t < 5:
            b.extend([224 + d, 208, 0, 0, 0, 8])
        else:
            shot = 128 * (t % 2 == 0 if t < 5 else True)
            b.extend([64 + d + shot, 64 + shot])
    w = v[:j] + b + v[j + 30 :]
    assert keyboard(w) == w
    return w


def test(q):
    v = chain(q)
    i = 17074 + q[0] + (len(v) - len(fast)) // 2
    p = next(rows(run(v[: 2 * i], False)))
    if p[16] < 400 or p[2] > 5085:
        return
    r = next(rows(run(v, False)))
    return [r[1] != 91, -r[2], q, p[:17], r[:17]]


if __name__ == "__main__":
    assert chain((0, 93, 5)) == fast
    jobs = list(product(range(2), range(128), range(6)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(not r[0] for r in out), out[:1])
    Path("eyechain.json").write_text(json.dumps(out) + "\n")
