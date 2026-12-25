import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from adaptive import live, pilot, unpack
from driftheal import item, prefix
from highmargin import best
from run import encode, rows, run

third = unpack(best[6688:])


def test(seed):
    used = None
    entry = None

    def choose(r, actions):
        nonlocal used, entry
        n = len(actions)
        if used is not None and n - used <= len(item):
            return item[n - used - 1]
        if r[1] == 81:
            if used is None and r[7] <= 10 and r[-1].startswith("Ended"):
                used = n
                return "i"
            return pilot(r, actions)
        if r[1] != 82:
            return
        if entry is None:
            entry = n
        i = n - entry - (len(item) if used is not None and used >= entry else 0)
        if i >= 4599 - 3344:
            return
        k = third[i]
        if (
            used is None
            and r[7] <= 12
            and r[-1].startswith("Ended")
            and not set("jpq") & set(k)
        ):
            used = n
            return k.replace(".", "") + "i"
        return k

    s, r = live(prefix, choose, 4600, seed)
    v = encode(s)
    if r[1] == 82 and r[7]:
        v += best[9198:] if used is None else encode("l") + best[9632:]
    end = next(rows(run(v, False, seed=seed)))
    return seed, entry, used, r[:8], end[:8], s[len(prefix) :]


if __name__ == "__main__":
    for first, name in [(185001, "highheal"), (186001, "highrepeat")]:
        with ThreadPoolExecutor(6) as pool:
            out = list(pool.map(test, range(first, first + 128)))
        print(
            Counter((r[7] > 0, e[1], e[3] // 204800) for seed, n, u, r, e, s in out),
            flush=True,
        )
        Path(name + ".json").write_text(json.dumps(out) + "\n")
