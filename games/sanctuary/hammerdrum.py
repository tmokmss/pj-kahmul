from hammerstart import (
    Path,
    ThreadPoolExecutor,
    base,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
)
from trimlimit import compact


def drum(c):
    start, n, step, skip = c
    b = bytearray(base[: 2 * start])
    for i in range(start, start + n):
        h = 2 * i
        b += keyboard(bytes([4 | 128 | 32, base[h + 1] & 3]))
        b += keyboard(encode(". e"))
    for i in range(start + n, 10384):
        if step and i % step == skip:
            b += keyboard(bytes([4 | 128 | 32, base[2 * i + 1] & 3]))
            b += keyboard(encode(". e"))
        else:
            b += base[2 * i : 2 * i + 2]
    return b


def test(c):
    b = drum(c)
    r = next(rows(run(b, False)))
    if r[16] != 501 or r[7] != 24:
        return
    a = rows(run(b).split("@ 10331 ", 1)[1])
    q = next(p for p in a if p[16] == 501)
    if q[2] >= 3583:
        return
    z = b[: 2 * q[0]] + base[2 * 10384 :] + bytes(80)
    p = next(rows(run(z, False)))
    return [-p[1], p[2], c, q[:17], p[:17]]


if __name__ == "__main__":
    jobs = [
        (start, n, step, skip)
        for start, n, step in product(
            range(10332, 10382, 2), range(1, 24, 2), [0, 2, 3, 4]
        )
        for skip in range(max(step, 1))
        if start + n <= 10384
    ]
    with ThreadPoolExecutor(7) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("hammerdrum-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        _, _, c, q, _ = out[0]
        z = drum(c)[: 2 * q[0]] + base[2 * 10384 :] + bytes(80)
        end = next(r[0] for r in rows(run(z)) if r[1] == 91)
        Path("hammerdrum.txt").write_text(compact(z[: 2 * end]))
