import os

from elbowshelfcheck import (
    Path,
    ThreadPoolExecutor,
    chosen,
    encode,
    json,
    keyboard,
    product,
    rows,
    run,
)


def launch(c):
    cut, j, h, u, g = c
    return chosen[: 2 * cut] + keyboard(
        encode(f"l{j - cut} lj{h} l uj{u - 1} ls uj{g - 1} ls ljq lj50")
    )


def test(c):
    b = launch(c)
    p = next(rows(run(b[: 2 * 9056], False)))
    hp = [
        int(v.split(",")[3])
        for v in p[-1].split("|")
        if v.startswith(("322,368,", "322,336,"))
    ]
    return [max(hp), sum(hp), c, hp, p[:15]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = list(
        product(
            range(8971, 8979), range(8988, 8996), range(2, 23, 2), range(2, 15), [4]
        )
    )
    jobs = [
        c for c in jobs if 8999 <= sum(c[1:4]) <= 9017 and abs(c[1] - c[0] - 16) < 3
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, jobs))
    print(len(out), sum(r[0] <= 968 for r in out), out[:2])
    Path("twinleap-search.json").write_text(json.dumps(out) + "\n")
