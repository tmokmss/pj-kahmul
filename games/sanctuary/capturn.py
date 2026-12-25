from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run

a = encode(Path("fusejoin.txt").read_text())


def test(c):
    t, j = c
    b = a[: 2 * t] + encode(f"lj{j} l120" if j else "l120")
    r = next(rows(run(b[:1460], False)))
    if r[7] and r[4] >= 510 * 512:
        return r[3] // 512, r[4] // 512, r[12], r[13], c


if __name__ == "__main__":
    cases = [(t, j) for t in range(651, 691) for j in range(9)]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), sum(z[0] <= 240 for z in out), out[:2])
    Path(".local/capturn").write_text(repr(out))
