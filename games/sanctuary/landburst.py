from landgain import (
    Path,
    ThreadPoolExecutor,
    gain,
    json,
    keyboard,
    os,
    product,
    rows,
    run,
)

source = gain(((1, 9185, 21, 2), 9350, 9361))


def burst(q):
    first, n, g, d = q
    v = bytearray(source)
    for i in range(11153, 11190):
        y = d if first <= i < first + n * g and (i - first) % g == 0 else 0
        v[2 * i] = v[2 * i] & 67 | y
        v[2 * i + 1] = v[2 * i + 1] & 127 | y & 128
    assert keyboard(v) == v
    return bytes(v)


def test(q):
    v = burst(q)
    r = next(rows(run(v[: 2 * 12058], False)))
    if not any(
        x.startswith("322,336,184,") and x.endswith(",2") for x in r[-1].split(" |")
    ):
        return
    e = next(rows(run(v, False)))
    return [-e[1], e[2], q, r[:15], e[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(product(range(11153, 11165), range(1, 14), [2, 3, 4], [128, 132, 136]))
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(t[0] == -91 for t in out), out[:1])
    Path("landburst.json").write_text(json.dumps(out) + "\n")
