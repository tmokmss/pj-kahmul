import ast

from backboost import Path, ThreadPoolExecutor, encode, rows, run, src


def approach(c):
    t, k, i = c
    return src[: 2 * t] + encode(f"rjf{k} ldf{i} ljf5 l ljf50 lf145")


def test(c):
    r = next(rows(run(approach(c)[:8740], False)))
    if r[7] and "900," in r[-1].split("|")[0]:
        return r[2], -r[7], r[3] // 512, c


if __name__ == "__main__":
    cases = [
        (*z[-1], i)
        for z in ast.literal_eval(Path(".local/backboost").read_text())
        if z[0] < 1790
        for i in range(44, 144, 4)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(z[0] < 2859 for z in out), out[:2])
    Path(".local/backtalk").write_text(repr(out))
