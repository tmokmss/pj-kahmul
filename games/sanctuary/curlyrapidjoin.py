import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from curlyrapid import keyboard, new, rapid, rows, run


def join(q):
    v = rapid(q)
    a = list(rows(run(v[:33500])))
    p = next(r for r in a[16583:] if r[-1].startswith("Running(1000,"))
    w = v[: 2 * p[0]] + new[33248:]
    assert keyboard(w) == w
    return w


def test(q):
    w = join(q)
    a = list(rows(run(w)))
    r = next(r for r in a if r[1] == 87 and r[16] == 222)
    p = next((r[:19] for r in a if r[1] == 87 and r[16] == 400), None)
    return [q, r[:19], a[r[0] + 2][11:15], p, a[-1][:17]]


if __name__ == "__main__":
    jobs = [r[1] for r in json.loads(Path("curlyrapid.json").read_text())]
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, jobs))
    for q, r, b, p, e in out:
        print(q, r[2], b, p and p[2], e[:3])
    Path("curlyrapidjoin.json").write_text(json.dumps(out) + "\n")
