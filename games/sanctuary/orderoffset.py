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


def offset(q):
    t, n, i, j = q
    v = bytearray(height((11669, 11670, i, j)))
    for k in range(t, t + n):
        v[2 * k] &= 254
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    return damage(q, offset(q)[: 2 * 12056], 976)


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(5) as pool:
        jobs = list(
            product(
                [11648, 11649, 11658, 11670, 11686],
                range(1, 10),
                range(11678, 11686),
                range(11697, 11702),
            )
        )
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] <= 968 for t in out), out[:1])
    Path("orderoffset.json").write_text(json.dumps(out) + "\n")
