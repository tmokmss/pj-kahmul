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


def angle(q):
    release, start, j, k = q
    v = bytearray(height((release, start, j, k)))
    v[2 * 11657] |= 128
    v[2 * 11657 + 1] |= 128
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    return damage(q, angle(q)[: 2 * 12056], 976)


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    positions, _ = json.loads(Path("orderheight.json").read_text())
    angles = [q for q, x, y in positions if 168 * 512 <= y <= 171 * 512]
    with ThreadPoolExecutor(5) as pool:
        jobs = [
            (*q, j, k)
            for q, j, k in product(angles, range(11681, 11687), range(11694, 11701))
        ]
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] <= 968 for t in out), out[:1])
    Path("orderangle.json").write_text(json.dumps(out) + "\n")
