import json
from pathlib import Path

from run import rows, run
from seamglide import base, glide
from select_run import compact


def join(c):
    v = glide(c) + base[8826:]
    t = next(r[0] for r in rows(run(v)) if r[1] == 85)
    return v[: 2 * t] + base[12926:] + bytes(160)


if __name__ == "__main__":
    out = []
    for r in json.loads(Path(".local/seamglide").read_text()):
        if r[0] == -82:
            continue
        v = join(r[-1])
        a = list(rows(run(v)))
        out.append((-a[-1][1], a[-1][2], a[-1][15], r[-1]))
    out.sort()
    print(out)
    Path(".local/seamjoin").write_text(json.dumps(out))
    if out[0][0] == -91 and out[0][1] < 6473:
        v = join(out[0][-1])
        t = next(r[0] for r in rows(run(v)) if r[1] == 91)
        Path("seamjoin.txt").write_text(compact(v[: 2 * t]))
