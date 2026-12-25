from plungelink import compact, keyboard
from presscurly import (
    Path,
    ThreadPoolExecutor,
    current,
    json,
    redirect,
    rows,
    run,
)


def link(c):
    t, bits = c
    v = redirect(bits)[: 2 * t] + current[2 * 9982 :] + bytes(120)
    assert keyboard(v) == v
    return v


def test(c):
    p = next(rows(run(link(c), False)))
    return [-p[1], p[2], c, p[:15]]


if __name__ == "__main__":
    jobs = [
        (t, bits)
        for t, bits, p in json.loads(Path("presscurly-search.json").read_text())
        if t < 9982
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("presscurlylink-search.json").write_text(json.dumps(out) + "\n")
    if out and out[0][0] == -91 and out[0][1] < 6051:
        b = link(out[0][2])
        t = next(p[0] for p in rows(run(b)) if p[1] == 91)
        Path("presscurlylink.txt").write_text(compact(b[: 2 * t]))
