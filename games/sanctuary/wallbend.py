from wallfall import (
    Path,
    ThreadPoolExecutor,
    early_exit,
    fall,
    json,
    keyboard,
    product,
)


def bend(q):
    walkkeys, i, n, d = q
    v = bytearray(fall((walkkeys, i + n + d, 1)))
    v[2 * i : 2 * (i + n)] = bytes([65, 64]) * n
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    return early_exit(q, bend(q))


if __name__ == "__main__":
    walks = [r[2] for r in json.loads(Path("wallwalk.json").read_text())]
    jobs = list(product(walks, range(13240, 13247), [1, 2, 3], [1, 2]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -91 for t in out), out[:1])
    Path("wallbend.json").write_text(json.dumps(out) + "\n")
