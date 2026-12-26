from ledgeadapt import Path, ThreadPoolExecutor, fast, json, rows, run, trial, unpack


def compare(seed):
    a = list(rows(run(fast, seed=seed)))
    fixed = [next((p[:15] for p in a if p[1] == 82), None), a[-1][:17]]
    return [seed, fixed, trial(seed, 112, paths)[1][0]]


if __name__ == "__main__":
    paths = [(fast, list(rows(run(fast))), unpack(fast))]
    verify = json.loads(Path("ledgeverify.json").read_text())
    result = []
    with ThreadPoolExecutor(4) as pool:
        for first in (379001, 383001):
            out = list(pool.map(compare, range(first, first + 64)))
            if first == 379001:
                assert all(
                    [seed, control] == [s, p[1][:2]]
                    for (seed, control, _), (s, p) in zip(
                        out, verify["seeds"], strict=True
                    )
                )
            print(
                first,
                sum(bool(r[0]) for s, r, t in out),
                sum(t[1][1] == 82 for s, r, t in out),
                sum(bool(t[2] and t[2][1] == 91) for s, r, t in out),
                flush=True,
            )
            result.extend(out)
    Path("ledgecompare.json").write_text(json.dumps(result) + "\n")
