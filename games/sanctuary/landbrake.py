from itertools import combinations

from landburst import (
    Path,
    ThreadPoolExecutor,
    burst,
    json,
    keyboard,
    product,
    rows,
    run,
)


def brake(q, window):
    src, ts = q
    v = bytearray(burst(src))
    for i in window:
        v[2 * i] = v[2 * i] & 252 | 2 * (i in ts)
    assert keyboard(v) == v
    return bytes(v)


def test(q, window):
    v = brake(q, window)
    r = next(rows(run(v[: 2 * 13066], False)))
    if r[7] < 22:
        return
    e = next(rows(run(v, False))) if r[15] <= 20 else None
    return [r[15], q, r[:17], e[:17] if e else None]


def search(window, presses, output):
    d = json.loads(Path("landburst.json").read_text())
    sources = [next(t[2] for t in d if t[-1][7] == hp) for hp in (1, 17)]
    jobs = list(product(sources, combinations(window, presses)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(lambda q: test(q, window), jobs)))
    print(
        len(jobs), len(out), sum(bool(t[-1]) and t[-1][1] == 91 for t in out), out[:1]
    )
    Path(output).write_text(json.dumps(out) + "\n")


if __name__ == "__main__":
    search(range(12688, 12704), 3, "landbrake.json")
