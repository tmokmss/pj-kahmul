import json
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run

a = encode(Path("lap.txt").read_text())


def trial(case):
    length, offset = case
    b = a[: 2 * 10156] + encode(f"r{length} .{292 - length}") + a[2 * 10448 :]
    i = 2 * 11305
    j = 2 * 11390
    k = bytearray(b)
    for u in range(i, j, 2):
        k[u] = b[u] & ~12 | (b[u - 2 * offset] & 12)
    z = next(rows(run(k, False)))
    return length, offset, z[1], z[2], z[7]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        results = list(
            pool.map(trial, [(n, d) for n in range(30, 49) for d in range(-6, 7)])
        )
    print([x for x in results if x[2] == 91])
    Path("tolerance.json").write_text(json.dumps(results) + "\n")
