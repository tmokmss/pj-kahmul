import os

from landmesa import (
    Path,
    ThreadPoolExecutor,
    attack,
    json,
    keyboard,
    product,
    rows,
    run,
)


def gain(q):
    a, i, j = q
    v = bytearray(attack(a))
    v[2 * i + 1] |= 1
    v[2 * j + 1] |= 2
    for t in range(i + 1, j + 1):
        v[2 * t] &= 127
        v[2 * t + 1] &= 127
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = gain(q)
    r = next(rows(run(v[: 2 * 11127], False)))
    if r[11:13] != [10, 3] or r[14] < 27:
        return
    s = next(rows(run(v[: 2 * 11190], False)))
    e = next(rows(run(v, False)))[:17] if "322,672,200,968,2" in s[-1] else None
    return [
        q,
        r[:15],
        next((x for x in s[-1].split(" |") if x.startswith("322,672,200,")), None),
        e,
    ]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = [t[1] for t in json.loads(Path("landmesa.json").read_text())]
    jobs = list(product(cases, range(9350, 9356), range(9356, 9366)))
    with ThreadPoolExecutor(5) as pool:
        out = list(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(bool(t[3]) for t in out), out[:1])
    Path("landgain.json").write_text(json.dumps(out) + "\n")
