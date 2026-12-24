import json
from itertools import product

from shiftboss import Path, ThreadPoolExecutor, base, encode, rows, run


def test(c):
    t, d = c
    b = base[: 2 * t] + encode(f"{d}120")
    trace = list(rows(run(b)))
    for i, r in enumerate(trace):
        if r[1] == 82:
            first = next((z for z in trace[i:] if z[22] & 2), None)
            if first:
                return c, trace[i - 1][3:9], r[3:9], trace[first[0] - 1][3:9]


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        out = list(
            filter(
                None,
                pool.map(
                    test,
                    product(
                        range(3324, 3348),
                        ["ljf", "rjf", "djf", "ujf", "jf", "lf", "rf", "df"],
                    ),
                ),
            )
        )
    print(len(out), len({tuple(z[1]) for z in out}), {tuple(z[3]) for z in out})
    Path("carry.json").write_text(json.dumps(out) + "\n")
