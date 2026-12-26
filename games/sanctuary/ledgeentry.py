from ledgepass import best
from ledgestone import Path, ThreadPoolExecutor, json, keyboard, product, rows, run


def entry(q):
    jump, hold, cut = q
    v = bytearray(best)
    v[7534:7538] = bytes([98, 80, 128, 128])
    end = jump + hold + 50
    v[2 * 4327 : 2 * 4603] = (
        bytes([2, 0]) * (jump - 4327)
        + bytes([66, 64]) * hold
        + bytes([2, 0])
        + bytes([66, 64]) * 49
        + best[2 * 4378 : 2 * 4597]
        + bytes([2, 0]) * (4603 - end - 219)
    )
    v[2 * 4603 : 2 * 4614] = (
        bytes([2, 0]) * (cut - 4603)
        + bytes([66, 64, 2, 0])
        + bytes([66, 64]) * (4612 - cut)
    )
    assert len(v) == len(best) and keyboard(v) == v
    return v


def test(q):
    v = entry(q)
    a = list(rows(run(v[: 2 * 5440])))
    p = a[-1]
    if p[7] >= 40 and p[3] > 580000:
        return [
            q,
            next((x[:9] for x in a if x[1] == 81 and x[7] == 40), None),
            p[:15],
            next(rows(run(v, False)))[:17],
        ]


if __name__ == "__main__":
    jobs = [
        q
        for q in product(range(4327, 4331), range(1, 8), range(4603, 4611))
        if q[0] + q[1] <= 4334
    ]
    with ThreadPoolExecutor(4) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sorted(out, key=lambda r: -r[2][3])[:2])
    Path("ledgeentry.json").write_text(json.dumps(out) + "\n")
