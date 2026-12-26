import re

from adaptive import cross, live, unpack
from ledgefast import fast
from ledgepass import best, compact, encode
from ledgestone import Path, ThreadPoolExecutor, json, keyboard, rows, run


def crossing(seed, near, v, ref, buttons):
    entry = next(p[0] for p in ref if p[1] == 81)
    exit_frame = next(p[0] for p in ref if p[1] == 82)
    start = None

    def choose(p, actions):
        nonlocal start
        if p[1] != 81:
            return
        i = p[0]
        danger = (
            near > 0
            and p[9] < 20
            and any(
                -8 < int(x) - p[3] / 512 < near and 0 < p[4] / 512 - int(y) < 96
                for x, y in re.findall(r"\|279,(-?\d+),(-?\d+),\d+,100", p[-1])
            )
        )
        if (
            start is None
            and p[21] == 292
            and p[-1].startswith("Ended")
            and (
                danger
                or i >= exit_frame
                or p[7] < 30
                or max(abs(p[j] - ref[i][j]) for j in [3, 4]) > 6144
            )
        ):
            start = i
        if start is None and i < exit_frame:
            return buttons[i]
        return unpack(keyboard(encode(cross(p, actions))))[0]

    keys, r = live(compact(v[: 2 * entry]), choose, 6000, seed)
    w = encode(keys)
    assert keyboard(w) == w
    assert next(rows(run(w, False, seed=seed)))[:15] == r[:15]
    if seed == 12345 and near == 0:
        assert start is None and w == v[: 2 * exit_frame]
    return start, w, r


def trial(seed, near, paths):
    result = []
    for v, ref, buttons in paths:
        start, w, r = crossing(seed, near, v, ref, buttons)
        end = None
        if r[1] == 82:
            exit_frame = next(p[0] for p in ref if p[1] == 82)
            end = next(rows(run(w + v[2 * exit_frame :], False, seed=seed)))[:17]
        result.append([start, r[:15], end])
    return [seed, result]


def compare(pool, paths, seeds, near):
    out = list(pool.map(lambda seed: trial(seed, near, paths), seeds))
    ok = [r[0][1] for _, r in out if r[0][1][1] == 82]
    score = [-len(ok), -sum(p[7] for p in ok), sum(p[2] for p in ok), near]
    print(score, flush=True)
    return [score, out]


if __name__ == "__main__":
    paths = [(v, list(rows(run(v))), unpack(v)) for v in (best, fast)]
    control = trial(12345, 0, paths)
    print(control, flush=True)
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(lambda seed: trial(seed, 0, paths), range(380001, 380065)))
    print([sum(r[i][1][1] == 82 for s, r in out) for i in (0, 1)])
    Path("ledgeadapt.json").write_text(json.dumps([control, *out]) + "\n")

    with ThreadPoolExecutor(4) as pool:
        train = [
            compare(pool, paths[1:], range(381001, 381033), d) for d in (0, 32, 64, 112)
        ]
        test = [
            compare(pool, paths[1:], range(382001, 382065), d)
            for d in (0, min(train[1:])[0][3])
        ]
    Path("ledgedanger.json").write_text(
        json.dumps({"train": train, "test": test}) + "\n"
    )
