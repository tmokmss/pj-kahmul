from pairfinishcheck import (
    Path,
    ThreadPoolExecutor,
    json,
    jump,
    keyboard,
    pair,
    product,
    rows,
    run,
)


def early(q):
    fire, turn, start, n, shot = q
    v = bytearray(jump((turn, start, n, shot)))
    v[1524:1528] = bytes.fromhex("01000100")
    v[2 * fire] |= 136
    v[2 * fire + 1] |= 128
    v[2 * fire + 3] |= 2
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = early(q)
    r = next(rows(run(v, False)))
    if r[11:14] != [10, 2, 1]:
        return
    z = v + pair[1606:]
    p = next(rows(run(z[: len(v) + 1478], False)))
    return [r[2], q, r[:15], p[:15]]


if __name__ == "__main__":
    assert early((762, 769, 774, 4, 0)) == pair[:1606]
    jobs = [
        q
        for q in product(
            range(749, 763),
            range(766, 771),
            range(770, 775),
            range(3, 6),
            [-1, 0, 2, 3],
        )
        if q[2] + q[3] < 778
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(p[3][13] == 41 for p in out), out[:1])
    Path("pairearly.json").write_text(json.dumps(out) + "\n")
