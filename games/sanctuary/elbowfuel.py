from elbowglide import Path, ThreadPoolExecutor, current, encode, glide, json, rows, run


def save(c):
    path, n = c
    k, i, h = path
    b = glide((k, i, h - n))
    at = len(b) - len(current) + 2 * 1148
    return b[:at] + encode(f"l{n}") + b[at:]


def test(c):
    b = save(c)
    d = (len(current) - len(b)) // 2
    p = next(rows(run(b[: 2 * (1490 - d)], False)))
    if p[4] != 1520 * 512 or p[5] != 1535:
        return
    q = next(rows(run(b[: 2 * (2070 - d)], False)))
    return [q[1], q[2], c, p[:15], q[:15]]


if __name__ == "__main__":
    source = json.loads(Path("elbowglide-search.json").read_text())
    jobs = [
        (c, n)
        for _, d, c, p in source
        if d >= 13
        for n in [2, 4, 6, 8, 10]
        if n + p[8] >= 5
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == 81 for r in out), out[:1])
    Path("elbowfuel-search.json").write_text(json.dumps(out) + "\n")
