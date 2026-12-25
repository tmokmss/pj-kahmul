import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from headfinal import final
from headshot import base
from movie import record
from run import rows, run
from select_run import compact

new = final((10956, 34, 3, 1))


def trial(seed):
    return seed, *[
        next(rows(run(b[:18498], False, seed=seed)))[:8] for b in (base, new)
    ]


def split(b):
    a = list(rows(run(b)))
    out = {}
    for name, condition in [
        ("first", lambda r: r[-1].startswith("WaitTicks(900,")),
        ("second", lambda r: r[16] == 222),
        ("eyes", lambda r: r[16] == 400),
        ("final", lambda r: r[16] == 420),
        ("missiles", lambda r: r[16] >= 420 and r[11] == 10),
        ("end", lambda r: r[0] == a[-1][0]),
    ]:
        out[name] = next(
            r[:17] for r in a if (name == "end" or r[1] == 87) and condition(r)
        )
    return out


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        seeds = list(pool.map(trial, range(174001, 174129)))
    data = {"original": split(base), "early": split(new), "seeds": seeds}
    print(Counter((a[1], b[1]) for _, a, b in seeds), data["early"], flush=True)
    Path("headcheck.json").write_text(json.dumps(data) + "\n")
    Path("headcheck.txt").write_text(compact(new[: 2 * (data["early"]["end"][0] - 1)]))
    keys, trace = record("headcheck.txt")
    assert list(rows(trace)) == list(rows(run(keys)))
    print(len(keys) // 2, "updates match")
