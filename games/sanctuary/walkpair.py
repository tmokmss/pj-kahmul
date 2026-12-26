from walkcapsule import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    product,
    rows,
    run,
)
from walkcapsule import capsule as second


def capsule(q):
    first, delta = q
    v = bytearray(second((0, delta, 2)))
    v[2764:2770] = bytes.fromhex("0800") * 3
    v[2764 + 2 * first : 2770 + 2 * first] = bytes.fromhex("080208008881")
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = capsule(q)
    r = next(rows(run(v[:3084], False)))
    if r[13] != 41:
        return
    e = next(rows(run(v, False)))
    return [-e[1], e[2], q, r[:15], e[:15]]


if __name__ == "__main__":
    jobs = list(product(range(-20, 16), range(-15, 16)))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:1])
    Path("walkpair.json").write_text(json.dumps(out) + "\n")
