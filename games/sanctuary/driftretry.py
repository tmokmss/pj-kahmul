import os
import re
from itertools import pairwise

from driftrock import detach
from shaftrock import (
    Path,
    ThreadPoolExecutor,
    compact,
    cross,
    crossing,
    encode,
    json,
    keyboard,
    live,
    rows,
    run,
    unpack,
)


def switches(a, v):
    starts = {}
    for p, r in pairwise(a):
        if r[1] != 81 or r[2] == p[2]:
            continue
        for x, y in re.findall(r"\|279,(-?\d+),(-?\d+),\d+,(?:100|0)", r[-1]):
            if f"|279,{x}," not in p[-1] and abs(int(y) + 224 - r[4] / 512) < 6:
                starts[x] = r[0]
        if p[7] - r[7] == 10:
            for x, y in re.findall(r"\|279,(-?\d+),(-?\d+),\d+,1[01]0", r[-1]):
                if (
                    x in starts
                    and abs(int(x) - r[3] / 512) < 22
                    and abs(int(y) - r[4] / 512) < 28
                ):
                    k = starts[x] - 2
                    if (
                        a[k][21] == 292
                        and a[k][-1].startswith("Ended")
                        and not v[2 * k] & 32
                    ):
                        yield k, r[0], int(x)


def retry(s, v, at):
    def choose(r, actions):
        if r[1] != 81:
            return
        return unpack(keyboard(encode(cross(r, actions))))[0]

    w = detach(v, at)[: 2 * (at + 219)]
    keys, end = live(compact(w), choose, 3900, s)
    z = encode(keys)
    a = list(rows(run(z, seed=s)))
    assert keyboard(z) == z, (s, at)
    assert a[-1][:15] == end[:15], (s, at, len(z) // 2, a[-1][:15], end[:15])
    return z, a


def trial(s):
    d, v = crossing((s, 0, 11))
    a = list(rows(run(v, seed=s)))
    record = [s, d[2]]
    for k, hit, x in switches(a, v):
        _w, b = retry(s, v, k)
        record.append(
            [k, hit, x, b[k + 219][:15] if len(b) > k + 219 else None, b[-1][:15]]
        )
    return record


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(trial, range(327001, 327033)))
    print(
        len(out),
        sum(len(r) - 2 for r in out),
        sum(any(p[-1][1] == 82 and p[-1][7] > r[1][7] for p in r[2:]) for r in out),
    )
    Path("driftretry.json").write_text(json.dumps(out) + "\n")
