import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from highheal import prefix
from highheal import test as heal
from run import encode, rows, run
from shelfcheck import b, base


def test(seed):
    _, _, u, r, _, s = heal(seed)
    if r[1] != 82 or r[7] == 0:
        return seed, r[:8], None, None
    head = encode(prefix + s)
    out = []
    for v in (base, b):
        data = head + (v[9198:] if u is None else encode("l") + v[9632:])
        a = list(rows(run(data, seed=seed)))
        assert a[len(head) // 2][:8] == r[:8]
        cross = next((x[2] for x in a if x[1] == 82 and x[3] <= 672 * 512), None)
        talk = next(
            (x[2] for x in a if x[1] == 82 and x[-1].startswith("Running(901,")), None
        )
        out.append([cross, talk, a[-1][:8]])
    return seed, r[:8], *out


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        data = list(pool.map(test, range(194001, 194065)))
    print(
        Counter(
            tuple(bool(v and v[i]) for v in row[2:] for i in (0, 1)) for row in data
        )
    )
    Path("shelfpilot.json").write_text(json.dumps(data) + "\n")
