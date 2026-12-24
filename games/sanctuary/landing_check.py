import itertools
import json
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run

source = encode(Path(".local/land10709").read_text())


def test(case):
    seed, offsets = case
    i, j, k = offsets
    b = source[: 2 * 10621] + encode(
        f"ruf{17 + i} q djf{15 + j - i} rdf{16 + k - j} df{38 - k} us"
    )
    if not any(offsets):
        assert b == source
    trace = list(rows(run(b, seed=seed)))
    z = trace[-1]
    return [
        seed,
        offsets,
        z[0],
        z[1],
        z[7],
        z[15],
        z[16],
        z[24],
        sum(r[0] > 10659 and r[16] == 204 for r in trace),
    ]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        holdout = list(pool.map(test, [(s, [0] * 3) for s in range(96341, 96349)]))
        timings = list(
            pool.map(
                test, [(12345, t) for t in itertools.product(range(-1, 2), repeat=3)]
            )
        )
    print(
        [r[3] for r in holdout],
        sum(r[-2] and r[-3] == 222 and not r[-1] for r in timings),
    )
    Path("landing-check.json").write_text(
        json.dumps({"holdout": holdout, "timings": timings}) + "\n"
    )
