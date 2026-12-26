import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from ridgedrop import fall
from ridgeverify import winner as old
from run import encode, rows, run
from storyrun import adjust, counted, folder, menu, replay

winner = encode(Path("ridgepulse.txt").read_text())


def near(q):
    i, n, k = q
    z = (
        fall((i, i + n, k, 3))
        if n > 1
        else old[: 2 * i] + keyboard(encode(f"dj l{k - i - 1} lj3")) + old[504:]
    )
    assert keyboard(z) == z
    return next(rows(run(z, False)))[1:15]


def compare(s):
    return [next(rows(run(z, False, seed=s)))[1:15] for z in (old, winner)]


def inspect(z):
    a = list(rows(run(z)))
    return [
        [t[:11] for t in a if 219 <= t[0] <= 247],
        next((t[:11] for t in a if t[2] == 154), None),
        a[-1][:15],
    ]


if __name__ == "__main__":
    assert winner == fall((219, 221, 244, 3)) == keyboard(winner)
    a = list(rows(run(winner)))
    b = list(rows(run(old)))
    t = replay(menu(adjust(winner)), (folder / "door.dat").read_bytes())
    assert counted(a) == counted(t)
    diff = next(
        ((r[:20], p[:20]) for r, p in zip(a[2239:], b[2244:]) if r[3:20] != p[3:20]),
        None,
    )
    controls = {
        "old": old,
        "new": winner,
        "long": fall((219, 243, 244, 3)),
        "no_down": old[:488] + winner[488:],
        "late": winner[:442] + old[442:],
    }
    details = {k: inspect(z) for k, z in controls.items()}
    samples = list(product(range(217, 222), range(1, 6), range(242, 247)))
    with ThreadPoolExecutor(2) as pool:
        trials = list(zip(samples, pool.map(near, samples)))
        out = dict(zip(range(288001, 288065), pool.map(compare, range(288001, 288065))))
    print(
        t[-1][:15],
        diff,
        sum(r[0] == 91 for _, r in trials),
        {r[0] for group in out.values() for r in group},
    )
    print([(k, v[-1][1:3]) for k, v in details.items()])
    Path("pulseverify.json").write_text(
        json.dumps(
            {
                "story": t[-1][:15],
                "near": trials,
                "seeds": out,
                "controls": details,
                "diff": diff,
            }
        )
        + "\n"
    )
