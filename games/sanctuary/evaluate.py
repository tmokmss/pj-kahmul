import json

from select_run import compact
from tracking import Path, attempt, keys, reference, rows, run


def outcome(r):
    return [r[0], r[1], r[2], r[7]]


def compare(seed, delay):
    test = keys
    if delay:
        i, n = delay
        test = keys[: 2 * i] + bytes(2 * n) + keys[2 * (i + n) :]
    fixed = list(rows(run(test + bytes(2 * (18000 - len(test) // 2)), seed=seed)))
    baseline = next((z for z in fixed if z[1] == 91 or z[7] == 0), fixed[-1])
    k, r = attempt(seed, delay)
    if r[1] == 91:
        out = run(k, seed=seed)
        assert "SAVE " + str(r[2]) + "\n" in out
        if r[2] < reference[-1][2]:
            Path(".local/recovered" + str(r[2])).write_text(compact(k))
    return {
        "seed": seed,
        "delay": delay,
        "fixed": outcome(baseline),
        "adaptive": outcome(r),
    }


if __name__ == "__main__":
    result = []
    for seed, delay in [
        (12345, (i, 3))
        for i in (
            0,
            217,
            1697,
            3355,
            7193,
            8327,
            8457,
            9117,
            10301,
            11230,
            11847,
            13117,
        )
    ] + [(i, None) for i in range(53200, 53212)]:
        result.append(compare(seed, delay))
        Path("response.json").write_text(json.dumps(result, indent=2) + "\n")
