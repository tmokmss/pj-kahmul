import os

from ordercheck import (
    Path,
    ThreadPoolExecutor,
    best,
    json,
    keyboard,
    product,
    rows,
    run,
)


def fire(q):
    swap, start, gap = q
    v = bytearray(best[: 2 * 11718])
    for i in range(11648, 11718):
        m = (
            1
            + 64 * (11649 <= i and i != 11669)
            + 128 * ((i < swap and i % 2 == 0) or i in [start, start + gap])
        )
        v[2 * i : 2 * i + 2] = bytes([m, m - 1 + (i == swap)])
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = fire(q)
    r = next(rows(run(v, False)))
    hp = [
        int(x.split(",")[3])
        for x in r[-1].split(" |")
        if x.startswith(("322,336,", "322,368,"))
    ]
    if len(hp) != 2 or hp[1] == 1000:
        return
    return [max(hp), q, hp, r[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [
        q
        for q in product(range(11648, 11661, 2), range(11654, 11671), range(4, 15))
        if q[0] < q[1]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("orderarc.json").write_text(json.dumps(out) + "\n")
