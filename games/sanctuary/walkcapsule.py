from walkjump import (
    Path,
    ThreadPoolExecutor,
    finish,
    json,
    jump,
    keyboard,
    product,
    rows,
    run,
)


def capsule(q):
    shot, delta, hold = q
    v = bytearray(jump((769, 774, 4, shot)) + finish[1610:])
    i = 1432
    v[2 * (i - 2) : 2 * (i + 1)] = bytes.fromhex("0800") * 3
    v[2 * (i + delta - hold) : 2 * (i + delta + 1)] = (
        bytes.fromhex("0802")
        + bytes.fromhex("0800") * (hold - 1)
        + bytes.fromhex("8881")
    )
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
    jobs = list(product([-1, 0, 2, 3], range(-20, 18), [1, 2, 3]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:1])
    Path("walkcapsule.json").write_text(json.dumps(out) + "\n")
