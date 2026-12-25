from lowermissile import (
    Path,
    ThreadPoolExecutor,
    chosen,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
)


def plunge(c):
    drop, left, shoot, turn = c
    v = bytearray(
        chosen[: drop * 2] + keyboard(encode(f"dj l{left} r{815 - drop - left}"))
    )
    v[2 * shoot] |= 136
    v[2 * shoot + 1] |= 128
    v[2 * shoot + 3] |= 2
    if turn:
        v[2 * turn : 2 * turn + 6] = keyboard(encode("rj r rj"))
    return v


def test(c):
    b = plunge(c)
    p = next(rows(run(b, False)))
    if p[4] < 432 * 512 or p[13] < 15:
        return
    a = rows(run(b).split("@ 770 ", 1)[1])
    for r in a:
        if r[4] == 432 * 512 and r[10] & 8 and r[13] >= 15:
            return [r[0], c, r[:15]]


if __name__ == "__main__":
    jobs = list(
        product(
            range(751, 758),
            range(10, 24, 2),
            range(758, 774, 2),
            [0, 778, 780, 782, 784, 786],
        )
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("capsplunge-search.json").write_text(json.dumps(out) + "\n")
