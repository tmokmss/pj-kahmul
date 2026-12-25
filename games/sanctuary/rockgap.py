from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run
from select_run import compact

base = encode(Path("skyland.txt").read_text())


def route(c):
    i, j, k = c
    return base[:4496] + encode(f"rjf{i} r rjf50 rf{j} rjf{k} r rjf2") + base[4712:]


def test(c):
    b = route(c)
    n = (len(b) - len(base)) // 2
    r = next(rows(run(b[: 2 * (3469 + n)], False)))
    if r[1] == 82 and r[7] >= 40 and r[2] < 1965:
        z = next(rows(run(b, False)))
        return r[2], -r[7], z[1], z[2], c


if __name__ == "__main__":
    cases = [
        (i, j, k)
        for i in range(1, 40, 2)
        for j in range(1, 22, 3)
        for k in range(1, 22, 3)
        if i + j + k < 53
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:3])
    Path(".local/rockgap").write_text(repr(out))
    if out:
        b = route(out[0][-1])
        t = next(r[0] for r in rows(run(b)) if r[1] == 82)
        Path("rockgap.txt").write_text(compact(b[: 2 * t]))
