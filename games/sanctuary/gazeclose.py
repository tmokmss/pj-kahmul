from gazesecond import (
    Path,
    ThreadPoolExecutor,
    alter,
    gaze,
    json,
    keyboard,
    product,
    rows,
    run,
)


def close(q):
    mask, i, n, start = q
    b = bytearray(gaze)
    for j in range(i, i + n):
        b[2 * j] = (b[2 * j] & 252) | 1
    for j in range(17758, 17774):
        b[2 * j] &= 127
        b[2 * j + 1] &= 127
        if j >= start and (j - start) % 2 == 0:
            b[2 * j] |= 128
            b[2 * j + 1] |= 128
    v = alter((9, 8, mask))[: 2 * 16682] + bytes(b[2 * 16691 :])
    assert keyboard(v) == v
    return v


def test(q):
    v = close(q)
    r = next(rows(run(v[: 2 * (17867 - 9)], False)))
    if r[16] != 421 or not r[7]:
        return
    e = next(rows(run(v + bytes(80), False))) if r[15] < 210 else None
    return [r[15], q, r[:19], e[:17] if e else None]


if __name__ == "__main__":
    jobs = [
        q
        for q in product([3, 7], range(17747, 17773), range(1, 7), range(17759, 17765))
        if q[1] + q[2] <= 17774
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(
        len(jobs), len(out), sum(bool(t[-1] and t[-1][1] == 91) for t in out), out[:1]
    )
    Path("gazeclose.json").write_text(json.dumps(out) + "\n")
