from elbowdrop import (
    Path,
    ThreadPoolExecutor,
    current,
    elbow,
    encode,
    json,
    keyboard,
    rows,
    run,
)

cases = json.loads(Path("elbowdrop-search.json").read_text())


def glide(c):
    k, start, n = c
    return (
        elbow(cases[k][1])[: 2 * start]
        + keyboard(encode(f"lj{n}"))
        + current[2 * 930 :]
    )


def test(c):
    b = glide(c)
    d = len(current) // 2 - len(b) // 2
    p = next(rows(run(b[: 2 * (1270 - d)], False)))
    if p[7] != 50 or p[4] < 800 * 512 or p[3] > 65 * 512:
        return
    return [-p[4], d, c, p[:15]]


if __name__ == "__main__":
    unique = {}
    for k, (t, _, p) in enumerate(cases):
        unique.setdefault(tuple(p[3:9]), k)
    jobs = [
        (k, cases[k][0] + wait, n)
        for k in list(unique.values())[:90]
        for wait in range(3, 7)
        for n in range(26, 35)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("elbowglide-search.json").write_text(json.dumps(out) + "\n")
