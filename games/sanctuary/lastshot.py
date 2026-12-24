import json
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run
from select_run import compact

source = encode(Path("volley.txt").read_text())


def downward(i):
    b = source[: 2 * i] + encode("df240 .230")
    r = next(rows(run(b, False)))
    return r[2], r[7], r[1], i, 0


def finish(case):
    i, period = case
    b = bytearray(source)
    for t in range(i, 12767, period):
        b[2 * t + 1] |= 1
        b[2 * (t + 2) + 1] |= 2
    r = next(rows(run(b, False)))
    return r[2], r[7], r[1], i, period


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        scores = list(
            pool.map(
                finish,
                [(i, p) for i in range(12550, 12582) for p in (12, 18, 24, 30, 36, 42)],
            )
        )
        scores.extend(pool.map(downward, range(12606, 12721)))
    z = min(z for z in scores if z[2] == 91 and z[-1] == 0)
    b = source[: 2 * z[3]] + encode("df240 .230")
    end = next(r[0] for r in rows(run(b)) if r[1] == 91)
    Path(".local/downward").write_text(compact(b[: 2 * end]))
    print(z, end)
    Path("lastshot.json").write_text(json.dumps(scores) + "\n")
    print(sorted(z for z in scores if z[2] == 91)[:4])
