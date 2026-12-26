from exitjumpcheck import Path, ThreadPoolExecutor, json, rows, run, selected
from select_run import compact


def trim(v, i, n):
    return v[: 2 * i] + v[2 * (i + n) :]


def test(c):
    b = trim(selected, *c)
    r = next(rows(run(b, False)))
    if r[1] == 91:
        return [r[2], *c]


if __name__ == "__main__":
    a = list(rows(run(selected)))
    jobs = [
        (i, n)
        for n in (2, 4, 6, 8, 1, 3, 5)
        for i in range(215, 14881)
        if a[i + 1][2] > a[i][2]
        and selected[2 * i : 2 * i + 2] != selected[2 * (i + n) : 2 * (i + n) + 2]
    ]
    with ThreadPoolExecutor(6) as pool:
        out = []
        score = 5998
        print(len(jobs), flush=True)
        for j, r in enumerate(pool.map(test, jobs)):
            if j % 500 == 0:
                print(j, len(out), score, flush=True)
            if r:
                out.append(r)
                if r[0] < score:
                    score, i, n = r
                    print(r, flush=True)
                    Path("trimroute.txt").write_text(compact(trim(selected, i, n)))
    Path("trimroute-search.json").write_text(json.dumps(sorted(out)) + "\n")
