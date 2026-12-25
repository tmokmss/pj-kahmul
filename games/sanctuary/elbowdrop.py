from capslinkcheck import (
    Path,
    ThreadPoolExecutor,
    current,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
)


def elbow(c):
    drop, turn, second = c
    return current[: 2 * drop] + keyboard(
        encode(f"dj l{turn - drop - 1} lj{second - turn - 1} l dj l45")
    )


def test(c):
    b = elbow(c)
    p = next(rows(run(b[: 2 * 892], False)))
    if p[4] < 548 * 512 or p[3] > 246 * 512:
        return
    a = list(rows(run(b[: 2 * 892]).split("@ 870 ", 1)[1]))
    r = next(r for r in a if r[4] >= 548 * 512 and r[3] <= 246 * 512)
    return [r[0], c, r[:15]]


if __name__ == "__main__":
    jobs = [
        c
        for c in product(range(826, 835), range(843, 861), range(859, 882))
        if c[2] > c[1] + 1
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("elbowdrop-search.json").write_text(json.dumps(out) + "\n")
