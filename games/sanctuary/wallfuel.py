import os

from wallcheck import (
    Path,
    ThreadPoolExecutor,
    approach,
    carry,
    json,
    keyboard,
    rows,
    run,
    wall,
)


def compare(s):
    r = carry(s)
    result = [s, r[4][0]]
    reached = approach(r)
    if not reached:
        return result
    v, _, hit, fall, start = reached
    k = hit[0]
    fuel = fall[8]
    result.extend([hit[:12], fall[:12]])
    for w in [
        v,
        start + bytes([65, 64]) * 145,
        start
        + bytes([65, 64]) * (fuel - 1)
        + bytes.fromhex("615000000008")
        + bytes([1, 0]) * 120,
        start
        + bytes([65, 64]) * (fuel - 2)
        + wall[2 * 12438 : 2 * 12657]
        + bytes([1, 0]) * 120,
    ]:
        assert keyboard(w) == w
        c = list(rows(run(w, seed=s)))
        result.append(next((p[:17] for p in c[k:] if p[16] == 101 and p[7] > 0), None))
    return result


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(4) as pool:
        for first, name in [(366001, "wallfuel"), (367001, "wallrelease")]:
            seeds = list(pool.map(compare, range(first, first + 64)))
            print(
                first,
                sum(len(t) == 8 for t in seeds),
                sum(len(t) == 8 and all(t[4:]) for t in seeds),
                flush=True,
            )
            Path(name + ".json").write_text(json.dumps(seeds) + "\n")
