from concurrent.futures import ThreadPoolExecutor

from retreat_check import Path, compact, early, encode, keys, rows, run


def build(c):
    i, j, n, shift = c
    return (early[: 2 * (6175 + i)] + encode(f"rp rjf{j} lf{n} uf190"))[
        : 2 * (6401 - shift)
    ] + keys[2 * 6401 :]


def trial(c):
    b = build(c)
    z = next(rows(run(b[: 2 * (6877 - c[-1])], False)))
    if z[7] and z[16] == 501:
        return -c[-1], -z[7], c, z[3] // 512


if __name__ == "__main__":
    cases = [
        (i, j, n, s)
        for i in range(6)
        for j in range(9, 24)
        for n in range(7, 19)
        for s in (46, 45, 43, 40)
    ]
    with ThreadPoolExecutor(6) as pool:
        hits = []
        for k in range(0, len(cases), 90):
            hits.extend(filter(None, pool.map(trial, cases[k : k + 90])))
            if hits:
                print(k, sorted(hits)[:3], flush=True)
                for z in sorted(hits):
                    b = build(z[2])
                    r = next(rows(run(b, False)))
                    if r[1] == 91:
                        print("saved", r[:3], z)
                        Path(".local/rightwin").write_text(compact(b))
                        break
                if r[1] == 91:
                    break
                hits = []
