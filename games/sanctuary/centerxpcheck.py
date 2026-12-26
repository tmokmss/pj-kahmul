from collections import Counter

from centerxp import (
    Path,
    ThreadPoolExecutor,
    change,
    hold,
    json,
    keyboard,
    product,
    rows,
    run,
)
from run import encode

winner = encode(Path("centerxp.txt").read_text())


def timing(c):
    start, end, offset = c
    b = change((7480 + start, 7497 + end, 0))
    b[2 * 7485 + 1] = b[2 * 7486 + 1] = 0
    b[2 * (7485 + offset) + 1] = 1
    b[2 * (7486 + offset) + 1] = 2
    return b


def early(c):
    j, n, h = c
    b = hold((775, 783 + j, 5 + n, 800, 5 + h))
    return b[:2800] + winner[2800:]


def test(job):
    f, c = job
    b = f(c)
    assert keyboard(b) == b
    return [f.__name__, c, next(rows(run(b, False)))[:15]]


if __name__ == "__main__":
    assert winner == timing((0, 0, 0)) == early((0, 0, 0))
    assert all(x & 3 != 3 and x & 12 != 12 for x in winner[::2])
    jobs = product((early, timing), product(range(-2, 3), repeat=3))
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(test, jobs))
    print(Counter((n, p[1], p[2] if p[1] == 91 else None) for n, c, p in out))
    Path("centerxpcheck.json").write_text(json.dumps(out) + "\n")
