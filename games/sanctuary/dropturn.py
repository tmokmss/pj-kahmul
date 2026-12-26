from dropevade import (
    Path,
    ThreadPoolExecutor,
    evade,
    json,
    keyboard,
    product,
    rows,
    run,
)


def turn(q):
    start, end, back, shot = q
    v = bytearray(evade(((3, 12385, 12393), start, end, back)))
    for t in range(13172, 13194):
        i = 2 * (t - 3)
        b = 128 * (t >= shot and (t - shot) % 2 == 0)
        v[i] = v[i] & 127 | b
        v[i + 1] = v[i + 1] & 127 | b
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    r = next(rows(run(turn(q), False)))
    if r[1] == 82:
        return
    return [-r[1], r[2], q, r[:15]]


if __name__ == "__main__":
    jobs = list(
        product(
            range(13172, 13178),
            range(13215, 13220),
            range(13228, 13239),
            range(13175, 13181),
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -91 for t in out), out[:1])
    Path("dropturn.json").write_text(json.dumps(out) + "\n")
