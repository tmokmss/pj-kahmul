import itertools
import json
import os
from pathlib import Path

from run import rows, run
from turnearly import winner

if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    a = list(rows(run(winner)))
    b = [p for p in a if p[1] == 81]
    d = [(q[2] - p[2], q[3] - p[3]) for p, q in itertools.pairwise(b)]
    assert all((t == 0 and x == 0) or (t == 1 and x <= 1535) for t, x in d)
    dx = b[-1][3] - b[0][3]
    second = [b[0][:5], b[-1][:5], dx, b[-1][2] - b[0][2], (dx + 1534) // 1535]
    bombs = {}
    for p in a:
        if p[1] != 82:
            continue
        for s in p[-1].split(" |"):
            if s.startswith("322,") and s.split(",")[4] == "2":
                bombs.setdefault(s.split(",")[1], set()).add(p[2])
    periods = {x: [min(ts), max(ts), len(ts)] for x, ts in bombs.items()}
    union = len(set.union(*bombs.values()))
    boss = [
        next(p[2] for p in a if p[1] == 87 and p[16] == k)
        for k in (400, 410, 411, 420, 421, 1001)
    ]
    assert a[-1][1:3] == [91, 5749]
    out = {"second": second, "bombs": periods, "union": union, "ballos": boss}
    Path("turnlimits.json").write_text(json.dumps(out) + "\n")
    print(out)
