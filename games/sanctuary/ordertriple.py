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


def triple(q):
    i, j, k = q
    v = bytearray(height((11669, 11670, j, k)))
    v[2 * i] |= 128
    v[2 * i + 1] |= 128
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    return damage(q, triple(q)[: 2 * 12056], 976)


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(5) as pool:
        jobs = list(
            product(range(11650, 11668), range(11676, 11688), range(11691, 11701))
        )
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] <= 968 for t in out), out[:1])
    Path("ordertriple.json").write_text(json.dumps(out) + "\n")
