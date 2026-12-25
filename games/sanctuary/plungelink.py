from capsplunge import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    plunge,
    product,
    rows,
    run,
)
from select_run import compact

current = encode(Path("firstfinish.txt").read_text())
options = json.loads(Path("capsplunge-search.json").read_text())


def link(c):
    k, offset, shot = c
    t, m, _ = options[k]
    v = plunge(m)[: 2 * (t + offset)] + current[2 * 814 :]
    if not shot:
        v[2 * (t + offset)] &= 127
        v[2 * (t + offset) + 1] &= 127
    assert keyboard(v) == v
    return v


def test(c):
    b = link(c)
    p = next(rows(run(b[: 2 * 1300], False)))
    if p[4] < 1000 * 512:
        return
    r = next(rows(run(b, False)))
    return [-r[1], r[2], c, p[:15], r[:15]]


if __name__ == "__main__":
    jobs = [
        (k, i, s)
        for k, (t, m, p) in enumerate(options)
        for i, s in product(range(-5, 2), range(2))
        if t + i < 814
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("plungelink-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91:
        Path("plungelink.txt").write_text(compact(link(out[0][2])))
