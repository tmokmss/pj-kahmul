from walkcapsule import (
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


def align(q):
    turn, start, length, i = q
    z = jump((turn, start, length, 0)) + finish[1610 : 2 * i] + finish[2 * i - 2 :]
    assert keyboard(z) == z
    return z


def test(q):
    z = align(q)
    r = next(rows(run(z[:3086], False)))
    if r[13] != 41 or r[1] != 80 or r[7] != 50:
        return
    e = next(rows(run(z, False)))
    return [-e[1], e[2], q, r[:15], e[:15]]


if __name__ == "__main__":
    jobs = [
        (*q, i)
        for q, i in product([(769, 774, 4), (770, 773, 5)], range(805, 1365))
        if finish[2 * i - 2 : 2 * i] != finish[2 * i : 2 * i + 2]
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), sum(x[0] == -91 for x in out), out[:1])
    Path("walkalign.json").write_text(json.dumps(out) + "\n")
