from itertools import product

from adaptive import live
from select_run import compact
from stonefront import Path, ThreadPoolExecutor, base

prefix = compact(base[:3452])


def controller(c):
    delay, hold, cut, phase = c

    def pilot(r, actions):
        i = len(actions)
        prev = i and "j" in actions[-1]
        if i < delay:
            jump = False
        elif r[10] & 56:
            jump = not prev
        elif r[8] <= cut:
            jump = False
        elif r[6] < 0 and r[5] < 1200:
            jump = not prev or (
                len(actions) >= hold and any("j" not in a for a in actions[-hold:])
            )
        else:
            jump = not prev or r[5] >= 1200
        return "r" + ("j" if jump else "") + ("s" if (i + phase) % 2 else "")

    return pilot


def test(c):
    keys, r = live(prefix, controller(c), 471)
    return -(r[3] // 512), -r[7], r[4] // 512, c, keys


if __name__ == "__main__":
    cases = list(product(range(0, 33, 2), (1, 2, 3, 5), (0, 2, 6), (0, 1)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, cases))
    safe = [z for z in out if z[1] <= -45]
    print(
        len(out),
        len(safe),
        sum(z[0] <= -1255 for z in safe),
        [z[:4] for z in safe[:2]],
        out[0][:4],
    )
    Path(".local/stonepilot").write_text(repr(out))
