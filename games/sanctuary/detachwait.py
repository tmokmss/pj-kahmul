from detachkingfire import (
    Path,
    ThreadPoolExecutor,
    cases,
    compact,
    firing,
    json,
    product,
    rows,
    run,
)


def wait(c):
    n, h = c
    b = firing((n, 0, 0))
    i = 2 * (cases[n][-1][0] + 20)
    return b[:i] + b[i : i + 2] * h + b[i:]


def test(c):
    b = wait(c)
    p = next(rows(run(b, False)))
    return [-p[1], p[2], c]


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, product([18, 19, 20, 21, 22, 23], range(1, 21))))
    print(len(out), sum(x[0] == -91 for x in out), out[:5])
    Path("detachwait-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("detachwait.txt").write_text(compact(wait(out[0][-1])))
