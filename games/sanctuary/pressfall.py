from maxexit import Path, ThreadPoolExecutor, a, rows, run
from select_run import compact


def edit(c):
    i, j, k = c
    b = bytearray(a)
    for t in range(6764, 7027):
        b[2 * t] &= ~3
        if i <= t < i + j:
            b[2 * t] |= 2
        if k <= t < k + 40:
            b[2 * t] |= 1
    return b


def test(c):
    b = edit(c)
    r = next(rows(run(b[: 2 * 6990], False)))
    if r[1] == 85:
        t = 7027 + r[2] - 4650
        z = next(rows(run(b[: 2 * t] + a[14054:], False)))
        return -int(z[1] == 91), z[2], t, c


if __name__ == "__main__":
    cases = [
        (i, j, k)
        for i in range(6785, 6848, 3)
        for j in (31, 35, 39, 43, 47, 51)
        for k in range(6878, 6893, 2)
        if i + j <= k
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(out[:4], len(out), sum(z[0] < 0 for z in out))
    Path(".local/pressfall").write_text(repr(out))
    cases = [
        (i, j, k)
        for i in range(6827, 6844)
        for j in range(39, 49)
        for k in range(6880, 6887)
        if i + j <= k
    ]
    with ThreadPoolExecutor(6) as pool:
        fine = sorted(filter(None, pool.map(test, cases)))
    print(fine[:3], len(fine), sum(z[0] < 0 for z in fine))
    _, _, t, c = min(out + fine)
    Path("pressfall.txt").write_text(compact(edit(c)[: 2 * t] + a[14054:]))
