from collections import Counter

from backtalk import Path, ThreadPoolExecutor, approach, ast, rows, run, src


def join(z):
    t = z[0] + 1504
    return approach(z[-1])[: 2 * t] + src[8726:]


def test(z):
    r = next(rows(run(join(z), False)))
    return r[1], r[2], r[7], z


if __name__ == "__main__":
    options = ast.literal_eval(Path(".local/backtalk").read_text())
    cases = [z for z in options if z[0] < 2859 and z[1] <= -14]
    print(len(cases), cases[:1], flush=True)
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, cases))
    print(Counter(z[0] for z in out), [z for z in out if z[0] == 91][:1])
    Path(".local/backjoin").write_text(repr(out))
