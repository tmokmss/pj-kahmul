from dropwallalign import (
    Path,
    ThreadPoolExecutor,
    drop,
    json,
    keyboard,
    product,
    rows,
    run,
)


def evade(q):
    x, start, end, back = q
    v = bytearray(drop(x))
    n = x[0]
    for t in range(13168, 13238):
        i = 2 * (t - n)
        v[i] = v[i] & 252 | 2 * (start <= t < end) | (t >= back)
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = evade(q)
    r = next(rows(run(v, False)))
    if r[1] == 82:
        return
    return [-r[1], r[2], q, r[:15]]


if __name__ == "__main__":
    jobs = list(
        product(
            [(3, 12385, 12393)],
            range(13170, 13180),
            range(13202, 13215),
            range(13227, 13238),
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -91 for t in out), out[:1])
    Path("dropevade.json").write_text(json.dumps(out) + "\n")
