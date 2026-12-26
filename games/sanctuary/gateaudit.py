import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from gatedip import dip
from pressglide import record
from run import rows, run


def audit(q):
    v = dip(q) if q else record
    a = list(rows(run(v)))
    marks = []
    for x in (368, 336):
        p = next(
            (
                r
                for r in a[11660:12200]
                if any(
                    s.startswith(f"322,{x},") and s.split(",")[4] == "2"
                    for s in r[-1].split(" |")
                )
            ),
            None,
        )
        marks.append(p[:10] if p else None)
    at = next((r for r in a[11660:] if r[2] == 2957), None)
    hp = (
        [
            s.split(",")[:5]
            for s in at[-1].split(" |")
            if s.startswith(("322,336,", "322,368,"))
        ]
        if at
        else []
    )
    return [q, marks, hp, a[-1][:10]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    entries = json.loads(Path("gatedip.json").read_text())
    jobs = [None] + [
        q for high, _, _, q, _ in entries if high <= max(entries[0][0], 968)
    ]
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(audit, jobs))
    Path("gateaudit.json").write_text(json.dumps(out) + "\n")
    print(len(out), out[:1])
