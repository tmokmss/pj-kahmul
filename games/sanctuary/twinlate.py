from twinstrike import Path, ThreadPoolExecutor, json, options, os, rows, run, strike


def third(c):
    pair, i = c
    v = strike(pair)
    v[2 * i] |= 128
    v[2 * i + 1] |= 128
    return v


def test(c):
    p = next(rows(run(third(c)[: 2 * 9093], False)))
    a = [
        int(v.split(",")[3])
        for v in p[-1].split("|")
        if v.startswith(("322,368,", "322,336,"))
    ]
    return [max(a), c, a, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    pairs = [
        c
        for s, c, hp, r in json.loads(Path("twinstrike-search.json").read_text())
        if hp[0] <= 968 and options[c[0]][0] + c[1] < 9028
    ]
    jobs = [(c, i) for c in pairs[:100] for i in range(9042, 9056)]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(pairs), len(out), sum(v[0] <= 968 for v in out), out[:2])
    Path("twinlate-search.json").write_text(json.dumps(out) + "\n")
