from centerdash import (
    Path,
    ThreadPoolExecutor,
    compact,
    dash,
    json,
    keyboard,
    product,
    record,
    rows,
    run,
)


def hold(c):
    a, t, n, k, h = c
    b = dash((a, t, n, k))
    stop = 2 * (k + 4 + h)
    return b[: 2 * (k + 4)] + bytes([130, 128]) + bytes([2, 0]) * (h - 1) + b[stop:]


def test(c):
    b = hold(c)
    d = (len(b) - len(record)) // 2
    p = next(rows(run(b[: 2 * (1388 + d)], False)))
    if p[4] < 1300 * 512 or p[11:13] != [10, 2] or p[13] < 40 or p[14] < 28:
        return
    q = next(rows(run(b, False)))
    return [-q[1], q[2], c, p[:15], q[:15]]


if __name__ == "__main__":
    jobs = list(
        product(
            range(773, 778), range(780, 785), [4, 5, 6], range(795, 803), [3, 4, 5, 6]
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("centerhold-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        b = hold(out[0][2])
        assert keyboard(b) == b
        Path("centerhold.txt").write_text(compact(b))
