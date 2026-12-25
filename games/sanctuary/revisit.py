import itertools
import json
from pathlib import Path

from blastcause import fast
from inputspace import base
from keymap import keyboard
from run import encode, rows, run
from select_run import compact

if __name__ == "__main__":
    turn = encode(".45 j . uj60 .41 l24 .47")
    v = keyboard(base[:6354] + turn)
    trials = []
    controls = []
    for seed in [12345, *range(219001, 219065)]:
        a = list(rows(run(v, seed=seed)))
        controls.append(
            [
                seed,
                *[
                    next(rows(run(keys, False, seed=seed)))[:9]
                    for keys in (fast, encode(Path("keyboard.txt").read_text()))
                ],
            ]
        )
        events = [r[:25] for i, r in enumerate(a) if not i or r[1] != a[i - 1][1]]
        if seed == 12345:
            assert [r[1] for r in events] == [79, 80, 81, 82, 81, 82]
            assert all(r[21] & 256 for r in a[3177:])
            assert all(y[2] - x[2] in (0, 1) for x, y in itertools.pairwise(a))
            assert run(v) == run(base[:6354] + turn) == run(v)
        trials.append([seed, [r[:9] for r in events], a[-1][:9]])
    print(sum(len(t[1]) == 6 for t in trials), trials[0][1][-3:])
    Path("revisit.json").write_text(
        json.dumps({"turn": compact(turn), "trials": trials, "controls": controls})
        + "\n"
    )
