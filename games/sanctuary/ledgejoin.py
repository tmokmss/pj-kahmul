import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from ledgeaim import aim, rows, run, v
from select_run import compact


def join(c):
    t, k = c
    return aim(k)[: 2 * t] + v[2 * 3476 :] + bytes(100)


def test(c):
    b = join(c)
    p = next(rows(run(b, False)))
    return -p[1], p[2], p[3], p[0], c


if __name__ == "__main__":
    seen = {}
    for _, p, k in json.loads(Path(".local/ledgeaim").read_text()):
        if abs(p[3] - 962008) < 4000 and p[5] == -831 and p[7] == 40:
            seen.setdefault((p[0], p[3]), [p[0], k])
    cases = list(seen.values())
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, cases))
    print(len(cases), Counter(r[0] for r in out), out[:3])
    Path(".local/ledgejoin").write_text(json.dumps(out))
    if out and out[0][0] == -91:
        b = join(out[0][-1])
        end = next(r[0] for r in rows(run(b)) if r[1] == 91)
        Path("ledgejoin.txt").write_text(compact(b[: 2 * end]))
