from collections import Counter
from itertools import product

from capslink import Path, ThreadPoolExecutor, best, cases, fall, json, link, rows, run
from keymap import keyboard
from run import encode

current = link(24)


def sample(s):
    return [next(rows(run(b, False, seed=s)))[:10] for b in (best, current)]


def timing(c):
    t, s, r = c
    b = fall((t, 15, s, r))[: 2 * 814] + best[2 * 823 :]
    assert b == keyboard(b)
    return [c, next(rows(run(b, False)))[:10]]


if __name__ == "__main__":
    assert current == encode(Path("capslink.txt").read_text()) == keyboard(current)
    assert cases[24][:2] == [816, [753, 15, 773, 782]]
    with ThreadPoolExecutor(6) as pool:
        times = list(
            pool.map(timing, product(range(751, 756), range(771, 776), range(780, 785)))
        )
        seeds = dict(
            zip(range(244001, 244065), pool.map(sample, range(244001, 244065)))
        )
    print(
        Counter(p[2] for c, p in times if p[1] == 91),
        Counter((a[1], b[1]) for a, b in seeds.values()),
    )
    out = {"timing": times, "seeds": seeds}
    for name, b in [("old", best), ("new", current), ("earliest", link(0))]:
        a = list(rows(run(b)))
        shift = len(b) // 2 - 14967
        out[name] = [a[i + shift][:15] for i in (825, 830, 2075, 6439, 7150, 8700)] + [
            a[-1][:15]
        ]
        print(name, out[name][:2], out[name][-1])
    Path("capslinkcheck.json").write_text(json.dumps(out) + "\n")
