import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from adaptive import live, pilot, unpack
from driftexit import b, prefix
from run import encode, rows, run

item = unpack(b[9242:9674])


def test(seed):
    start = None

    def choose(r, actions):
        nonlocal start
        if start is None and r[1] == 81 and r[7] <= 10 and r[-1].startswith("Ended"):
            start = len(actions)
            return "i"
        if start is not None and len(actions) - start <= len(item):
            return item[len(actions) - start - 1]
        return pilot(r, actions)

    _, old = live(prefix, pilot, 2200, seed)
    s, r = live(prefix, choose, 2416, seed)
    v = encode(s)
    if start is not None:
        v += b[6688:9240] + encode("l") + b[9674:]
    else:
        v += b[6688:]
    end = next(rows(run(v, False, seed=seed)))[:8] if r[1] == 82 else None
    return seed, old[:8], start, r[:8], end, s[len(prefix) :]


if __name__ == "__main__":
    for first, file in [(183001, "driftheal.json"), (184001, "driftrepeat.json")]:
        with ThreadPoolExecutor(5) as pool:
            data = list(pool.map(test, range(first, first + 128)))
        print(
            Counter(
                (o[1], t is not None, r[1], e and e[1]) for _, o, t, r, e, s in data
            )
        )
        Path(file).write_text(json.dumps(data) + "\n")
