from orderheight import (
    Path,
    ThreadPoolExecutor,
    damage,
    height,
    json,
    keyboard,
    os,
    product,
)


def speed(q):
    n, i, j = q
    v = bytearray(height((11669, 11670, i, j)))
    for t in range(11608, 11648):
        shoot = 128 * (t >= 11648 - 2 * n and t % 2 == 0)
        v[2 * t : 2 * t + 2] = bytes(
            [v[2 * t] & 127 | shoot, v[2 * t + 1] & 127 | shoot]
        )
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    return damage(q, speed(q)[: 2 * (11722 if q[2] == 11710 else 12056)], 988)


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(5) as pool:
        first = sorted(
            filter(
                None, pool.map(test, product(range(21), range(11669, 11690), [11710]))
            )
        )
        jobs = [(n, i, j) for _, (n, i, _), hp, r in first for j in range(i + 4, 11701)]
        print(len(first), len(jobs), flush=True)
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(out), sum(t[0] <= 968 for t in out), out[:1])
    Path("orderspeed.json").write_text(json.dumps([first, out]) + "\n")
