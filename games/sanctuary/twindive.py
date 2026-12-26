from itertools import product

from keymap import keyboard
from run import encode
from trimlimit import Path, ThreadPoolExecutor, json, rows, run, v


def dive(c):
    t, n, k = c
    return v[: 2 * t] + keyboard(
        encode("l dj " + "l " * n + "lj " + "lj " * k + "l lj48")
    )


def test(c):
    b = dive(c)
    r = next(rows(run(b[: 2 * 9200], False)))
    if r[7] < 34 or r[4] > 183 * 512:
        return
    a = rows(run(b).split("@ 9148 ", 1)[1])
    p = next((x for x in a if x[4] < 183 * 512 and x[3] < 642 * 512), None)
    if p:
        return [p[2], c, p[:15]]


if __name__ == "__main__":
    jobs = list(product(range(9149, 9172), range(2, 12), range(11, 23)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("twindive-search.json").write_text(json.dumps(out) + "\n")
