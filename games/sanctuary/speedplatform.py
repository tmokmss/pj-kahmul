from concurrent.futures import ThreadPoolExecutor
from itertools import pairwise, product

from speedlimits import Path, encode, json, keyboard, rows, run, v


def flight(c):
    i, n, d = c
    return v[: 2 * i] + encode(f"jo . ujo{n} . {d}jo48")


def test(c):
    w = flight(c)
    assert keyboard(w) == w
    a = list(rows("\n".join(run(w).splitlines()[-120:])))
    return max(
        (
            (abs(q[3] - p[3]), c, p[:11], q[:11])
            for p, q in pairwise(a)
            if p[0] >= c[0] and p[1] == q[1] == 87 and q[2] == p[2] + 1
        ),
        default=(0, c),
    )


if __name__ == "__main__":
    cases = list(product(range(10200, 10551, 10), range(8, 49, 4), "lr"))
    with ThreadPoolExecutor(5) as pool:
        results = sorted(pool.map(test, cases), reverse=True)
    print(len(results), sum(r[0] > 1535 for r in results), results[:3])
    Path(".local/speedplatform").write_text(json.dumps(results))
    from collections import Counter

    targets = [results[0][1], (10440, 12, "l")]
    summary = {
        "trials": len(results),
        "over": sum(r[0] > 1535 for r in results),
        "cases": [],
    }
    for c in targets:
        best = test(c)
        prefix = flight(c)
        t = best[2][0]
        control = prefix[: 2 * t] + encode(".")
        log = list(rows(run(control)))
        assert log[t][:11] == best[2]
        assert test(c) == best
        summary["cases"].append({"best": best, "release": log[t + 1][:11]})
    summary["seed_end"] = dict(
        Counter(
            next(rows(run(flight(targets[0]), False, seed=seed)))[1]
            for seed in range(226101, 226165)
        )
    )
    Path("speedplatform.json").write_text(json.dumps(summary, indent=2) + "\n")
