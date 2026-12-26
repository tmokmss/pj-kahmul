import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from presscycle import change, compact, rows, run, src


def test(q):
    z = change(q)
    stop = 10984
    r = next(rows(run(z[: stop * 2], False)))
    if r[16] != 501:
        return [0, r[15], q, r[:17]]
    t = next(r[0] for r in rows(run(z[: stop * 2])) if r[1] == 82 and r[16] == 501)
    e = next(rows(run(z[: 2 * t] + z[21970:], False)))
    return [-e[1], e[2], q, r[:17], t, e[:15]]


if __name__ == "__main__":
    pairs = [
        r[2]
        for r in json.loads(Path("presscouple-search.json").read_text())
        if r[0] == -91
    ]
    jobs = [
        p + [[i, d]]
        for p in pairs
        for i in range(10570, 10982)
        if src[2 * i] & 140 == 132 and [i, 136] not in p
        for d in (0, 136)
    ]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] < 0 for r in out), sum(r[0] == -91 for r in out), out[:1])
    Path("presstriple-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        z = change(out[0][2])
        Path("presstriple.txt").write_text(compact(z[: 2 * out[0][4]] + z[21970:]))
