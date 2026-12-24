import json
from concurrent.futures import ThreadPoolExecutor

from adaptive import live, pilot
from run import Path, encode
from select_run import compact

keys = encode(Path("capsule.txt").read_text())
prefix = compact(keys[:3500])


def cross(seed, mode, delay=False):
    pending = []
    opportunities = []

    def choose(r, a):
        if r[1] != 81:
            return
        if pending:
            return pending.pop()
        key = pilot(r, a)
        if (
            r[10] & 8
            and not r[9]
            and "j" in key
            and "i" not in key
            and r[3] < 148 * 8192
        ):
            opportunities.append(len(a))
            if mode == -1 or mode == len(opportunities):
                if delay:
                    return key.replace("j", "")
                pending.extend(["rjs", "e", "."])
                return key + "i"
        return key

    s, z = live(prefix, choose, 2250, seed)
    return [z[1], z[2], z[7], z[0], s.count("i"), len(opportunities)]


def compare(seed):
    base = cross(seed, 0)
    cases = [base] + [cross(seed, j + 1) for j in range(base[5])]
    winner = max(
        range(len(cases)),
        key=lambda i: (cases[i][0] == 82, cases[i][2] * 6 - cases[i][1]),
    )
    delayed = [base] + [cross(seed, j + 1, True) for j in range(base[5])]
    control = max(delayed, key=lambda z: (z[0] == 82, z[2] * 6 - z[1]))
    return [seed, base, cross(seed, -1), cases[winner], winner, control]


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        a = list(pool.map(compare, [12345, *range(57200, 57264)]))
    Path("forecast.json").write_text(json.dumps(a, indent=2) + "\n")
