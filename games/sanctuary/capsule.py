from concurrent.futures import ThreadPoolExecutor
from itertools import product

from run import Path, encode, rows, run
from select_run import compact

src = encode(Path("finish.txt").read_text())


def probe(args):
    i, n, j = args
    k = src[: i * 2] + encode(f"d f121 l{n} r{j} rj50 r20 rf380")
    z = next(rows(run(k, False)))
    if z[7] == 50 and z[3] >= 280 * 512 and z[4] == 1552 * 512:
        return z[2], i, n, j


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        result = sorted(
            filter(
                None,
                pool.map(
                    probe, product([1142, 1143, 1144], range(15, 28), range(9, 31))
                ),
            )
        )
        print(len(result), result[:4], flush=True)
        for _, i, n, j in result[:20]:
            k = src[: i * 2] + encode(f"d f121 l{n} r{j} rj50 r20 rf380")
            a = list(rows(run(k)))
            end = next(
                (
                    r[0]
                    for r in a
                    if r[0] > 1350
                    and r[3] >= 264 * 512
                    and r[4] == 1552 * 512
                    and r[-1].startswith("Ended")
                ),
                None,
            )
            if not end:
                continue
            for delay in range(3):
                b = k[: 2 * (end + delay)] + src[2 * 1450 :] + bytes(300)
                out = run(b)
                a = list(rows(out))
                if any(r[1] == 81 for r in a):
                    print(
                        i,
                        n,
                        j,
                        end,
                        delay,
                        next(r[:8] for r in a if r[1] == 81),
                        a[-1][:8],
                        flush=True,
                    )
                    if a[-1][1] == 91:
                        Path(".local/capsule").write_text(
                            compact(b[: 2 * next(r[0] for r in a if r[1] == 91)])
                        )
                        raise SystemExit
