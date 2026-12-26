import json
from pathlib import Path

from keymap import keyboard
from mesahoverearly import early, rows, run
from select_run import compact


def save(q):
    edits, d = q
    v = early(edits)
    return v[: 2 * 11670] + v[2 * (11670 + d) :]


if __name__ == "__main__":
    out = []
    for hp, edits, _ in json.loads(Path("mesahoverearly.json").read_text()):
        if hp > 12:
            break
        for d in range(11):
            v = save((edits, d))
            assert keyboard(v) == v
            r = next(rows(run(v, False)))
            out.append([-r[1], r[2], (edits, d), r[:17]])
    out.sort()
    print(len(out), sum(t[0] == -91 for t in out), out[:1])
    Path("mesahoversave.json").write_text(json.dumps(out) + "\n")
    w = save(out[0][2])
    i = next(r[0] for r in rows(run(w)) if r[1] == 91)
    Path("mesahoverfast.txt").write_text(compact(w[: 2 * i]))
