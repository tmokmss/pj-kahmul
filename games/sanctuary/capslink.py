from capsfall import Path, ThreadPoolExecutor, best, fall, json, rows, run
from select_run import compact

cases = json.loads(Path("capsfall-search.json").read_text())


def link(k):
    t, c, _ = cases[k]
    return fall(c)[: 2 * (t - 2)] + best[2 * 823 :]


def test(k):
    b = link(k)
    p = next(rows(run(b, False)))
    return [-p[1], p[2], k, p[:15]]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, range(len(cases))))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("capslink-search.json").write_text(json.dumps(out) + "\n")
    assert out[0][0] == -91
    Path("capslink.txt").write_text(compact(link(out[0][2])))
