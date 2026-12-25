from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run

src = encode(Path("eyefinish.txt").read_text())


def trial(c):
    t, k = c
    b = src[: 2 * t] + encode(f"rjf{k} l ldf120")
    r = next(rows(run(b[:8520], False)))
    if r[7] and r[4] >= 208 * 512:
        return r[3] // 512, r[4] // 512, r[7], c


if __name__ == "__main__":
    print(next(rows(run(src[:8520], False)))[:10])
    cases = [(t, k) for t in range(4140, 4196) for k in range(22, 57)]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(trial, cases)))
    print(len(cases), len(out), sum(x[0] < 1790 for x in out), out[:2])
    Path(".local/backboost").write_text(repr(out))
