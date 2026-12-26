import os
from statistics import median
from sys import argv

from adaptive import cross, live, unpack
from hammerreturncheck import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    rows,
    run,
    selected,
)
from select_run import compact

v = selected[2]
reference = list(rows(run(v[:13212])))
moves = unpack(v[:13212])
prefix = compact(v[:4070])


def trial(c):
    seed, limit = c
    change = None

    def choose(r, actions):
        nonlocal change
        i = r[0]
        if r[1] != 81:
            return
        if (
            change is None
            and r[-1].startswith("Ended")
            and r[21] == 292
            and (
                limit == 0
                or i >= 6606
                or max(abs(r[h] - reference[i][h]) for h in [3, 4]) > 512 * limit
                or r[7] < 30
            )
        ):
            change = i
        if change is None:
            return moves[i] if i < len(moves) else None
        move = cross(r, actions)
        return unpack(keyboard(encode(move)))[0]

    keys, r = live(prefix, choose, 4800, seed)
    b = encode(keys)
    assert b == keyboard(b)
    actual = next(rows(run(b, False, seed=seed)))[:15]
    assert actual == r[:15], (c, actual, r[:15])
    return [seed, limit, change, r[:15], compact(b[4070:])]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    start, count, *limits = map(int, argv[1:])
    with ThreadPoolExecutor(5) as pool:
        data = list(
            pool.map(
                trial, [(s, l) for s in range(start, start + count) for l in limits]
            )
        )
    for limit in limits:
        ok = [p for _, l, _, p, _ in data if l == limit and p[1] == 82]
        print(
            limit,
            len(ok),
            median(p[2] for p in ok) if ok else None,
            sum(p[7] >= 40 for p in ok),
        )
    Path(f"rockhandoff-{start}.json").write_text(json.dumps(data) + "\n")
