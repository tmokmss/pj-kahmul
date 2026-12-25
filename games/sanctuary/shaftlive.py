import json
from collections import Counter

from adaptive import live, pilot
from select_run import compact
from shaftcheck import Path, ThreadPoolExecutor, finish, new

prefix = compact(new[:3500])


def check(seed):
    keys, r = live(prefix, pilot, 2200, seed)
    if r[1] != 82:
        return seed, r[:8], None
    from run import encode

    return seed, r[:8], finish(encode(keys) + new[6798:], seed)


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        out = list(pool.map(check, range(152001, 152129)))
    print(Counter(s[1] for _, s, t in out), Counter(t[1] for _, s, t in out if t))
    Path("shaftlive.json").write_text(json.dumps(out) + "\n")
