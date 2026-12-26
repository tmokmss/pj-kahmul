from gazeclose import (
    Path,
    ThreadPoolExecutor,
    close,
    json,
    keyboard,
    product,
    rows,
    run,
)


def order(q):
    mask, start, n, d = q
    v = bytearray(close((mask, 17748, 6, start)))
    for j in range(22):
        i = 17395 - 9 + 6 * j
        v[2 * i : 2 * i + 2] = bytes([128 + d, 128]) if j < n else bytes(2)
    assert keyboard(v) == v
    return bytes(v) + bytes(80)


def test(q):
    r = next(rows(run(order(q), False)))
    return [-r[1], r[2], q, r[:19]]


if __name__ == "__main__":
    jobs = list(product([3, 7], range(17759, 17765), range(23), [0, 4]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(x[0] == -91 for x in out), out[:1])
    Path("gazeorder.json").write_text(json.dumps(out) + "\n")
