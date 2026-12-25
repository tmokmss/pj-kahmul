from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run
from select_run import compact

a = encode(Path("risefree.txt").read_text())


def dash(c):
    i, j, k = c
    return a[: 2 * i] + encode(f"rj r rj{j} r{k} d") + a[2 * 7386 :]


def test(c):
    b = dash(c)
    d = (len(a) - len(b)) // 2
    r = next(rows(run(b[: 2 * (7422 - d)], False)))
    if r[1] == 88:
        return r[2], d, c


if __name__ == "__main__":
    cases = [
        (i, j, k)
        for i in range(7286, 7302)
        for j in range(32, 50)
        for k in range(5, 19, 2)
        if 7337 <= i + j + k + 3 <= 7360
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:3])
    Path(".local/pressdoor").write_text(repr(out))
    if out:
        b = dash(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 88)
        Path("pressdoor.txt").write_text(compact(b[: 2 * t]))
