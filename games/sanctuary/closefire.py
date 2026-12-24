from itertools import product

from leftfire import Path, ThreadPoolExecutor, build, compact, encode, rows, run


def make(c):
    i, j, k = c
    b = build((k, 10, 1, 11719, 2))
    return b[: 2 * i] + encode(f"rjf{j - i} lf{11587 - j}") + b[2 * 11587 :]


def test(c):
    r = next(rows(run(make(c), False)))
    if r[1] == 91:
        return r[2], -r[7], c


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            filter(
                None,
                pool.map(
                    test,
                    product(
                        range(11541, 11559), range(11568, 11586), (11614, 11616, 11622)
                    ),
                ),
            )
        )
    print(len(out), out[:5])
    Path(".local/closefire").write_text(repr(out))
    b = make(out[0][2])
    stop = next(r[0] for r in rows(run(b)) if r[1] == 91)
    Path(".local/closewin").write_text(compact(b[: 2 * stop]))
