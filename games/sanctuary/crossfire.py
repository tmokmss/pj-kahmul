from concurrent.futures import ThreadPoolExecutor

from paired import delta, src
from run import Path, encode, rows, run
from select_run import compact


def trial(case):
    f, d, n = case
    a = encode(Path(".local/" + f).read_text()) + encode(f"uf{d} ruf{n} uf500")
    b = a[: 2 * (11703 - delta)] + src[2 * 11703 :]
    z = next(rows(run(b, False)))
    if z[0] >= 11770:
        return z[1], z[2], z[7], z[15], case, b


if __name__ == "__main__":
    cases = [
        (f, d, n)
        for d in (1, 2, 3, 8, 12, 20, 30, 50)
        for f in ("reserve14", "paired11")
        for n in range(144, 224)
    ]
    with ThreadPoolExecutor(6) as pool:
        best = []
        for i in range(0, len(cases), 80):
            best = sorted(
                best + list(filter(None, pool.map(trial, cases[i : i + 80]))),
                key=lambda r: (r[0] != 91, r[3], r[1]),
            )[:8]
            if best:
                print(i, best[0][:5], flush=True)
                Path(".local/cross").write_text(compact(best[0][-1]))
                if best[0][0] == 91:
                    break
    print(i + 80)
