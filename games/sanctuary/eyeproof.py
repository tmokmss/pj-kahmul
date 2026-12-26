import json
from pathlib import Path

from eyelinger import change, winner
from run import rows, run
from select_run import compact


def detail(z):
    a = list(rows(run(z)))
    i = next(i for i, t in enumerate(a) if t[16] == 222 and t[1] == 87)
    return {
        "boundary": [t[:19] for t in a[i - 2 : i + 5]],
        "last": a[-1][:19],
        "after": [
            next((t[:19] for t in a if t[1] == 87 and t[16] == phase), None)
            for phase in (301, 311, 400, 421)
        ],
    }


if __name__ == "__main__":
    q = (14484, 16, 1, 11)
    z = change(q)
    variants = {"old": winner, "new": z, "no_menu": change((14484, 16, 1, 0))}
    data = {k: detail(v) for k, v in variants.items()}
    assert data["no_menu"] == data["old"]
    a = data["new"]
    assert [t[15] for t in a["boundary"][1:5]] == [0, 1188, 1176, 1176]
    print(a["after"], a["last"])
    Path("eyeproof.txt").write_text(compact(z))
    Path("eyeproof.json").write_text(json.dumps(data) + "\n")
