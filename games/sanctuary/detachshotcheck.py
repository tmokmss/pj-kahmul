import os
from collections import Counter

from detachlink import start
from detachshots import Path, ThreadPoolExecutor, base, json, product, rows, run, shots
from keymap import keyboard
from run import encode

winner = encode(Path("detachshots.txt").read_text())


def timing(c):
    b = shots(c)
    p = next(rows(run(b, False)))
    return [c, p[:9]]


def seed(s):
    return [next(rows(run(b, False, seed=s)))[:9] for b in (start, winner)]


def bombs(b, i):
    out = {}
    a = list(rows(run(b[: 2 * (i + 1820)])))
    for r in a[i:]:
        for e in r[-1].split("|"):
            if e.startswith("322,") and e.strip().endswith(",2"):
                out.setdefault(e.split(",")[1], r[:9])
    return {
        "bombs": out,
        "health": [r[:15] for r in a[i : i + 1820] if r[7] != a[r[0] - 1][7]],
    }


if __name__ == "__main__":
    assert winner == keyboard(winner) == shots((1451, 1461, 1462))
    assert shots((1446, 1450, 1463)) == base
    with ThreadPoolExecutor(6) as pool:
        times = list(
            pool.map(
                timing, product(range(1449, 1454), range(1459, 1463), range(1460, 1465))
            )
        )
        samples = dict(
            zip(range(238001, 238065), pool.map(seed, range(238001, 238065)))
        )
    print(
        Counter(r[2] for t, r in times if r[1] == 91),
        Counter((a[1], b[1]) for a, b in samples.values()),
    )
    os.environ["HAZARDS"] = "1"
    result = {
        "timing": times,
        "seeds": samples,
        "old": bombs(start, 6628),
        "control": bombs(base, 7042),
        "new": bombs(winner, 7042),
    }
    Path("detachshotcheck.json").write_text(json.dumps(result) + "\n")
