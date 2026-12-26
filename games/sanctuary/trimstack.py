from itertools import product

from keymap import keyboard
from trimroute import Path, ThreadPoolExecutor, compact, json, rows, run, selected, trim


def stack(c):
    v = selected
    for i in reversed(c):
        if i:
            v = trim(v, i, {9894: 4, 9896: 5, 10996: 2}.get(i, 1))
    return v


def test(c):
    b = stack(c)
    p = next(rows(run(b, False)))
    return [-p[1], p[2], c, p[:10]]


if __name__ == "__main__":
    jobs = list(
        product(
            [0, 811],
            [0, *range(1997, 2003)],
            [0, 9894, 9896],
            [0, *range(10145, 10166, 4)],
            [0, 10996],
            [0, 14785],
        )
    )
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(jobs), sum(r[0] == -91 for r in out), out[:2])
    Path("trimstack-search.json").write_text(json.dumps(out) + "\n")
    Path("trimjoin.txt").write_text(compact(stack((9894, 10996))))
    b = stack(out[0][2])
    assert keyboard(b) == b
    end = next(r[0] for r in rows(run(b)) if r[1] == 91)
    Path("trimsix.txt").write_text(compact(b[: 2 * end]))
