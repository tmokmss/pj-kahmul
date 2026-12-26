from ledgeentry import (
    Path,
    ThreadPoolExecutor,
    best,
    entry,
    json,
    keyboard,
    product,
    rows,
    run,
)

base = entry((4328, 1, 4604))


def hit(q):
    jump, hold, end = q
    v = (
        base[:10226]
        + bytes([2, 0]) * (jump - 5113)
        + bytes([66, 64]) * hold
        + bytes([2, 0])
        + bytes([66, 64]) * (end - jump - hold - 1)
        + base[2 * 5164 : 2 * 5383]
        + bytes([2, 0]) * (5440 - end - 219)
        + base[10880:]
    )
    assert len(v) == len(best) and keyboard(v) == v
    return v


def test(q):
    v = hit(q)
    a = list(rows(run(v[:10910])))
    p = a[-1]
    if p[7] >= 40 and p[3] > 600000:
        return [q, a[5440][:15], p[:15], next(rows(run(v, False)))[:17]]


if __name__ == "__main__":
    assert hit((5113, 1, 5164)) == base
    jobs = [
        q
        for q in product(range(5113, 5119), range(1, 6), range(5160, 5172))
        if q[-1] <= q[0] + q[1] + 50
    ]
    with ThreadPoolExecutor(4) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sorted(out, key=lambda r: -r[2][3])[:2])
    Path("ledgehit.json").write_text(json.dumps(out) + "\n")
