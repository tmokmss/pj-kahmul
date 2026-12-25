from detach import encode, keyboard, off, on, rows, run
from detachpit import Path, ThreadPoolExecutor, json, product, w
from select_run import compact

best = encode(Path("detachdiagonal.txt").read_text())


def shaft(c):
    n, j, h = c
    return (
        best[: 2 * (742 + 169)]
        + keyboard(encode("lj")) * (n - 1)
        + keyboard(encode("lji"))
        + off
        + encode("l")
        + keyboard(encode("li"))
        + on
        + encode("l") * (j - n - 2)
        + keyboard(encode("dj"))
        + encode("d") * h
    )


def test(c):
    b = shaft(c)
    r = next(rows(run(b + w[1706:2028], False)))
    if r[7] == 50 and r[13] == 41:
        p = next(rows(run(b + w[1706:], False)))
        return [p[1], p[2], r[3], r[4], c]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            filter(
                None,
                pool.map(test, product(range(28, 40), range(52, 62), range(20, 51))),
            )
        )
    wins = sorted(x for x in out if x[0] == 91)
    print(len(out), len(wins), wins[:4], out[:2])
    Path("detachshaft-search.json").write_text(json.dumps(out) + "\n")
    if wins and wins[0][1] < 6189:
        Path("detachshaft.txt").write_text(compact(shaft(wins[0][-1]) + w[1706:]))
