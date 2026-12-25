from spikeaim import (
    Path,
    ThreadPoolExecutor,
    encode,
    json,
    keyboard,
    product,
    route,
    rows,
    run,
)


def lift(c):
    hold, release, h = c
    return route[: 2 * 8976] + keyboard(
        encode(f"lj{hold} l lj{release - 8977 - hold} l uj{h} l lj60")
    )


def test(c):
    b = lift(c)
    p = next(rows(run(b[: 2 * 9027], False)))
    if not (p[3] < 651 * 512 and 168 * 512 < p[4] < 190 * 512):
        return
    a = rows(run(b[: 2 * 9027]).split("@ 8990 ", 1)[1])
    r = next((v for v in a if v[3] < 651 * 512 and v[4] < 188 * 512), None)
    if r:
        return [r[0], c, r[:15], p[:15]]


if __name__ == "__main__":
    jobs = list(product([4, 6, 9, 12, 15], range(8998, 9020), range(1, 12)))
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:1])
    Path("twinrise-search.json").write_text(json.dumps(out) + "\n")
