from exitfall import (
    Path,
    ThreadPoolExecutor,
    best,
    compact,
    encode,
    fall,
    json,
    keyboard,
    product,
    rows,
    run,
)


def jump(c):
    length, i, shot, brake = c
    b = bytearray(fall((i, shot, brake, 10)))
    for t in range(5877, 5876 + length + 1):
        for k in (0, 1):
            b[2 * t + k] = (b[2 * t + k] & 191) | (64 if t != 5875 + length else 0)
    return b


def connect(b, n):
    before = b[: len(b) + 2 * n] if n <= 0 else b + keyboard(encode(f"ldf{n}"))
    return before + best[5931 * 2 :]


def test(c):
    b = jump(c)
    p = next(rows(run(b, False)))
    if p[4] < 207 * 512 or p[7] != 40:
        return
    for n in range(-3, 5):
        if n + c[1] > 5894:
            continue
        v = connect(b, n)
        q = next(rows(run(v, False)))
        if q[1] == 91:
            return [q[2], c, n, q[:15]]


if __name__ == "__main__":
    jobs = list(product(range(2, 10), range(5888, 5898), [0, 8, 12], range(8, 27, 3)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:3])
    Path("exitjump-search.json").write_text(json.dumps(out) + "\n")
    _, c, n, _ = out[0]
    b = jump(c)
    v = connect(b, n)
    assert keyboard(v) == v
    Path("exitjump.txt").write_text(compact(v))
