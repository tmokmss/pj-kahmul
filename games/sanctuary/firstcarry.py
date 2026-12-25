from firstsync import Path, ThreadPoolExecutor, change, chosen, json, rows, run


def carry(move):
    a = change(move)
    g = int(next(rows(run(a, False)))[-1].split(",")[2].split(")")[0]) - 300
    b = a[: 2 * (12944 + g)] + chosen[2 * 12944 :]
    return b


def test(c):
    b = carry(c)
    p = next(rows(run(b, False)))
    return [-p[1], p[2], c, p[:15]]


if __name__ == "__main__":
    jobs = [c for t, c, p in json.loads(Path("firstsync-search.json").read_text())]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(x[0] == -91 for x in out), out[:2])
    Path("firstcarry-search.json").write_text(json.dumps(out) + "\n")
