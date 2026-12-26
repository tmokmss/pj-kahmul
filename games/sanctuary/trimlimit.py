from run import encode
from trimstack import Path, ThreadPoolExecutor, compact, json, rows, run, trim

v = encode(Path("trimsix.txt").read_text())


def test(c):
    i, n = c
    b = trim(v, i, n)
    r = next(rows(run(b, False)))
    if r[1] == 91:
        return [r[2], i, n]
    return [None, r[1]]


if __name__ == "__main__":
    jobs = [
        (i, n)
        for n in range(1, 5)
        for i in range(len(v) // 2 - n + 1)
        if v[2 * i : 2 * i + 2] != v[2 * (i + n) : 2 * (i + n + 1)]
    ]
    with ThreadPoolExecutor(6) as pool:
        print(len(jobs), flush=True)
        results = list(pool.map(test, jobs))
    out = sorted(r for r in results if r[0] is not None)
    print(len(out), out[:5])
    Path("trimlimit-search.json").write_text(
        json.dumps(list(zip(jobs, results))) + "\n"
    )
    if out and out[0][0] < 5987:
        Path("trimlimit.txt").write_text(compact(trim(v, *out[0][1:])))
