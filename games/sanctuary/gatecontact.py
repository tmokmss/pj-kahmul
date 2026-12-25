import json
import os
import re
from pathlib import Path

from arcgate import base
from run import rows, run


def measure(trace, x, y):
    states = [
        (r, int(m[1]))
        for r in trace
        if r[1] == 82 and (m := re.search(rf"\|322,{x},{y},\d+,(\d+)", r[-1]))
    ]
    start = next(r[2] for r, m in states if m == 2)
    count = {
        r[2]
        for r, m in states
        if abs(r[3] - x * 512) == 13 * 512 and abs(r[4] - y * 512) < 20 * 512
    }
    last = states[-1][0][2]
    assert last + 1 == start + 250
    return {
        "x": x,
        "y": y,
        "trigger": start,
        "open": last + 1,
        "contact": len(count),
        "first": min(count, default=None),
    }


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    trace = list(rows(run(base)))
    out = [
        measure(trace, x, y)
        for x, y in [
            (1648, 56),
            (1792, 136),
            (1584, 200),
            (864, 184),
            (672, 200),
            (368, 184),
            (336, 184),
        ]
    ]
    print([(z["x"], z["contact"]) for z in out], sum(z["contact"] for z in out))
    Path("gatecontact.json").write_text(json.dumps(out) + "\n")
