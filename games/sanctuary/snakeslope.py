from mesacheck import (
    Path,
    ThreadPoolExecutor,
    best,
    encode,
    json,
    keyboard,
    os,
    product,
    rows,
    run,
)


def fire(c):
    stop, launch, length, start = c
    b = bytearray(best[: 2 * 7437])
    for t in range(7437, 7496):
        j = (
            t == stop
            or launch <= t < launch + length
            or launch + length + 1 <= t < launch + length + 6
        )
        b += encode("d" + "j" * j + "s" * (t >= start and (t - start) % 2 == 0))
    return keyboard(b)


def test(c):
    b = fire(c)
    a = next(rows(run(b, False)))
    if "322,1584,200,968,2" not in a[-1]:
        return
    v = list(rows(run(b).split("@ 7450 ", 1)[1]))
    first = next(r for r in v if "322,1584,200,968,2" in r[-1])
    return [first[2], c, a[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(
        product(range(7445, 7453), range(7469, 7476), [5, 7, 9, 11], range(7450, 7454))
    )
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:3])
    Path("snakeslope-search.json").write_text(json.dumps(out) + "\n")
