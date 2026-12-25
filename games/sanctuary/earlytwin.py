from slopeblastcheck import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    os,
    product,
    route,
    rows,
    run,
)


def shot(c):
    release, first, gap = c
    v = bytearray(route[: 2 * 9055])
    for i in range(8940, 8988):
        for offset in (0, 1):
            n = 2 * i + offset
            if i < 8975:
                v[n] = v[n] & 191 | (64 if i < release else 0)
            if i >= first - 6:
                v[n] = v[n] & 127 | (128 if i in (first, first + gap) else 0)
        if i == first - 6:
            v[2 * i + 1] |= 1
    return v


def test(c):
    b = shot(c)
    assert b == keyboard(b)
    p = next(rows(run(b, False)))
    hp = [
        int(t.split(",")[3])
        for t in p[-1].split("|")
        if t.startswith(("322,368,", "322,336,"))
    ]
    return [sum(hp), c, hp, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product(range(8944, 8964), range(8946, 8972), [4, 7, 12]))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(p[0] < 2000 for p in out), out[:2])
    Path("earlytwin-search.json").write_text(json.dumps(out) + "\n")
