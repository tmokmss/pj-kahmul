import itertools
import json
from concurrent.futures import ThreadPoolExecutor

from run import Path, encode, rows, run

keys = encode(Path("ring.txt").read_text())


def trial(case):
    seed, shift, width, hold = case
    data = (
        keys[: 2 * 12006]
        + encode(
            f"lf{5 + shift} f{26 + width - shift} rf{14 + hold - width} lf2 f{28 - hold}"
        )
        + keys[2 * 12081 :]
    )
    if (shift, width, hold) == (0, 0, 0):
        assert data == keys
    r = next(rows(run(data, False, seed=seed)))
    return seed, shift, width, hold, r[1], r[2], r[7]


if __name__ == "__main__":
    cases = [(12345, *p) for p in itertools.product(range(-2, 3), repeat=3)]
    cases.extend((s, 0, 0, 0) for s in range(98400, 98416))
    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(trial, cases))
    wins = [r for r in results if r[4] == 91]
    print(len(wins), min(wins, key=lambda x: x[5]), [r[4] for r in results[-16:]])
    Path("ring-check.json").write_text(json.dumps(results) + "\n")
