import json

from maxlevel import Path, ThreadPoolExecutor, join, rows, run

b = join()


def trial(seed):
    first = next(rows(run(b[:2258], False, seed=seed)))
    last = next(rows(run(b[:10056], False, seed=seed)))
    return {"seed": seed, "shaft": first[:15], "after": last[:15]}


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = list(pool.map(trial, [12345, *range(138001, 138129)]))
    print(
        out[0],
        sum(z["shaft"][11:14] == [10, 2, 42] for z in out[1:]),
        sum(z["after"][7] > 0 for z in out[1:]),
    )
    Path("maxcheck.json").write_text(json.dumps(out, indent=2) + "\n")
