import json
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from select_run import compact
from shortjoin import cut
from storyrun import adjust, counted, folder, menu, replay

b = encode(Path("shortmesa.txt").read_text())


def leave(v, n):
    return v[: 2 * 11494] + v[2 * (11494 + n) :]


def check(delta):
    t, j, e = delta
    v = cut(([7800 + t, 7, 15 + j, 1], 4 + e, 4, 3))
    v = leave(v[: 2 * 8353] + b[2 * 8353 : 2 * 8365] + v[2 * 8365 :], 4)
    r = next(rows(run(v, False)))
    return [delta, r[1], r[2], r[7]]


if __name__ == "__main__":
    out = []
    for n in range(6):
        r = next(rows(run(leave(b, n), False)))
        out.append([n, r[1], r[2], r[7]])
    print(out)
    n = min((x for x in out if x[1] == 91), key=lambda x: x[2])[0]
    v = leave(b, n)
    assert keyboard(v) == v and all(x & 3 != 3 and x & 12 != 12 for x in v[::2])
    path = Path("shortexit.txt")
    if path.exists():
        assert encode(path.read_text()) == v
    path.write_text(compact(v))
    a = list(rows(run(v)))
    w = menu(adjust(v))
    t = replay(w, (folder / "door.dat").read_bytes())
    assert counted(a) == counted(t) and t[-1][1] == 91 and keyboard(w) == w
    print(t[-1][:8])
    seeds = range(262001, 262065)

    def test(seed):
        return next(rows(run(v, False, seed=seed)))[:15]

    with ThreadPoolExecutor(4) as pool:
        cases = list(pool.map(check, product(range(-2, 3), repeat=3)))
        trials = dict(zip(seeds, pool.map(test, seeds)))
    print(
        sum(r[1] == 91 for r in cases),
        sum(r[2] == 5914 and r[1] == 91 for r in cases),
        sum(r[1] == 81 for r in trials.values()),
    )
    Path("shortexit-check.json").write_text(
        json.dumps({"exit": out, "story": t[-1][:15], "timing": cases, "seeds": trials})
        + "\n"
    )
