from itertools import combinations

from pressreversecheck import (
    Path,
    ThreadPoolExecutor,
    json,
    keyboard,
    rows,
    run,
    selected,
)


def aim(times):
    b = bytearray(selected[: 2 * 12922])
    for t in times:
        b[2 * t] = b[2 * t] & 251 | 8
    assert keyboard(b) == b
    return b


def test(times):
    b = aim(times)
    p = next(rows(run(b, False)))
    if not p[-1].startswith("WaitTicks(900,"):
        return
    return [int(p[-1].split(",")[2].split(")")[0]), times, p[:15]]


if __name__ == "__main__":
    shots = [
        t
        for t in range(12821, 12859)
        if selected[2 * t] & 128 and not selected[2 * t - 2] & 128
    ]
    jobs = [c for i in range(1, 4) for c in combinations(shots, i)]
    with ThreadPoolExecutor(4) as pool:
        out = sorted(filter(None, pool.map(test, jobs)))
    print(len(jobs), len(out), out[:2])
    Path("ballosreverse-search.json").write_text(json.dumps(out) + "\n")
