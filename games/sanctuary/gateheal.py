import json
import os
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from bypasspilot import prefixes, trial
from gateproof import best, new
from run import encode, rows, run


def test(seed):
    _, _, (entry, used, s) = trial(seed)
    head = encode(prefixes[1] + s)
    assert entry[0] == len(head) // 2

    def playback(keys):
        return list(rows(run(head + keys, seed=seed)))[entry[0] :]

    old = playback(new[6358:7000])
    keys = best[6358:]
    i = 4418 - 3179
    if used is not None:
        keys = keys[: 2 * i] + encode("l") + keys[2 * (i + 217) :]
    a = playback(keys)

    def first(z):
        return next(
            (
                j
                for j, r in enumerate(z)
                if "322,1648,56," in r[-1]
                and any(
                    x.startswith("322,1648,56,") and x.split(",")[4].strip() == "2"
                    for x in r[-1].split("|")
                )
            ),
            None,
        )

    t = next(
        (
            j
            for j, r in enumerate(a[:i])
            if used is None
            and 0 < r[7] <= 12
            and r[-1].startswith("Ended")
            and not keys[2 * j] & 64
            and not keys[2 * j + 1]
        ),
        None,
    )
    if t is not None:
        b = (
            keys[: 2 * t]
            + bytes([keys[2 * t] | 32, 0])
            + best[8838:9270]
            + keys[2 * (t + 1) : 2 * i]
            + encode("l")
            + keys[2 * (i + 217) :]
        )
        z = playback(b)
        assert z[t + 217][7] == 50
    else:
        z = a
    return (
        seed,
        first(old),
        first(a),
        used,
        t,
        a[-1][:8],
        z[-1][:8],
        min(r[3] for r in a),
        min(r[3] for r in z),
    )


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    results = []
    with ThreadPoolExecutor(5) as pool:
        for start in [201001, 202001]:
            data = list(pool.map(test, range(start, start + 64)))
            print(
                Counter((r[1], r[2]) for r in data),
                sum(r[4] is not None for r in data),
                [sum(r[j] < 1500 * 512 for r in data) for j in [7, 8]],
                Counter(r[6][1] for r in data),
                flush=True,
            )
            results.extend(data)
    Path("gateheal.json").write_text(json.dumps(results) + "\n")
