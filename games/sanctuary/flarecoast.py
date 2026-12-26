from driftrock import z
from flareangle import (
    Path,
    ThreadPoolExecutor,
    fast,
    json,
    keyboard,
    product,
    rows,
    run,
)
from select_run import compact


def coast(q):
    start, stop, skip = q
    v = bytearray(fast[: 2 * stop])
    for k in range(start, stop):
        v[2 * k] |= 64
        v[2 * k + 1] |= 64
    w = bytearray(z[2 * 5332 : 2 * 5551])
    for j in [0, 63, 64]:
        w[2 * j] = (w[2 * j] & 252) | 1
    v += w
    for k in range(stop + 3, 10780 - skip):
        v += bytes([1, 0])
    v[-1] |= 1
    v += fast[2 * 10780 :]
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = coast(q)
    r = next(rows(run(v[: 2 * (11000 - q[2])], False)))
    return [-(r[16] == 101), abs(r[3] - 85305), q, r[:17], r[21]]


if __name__ == "__main__":
    jobs = list(product(range(10691, 10701), range(10715, 10735), [15]))
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), out[:2])
    Path("flarecoast-search.json").write_text(json.dumps(out) + "\n")
    assert Path("flarecoast.txt").read_text() == compact(coast((10691, 10730, 15)))
