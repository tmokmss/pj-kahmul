import itertools
import json
from pathlib import Path
from profile import build

from keymap import keyboard
from run import encode, root, rows, run

v = encode(Path("dashcarry.txt").read_text())


def inspect(v, seed=12345):
    assert keyboard(v) == v
    a = list(rows(run(v, seed=seed)))
    pairs = [
        (p, q) for p, q in itertools.pairwise(a) if p[1] == q[1] and q[2] == p[2] + 1
    ]
    return {
        "end": a[-1][:3],
        "max_velocity": [max(abs(r[j]) for r in a) for j in (5, 6)],
        "max_delta": [max(abs(q[j] - p[j]) for p, q in pairs) for j in (3, 4)],
        "over": [
            [p[0], p[1], q[3] - p[3], q[4] - p[4], p[5:11], q[5:11]]
            for p, q in pairs
            if max(abs(q[j] - p[j]) for j in (3, 4)) > 1535
        ],
    }


if __name__ == "__main__":
    assert (root.parents[1] / "user/Profile.dat").read_bytes() == build("G")
    out = {"baseline": inspect(v)}
    for i in (2052, 2053, 2054):
        w = v[: 2 * i] + encode("r rjo11")
        out[str(i)] = [r[:11] for r in rows(run(w)) if r[0] >= 2052]
    for seed in range(226001, 226065):
        out[str(seed)] = inspect(v, seed)
    Path("speedlimits.json").write_text(json.dumps(out, indent=1))
    print(out["baseline"])
    for i in (2052, 2053, 2054):
        print(i, out[str(i)][7])
    print(max((r["max_delta"][0], s) for s, r in out.items() if isinstance(r, dict)))
