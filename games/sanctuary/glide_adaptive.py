import json
from concurrent.futures import ThreadPoolExecutor

from adaptive import Path, encode, live, pilot, rows
from run import run
from select_run import compact

keys = encode(Path("glide.txt").read_text())
prefix = compact(keys[: 2 * 1750])


def test(seed):
    s, r = live(prefix, pilot, 2200, seed)
    if r[1] != 82:
        return seed, [r[:8], None]
    data = encode(s) + keys[2 * 3387 :]
    final = next(rows(run(data, False, seed=seed)))
    return seed, [r[:8], final[:8]]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        results = dict(pool.map(test, range(89321, 89385)))
    Path("glide_adaptive.json").write_text(json.dumps(results) + "\n")
    print(
        sum(b is not None for a, b in results.values()),
        sorted({b[1] for a, b in results.values() if b}),
    )
