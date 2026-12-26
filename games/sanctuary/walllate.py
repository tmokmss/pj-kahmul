from wallendcheck import Path, ThreadPoolExecutor, json, new, rows, run
from wallswap import combinations, invert

times = list(range(12993, 13031)) + list(range(13031, 13067, 3))


def late(q):
    return invert(new, times, q, True)


def test(q):
    v = late(q)
    if v is None:
        return
    r = next(rows(run(v[: 2 * 13068], False)))
    if r[7] < 22 or r[15] > 8:
        return
    return [r[15], q, r[:17]]


if __name__ == "__main__":
    jobs = list(combinations(times, 2))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == 0 for t in out), out[:1])
    Path("walllate.json").write_text(json.dumps(out) + "\n")
