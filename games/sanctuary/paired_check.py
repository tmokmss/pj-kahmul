import itertools
import json
from concurrent.futures import ThreadPoolExecutor

from overlap import Path, encode, route, rows, run
from paired import c, t

keys = encode(Path("overlap.txt").read_text())


def replay(case):
    seed, a, b, d = case
    if a or b or d:
        pause, jump, delay, idx, move, wait = c
        head = route((pause + a, jump + b, delay - a - b, idx, move, wait))
        data = head[: 2 * t] + keys[2 * t :]
        if d:
            pos = 2 * (12032 - 224)
            cut = pos + min(0, 2 * d)
            adjusted = bytearray(data)
            adjusted[cut] ^= 2
            data = bytes(adjusted)
    else:
        data = keys
    r = next(rows(run(data, False, seed=seed)))
    return (seed, a, b, d, r[0], r[1], r[2], r[7])


if __name__ == "__main__":
    assert keys[: 2 * t] == route(c)[: 2 * t]
    cases = [(12345, *v) for v in itertools.product(range(-1, 2), repeat=3)]
    cases.extend((seed, 0, 0, 0) for seed in range(110001, 110129))
    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(replay, cases))
    for subset in [results[:27], results[27:]]:
        print(
            len(subset),
            {m: sum(r[5] == m for r in subset) for m in {r[5] for r in subset}},
        )
    Path("paired-check.json").write_text(json.dumps(results) + "\n")
