from keymap import keyboard
from mesaline import Path, ThreadPoolExecutor, json, rows, run, shoot
from select_run import compact


def shorten(q):
    c, g = q
    v = shoot(c)
    assert all(x in (0, 128) for x in v[2 * 9380 : 2 * (9380 + g)])
    return v[: 2 * 9380] + v[2 * (9380 + g) :]


def test(q):
    r = next(rows(run(shorten(q), False)))
    return [-r[1], r[2], q, r[:15]]


if __name__ == "__main__":
    jobs = [
        (c, g)
        for h, j, c, r in json.loads(Path("mesaline-search.json").read_text())
        if j <= 2704
        for g in range(1, 17)
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] == -91 for r in out), out[:1])
    Path("pairedcoast-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        b = shorten(out[0][2])
        assert keyboard(b) == b
        Path("pairedcoast.txt").write_text(compact(b))
