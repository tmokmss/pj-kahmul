from itertools import product

from closefire import Path, ThreadPoolExecutor, compact, encode, make, rows, run

a = make((11548, 11573, 11618))


def build(c):
    t, k, n = c
    return a[: 2 * t] + encode(f"rf{k} lf{n} f115 .220")


def test(c):
    r = next(rows(run(build(c), False)))
    if r[1] == 91:
        return r[2], -r[7], c


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            filter(
                None,
                pool.map(test, product(range(11690, 11737), range(1, 9), range(1, 4))),
            )
        )
    print(len(out), out[:4])
    Path(".local/lastturn").write_text(repr(out))
    b = build(out[0][2])
    stop = next(r[0] for r in rows(run(b)) if r[1] == 91)
    Path(".local/turnwin").write_text(compact(b[: 2 * stop]))
