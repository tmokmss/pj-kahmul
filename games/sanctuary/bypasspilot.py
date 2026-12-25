import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from adaptive import live, pilot
from bypassproof import b, base
from driftheal import item
from select_run import compact

prefixes = [compact(v[: 2 * t]) for v, t in [(base, 1720), (b, 1555)]]


def trial(seed):
    out = []
    for prefix in prefixes:
        start = None

        def choose(r, actions):
            nonlocal start
            if (
                start is None
                and r[1] == 81
                and r[7] <= 10
                and r[-1].startswith("Ended")
            ):
                start = len(actions)
                return "i"
            if start is not None and len(actions) - start <= len(item):
                return item[len(actions) - start - 1]
            return pilot(r, actions)

        s, r = live(prefix, choose, 2416, seed)
        out.append([r[:8], start, s[len(prefix) :]])
    return seed, *out


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        data = list(pool.map(trial, range(197001, 197065)))
    print(
        Counter(
            (x[0][1], y[0][1], x[1] is not None, y[1] is not None) for _, x, y in data
        )
    )
    Path("bypasspilot.json").write_text(json.dumps(data) + "\n")
