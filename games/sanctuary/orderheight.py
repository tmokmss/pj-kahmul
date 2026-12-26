from orderdouble import (
    Path,
    ThreadPoolExecutor,
    best,
    json,
    keyboard,
    os,
    product,
    rows,
    run,
)


def height(q):
    release, start, i, j = q
    v = bytearray(best)
    for t in range(11658, 11711):
        keys = 64 * (t < release or t >= start) + 128 * (t in (i, j))
        v[2 * t : 2 * t + 2] = bytes([1 + keys, keys])
    assert keyboard(v) == v
    return bytes(v)


def position(q):
    r = next(rows(run(height((*q, 11682, 11701))[: 2 * 11693], False)))
    return [q, r[3], r[4]]


def damage(q, v, limit):
    r = next(rows(run(v, False)))
    hp = [
        int(x.split(",")[3])
        for x in r[-1].split(" |")
        if x.startswith(("322,336,", "322,368,"))
    ]
    if len(hp) == 2 and hp[1] <= limit:
        return [max(hp), q, hp, r[:15]]


def test(q):
    return damage(q, height(q)[: 2 * 12056], 980)


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(5) as pool:
        positions = list(
            pool.map(
                position,
                [
                    (r, b)
                    for r, b in product(range(11658, 11673), range(11669, 11691))
                    if r < b
                ],
            )
        )
        angles = [q for q, x, y in positions if 168 * 512 <= y <= 171 * 512]
        print(len(angles), angles[:10], flush=True)
        jobs = [
            (*q, i, j)
            for q, i, j in product(angles, range(11678, 11687), range(11694, 11702))
            if j - i >= 12
        ]
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] <= 968 for t in out), out[:1])
    Path("orderheight.json").write_text(json.dumps([positions, out]) + "\n")
