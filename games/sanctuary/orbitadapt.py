import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from statistics import median

from adaptive import cross, live, unpack
from keymap import keyboard
from run import encode, rows, run
from select_run import compact

v = encode(Path("orbitshift.txt").read_text())
a = list(rows(run(v[: 2 * 6597])))
moves = unpack(v)
prefix = compact(v[: 2 * 2244])


def trial(q):
    s, limit = q
    start = None

    def choose(r, actions):
        nonlocal start
        i = r[0]
        if r[1] != 81:
            return
        if (
            start is None
            and r[-1].startswith("Ended")
            and r[21] == 292
            and (
                not limit
                or i >= 6597
                or max(abs(r[k] - a[i][k]) for k in (3, 4)) > 512 * limit
                or r[7] < 30
            )
        ):
            start = i
        if start is None:
            return moves[i] if i < 6597 else None
        return unpack(keyboard(encode(cross(r, actions))))[0]

    keys, r = live(prefix, choose, 5300, s)
    b = encode(keys)
    assert keyboard(b) == b
    assert next(rows(run(b, False, seed=s)))[:15] == r[:15]
    summary = [s, limit, start, r[:15]]
    if r[1] == 82:
        rest = bytearray(v[2 * 6597 :])
        if r[11] != 1:
            rest[2 * 40 + 1] |= 2 if r[11] == 12 else 1
        z = b + rest
        t = list(rows(run(z, seed=s)))
        bomb = next(
            (x[2] for x in t if re.search(r"\|322,1648,56,\d+,2\b", x[-1])), None
        )
        summary += [bomb, t[-1][:15], compact(b[2 * 2244 :])]
    return summary


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    limits = [0, 4, 12]
    for start in (271001, 272001):
        with ThreadPoolExecutor(4) as pool:
            results = list(
                pool.map(
                    trial, [(s, l) for s in range(start, start + 32) for l in limits]
                )
            )
        scores = []
        for l in limits:
            ok = [r for r in results if r[1] == l and r[3][1] == 82]
            hits = [r[4] for r in ok if r[4]]
            print(
                start,
                l,
                len(ok),
                median([r[3][2] for r in ok] or [0]),
                len(hits),
                min(hits or [0]),
                flush=True,
            )
            scores.append((-len(hits), -len(ok), l))
        limits = [min(scores)[2]]
        Path(f"orbitadapt-{start}.json").write_text(json.dumps(results) + "\n")
