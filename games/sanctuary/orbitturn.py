from orbitline import (
    Path,
    ThreadPoolExecutor,
    compact,
    encode,
    foe,
    json,
    keyboard,
    product,
    rows,
    run,
)

base = encode(Path("orbitline.txt").read_text())


def turn(c):
    start, n, period, phase = c
    b = bytearray(base)
    for i in range(min(n, 13931 - start)):
        j = 2 * (i + start)
        b[j] = b[j] & 240 | (1 if (i + phase) % period < 2 else 2)
    return b


def score(b):
    r = next(rows(run(b, False)))
    if r[7] < 3 or r[16] not in (313, 400, 401):
        return
    eyes = foe(r, 3)
    return [sum(max(0, e[3] - 899) for e in eyes), len(eyes), r[:19], eyes]


def test(c):
    r = score(turn(c))
    if r:
        return [*r[:2], c, *r[2:]]


if __name__ == "__main__":
    assert base == keyboard(base)
    jobs = [
        (t, n, p, f)
        for t, n, p in product(range(13840, 13930, 2), [5, 10, 16, 24], [4, 6, 8])
        for f in range(p)
        if t + n <= 13933
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("orbitturn-search.json").write_text(json.dumps(out[:80]) + "\n")
    Path("orbitturn.txt").write_text(compact(turn(out[0][2])))
