from gateclock import Path, encode, json, os, rows, run, solve

if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    results = {}
    for name in ("risefree", "shaftpress", "fusejoin"):
        a = list(rows(run(encode(Path(name + ".txt").read_text()))))
        start = next(r[0] - 1 for r in a if r[1] == 82 and r[2] > a[r[0] - 1][2])
        end = next(r[0] for r in a if r[1] == 82 and r[16] == 101)
        results[name] = {}
        for limit, muzzle in [
            (None, 24),
            (180, 30),
            (100, 30),
            (180, 14),
            (100, 14),
            (180, 8),
            (100, 8),
        ]:
            s = solve(a[start : end + 1], True, limit, muzzle)
            if name == "risefree" and limit is None:
                assert (
                    json.loads(json.dumps(s))
                    == json.loads(Path("gateclock.json").read_text())["directional"]
                )
            results[name][f"{limit}-{muzzle}"] = s
            print(
                name,
                limit,
                muzzle,
                s["history"],
                s["actual"],
                len(s["violations"]),
                [z for z in s["gates"] if z[2] is not None and z[1] > z[2]],
                flush=True,
            )
    Path("gateline.json").write_text(json.dumps(results) + "\n")
