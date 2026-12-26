import json
from pathlib import Path

from blastarcseed import control
from blastdrift import base
from keymap import keyboard
from run import rows, run
from select_run import compact


def join(q):
    v = control(q)
    r = next(r for r in rows(run(v[: 2 * 11240]).split("@ 11100 ", 1)[1]) if r[1] == 85)
    return v[: 2 * r[0]] + base[2 * 11002 :]


if __name__ == "__main__":
    out = []
    for stage, _, q, _ in json.loads(Path("blastarcseed-search.json").read_text()):
        if stage != -88:
            continue
        v = join(q)
        assert keyboard(v) == v
        r = next(rows(run(v, False)))
        out.append([-r[1], r[2], q, r[:15]])
    out.sort()
    print(len(out), out[:1])
    Path("blastarcdoor-search.json").write_text(json.dumps(out) + "\n")
    Path("blastarcdoor.txt").write_text(compact(join(out[0][2])))
