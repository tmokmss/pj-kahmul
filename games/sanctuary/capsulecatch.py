from capsuleturn import (
    Path,
    ThreadPoolExecutor,
    compact,
    json,
    keyboard,
    product,
    rows,
    run,
    turn,
)


def catch(q):
    d, i, j, k = q
    v = bytearray(turn((805, 807, 1, 1, d)))
    for p, t in [(1397, i), (1445, j), (1488, k)]:
        a = 2 * (p + d - 5)
        b = 2 * (t + d - 5)
        v[a : a + 2] = bytes([8, v[a + 1] & 3])
        v[b : b + 2] = bytes([136, v[b + 1] | 128])
    return bytes(v)


def test(q):
    v = catch(q)
    r = next(rows(run(v[: 2 * (1580 + q[0] - 5)], False)))
    if r[11:14] != [10, 2, 41]:
        return
    b = next(rows(run(v, False)))
    return [-b[1], b[2], q, r[:15], b[:15]]


if __name__ == "__main__":
    jobs = list(
        product([1, 3], range(1396, 1398), range(1444, 1446), range(1475, 1504))
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("capsulecatch-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        v = catch(out[0][2])
        assert keyboard(v) == v
        Path("capsulecatch.txt").write_text(compact(v))
