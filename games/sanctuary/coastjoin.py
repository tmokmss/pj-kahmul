from firstcoast import (
    Path,
    ThreadPoolExecutor,
    base,
    encode,
    flight,
    json,
    keyboard,
    rows,
    run,
)
from select_run import compact

other = encode(Path("centerhold.txt").read_text())


def join(opt, brake, extra, old):
    hit, land, c, r = opt
    b = flight(c)
    b += encode("l") * (r[0] - len(b) // 2)
    n = 1865 - (1832 - hit) - land + extra
    b += encode(f"ljo l ljo{n - 2 - brake} r{brake}")
    if old:
        return (
            other[:14418] + b[14416:] + other[14702:15022] + other[15022 + 2 * extra :]
        )
    return b + base[14700:15020] + base[15020 + 2 * extra :]


def trial(q):
    b = join(*q)
    r = next(rows(run(b, False)))
    return [-r[1], r[2], q, r[:15]]


if __name__ == "__main__":
    opts = {}
    for o in json.loads(Path("firstcoast-search.json").read_text()):
        h, t, c, r = o
        if t < 9999 and c[-1]:
            opts.setdefault((h, t, r[3], r[5], r[8]), o)
    jobs = [
        (o, b, e, k)
        for o in list(opts.values())[:40]
        for b in range(13, 20)
        for e in [0, 2]
        for k in [1, 0]
    ]
    print(len(opts), len(jobs), flush=True)
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(trial, jobs))
    print(out[:1])
    stage, tick, params, last = out[0]
    assert stage == -91
    v = bytes(join(*params))
    assert len(v) == 2 * last[0] and keyboard(v) == v
    assert all(x & 3 != 3 and x & 12 != 12 for x in v[::2])
    Path("firstcoast.txt").write_text(compact(v))
    Path("coastjoin-search.json").write_text(json.dumps(out) + "\n")
