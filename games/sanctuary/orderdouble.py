from orderarc import (
    Path,
    ThreadPoolExecutor,
    best,
    fire,
    json,
    keyboard,
    os,
    product,
    rows,
    run,
)


def double(q):
    i, j, boost, extra = q
    v = bytearray(fire((11648, i, j - i)))
    v[2 * 11716 :] = best[2 * 11716 : 2 * 12058]
    for t in range(11666, 11673):
        v[2 * t] = (v[2 * t] & 191) | 64 * (t != boost)
        v[2 * t + 1] = (v[2 * t + 1] & 191) | 64 * (t != boost)
    if extra:
        for t in range(i + 2, j - 3, 2):
            v[2 * t] |= 128
            v[2 * t + 1] |= 128
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = double(q)
    r = next(rows(run(v, False)))
    hp = [
        int(x.split(",")[3])
        for x in r[-1].split(" |")
        if x.startswith(("322,336,", "322,368,"))
    ]
    if len(hp) != 2 or hp[1] > 976:
        return
    return [max(hp), q, hp, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(
            range(11660, 11676), range(11679, 11702), range(11668, 11671), [0, 1]
        )
        if q[1] - q[0] >= 12
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] <= 968 for t in out), out[:1])
    Path("orderdouble.json").write_text(json.dumps(out) + "\n")
