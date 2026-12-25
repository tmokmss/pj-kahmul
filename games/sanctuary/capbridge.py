import ast
from collections import Counter

from capturn import Path, ThreadPoolExecutor, a, encode, rows, run


def test(c):
    (t, j), n = c
    b = (a[: 2 * t] + encode(f"lj{j} l120" if j else "l120"))[:1460] + a[2 * n :]
    r = next(rows(run(b, False)))
    return r[1], r[2], r[7], c


if __name__ == "__main__":
    cases = [
        (z[-1], n)
        for z in ast.literal_eval(Path(".local/capturn").read_text())
        if z[0] <= 240
        for n in range(751, 770)
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), Counter(z[0] for z in out), out[-2:])
    Path(".local/capbridge").write_text(repr(out))
