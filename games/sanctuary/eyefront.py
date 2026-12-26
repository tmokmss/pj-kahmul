from itertools import product

from shelffuel import Path, ThreadPoolExecutor, fast, json, keyboard, rows, run


def front(q):
    start, period, mask, swap = q
    w = bytearray(fast)
    for i in range(start, 16533):
        j = i - start
        shoot = not j % 2
        b = 128 * shoot
        direction = 1 + ((mask >> ((j // 2) % period)) & 1) if shoot else 2
        w[2 * i : 2 * i + 2] = bytes((direction + b, b + (i == swap)))
    assert keyboard(w) == w
    return w


def test(q):
    w = front(q)
    r = next(rows(run(w[: 2 * 16632], False)))
    if r[16] != 222 and r[15] != 0:
        return
    a = list(rows(run(w[: 2 * 16633])))
    t = next((p for p in a[16533:] if p[-1].startswith("Running(1000,")), None)
    if not t:
        return
    ammo = next(p[14] for p in reversed(a[: t[0] + 1]) if p[11] == 10)
    return [t[2], -ammo, q, t[:17], a[16498][15], a[16533][15]]


if __name__ == "__main__":
    assert front((16488, 2, 2, 16500)) == fast
    jobs = [
        (start, n, m, t)
        for start, n, t in product(
            [16488, 16490, 16492], range(1, 6), range(16492, 16506, 2)
        )
        for m in range(2**n)
        if n == 1 or 0 < m < 2**n - 1
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1], [z for z in out if z[1] <= -10][:1])
    Path("eyefront.json").write_text(json.dumps(out) + "\n")
