import json

from ceilinglive import Counter, Path, ThreadPoolExecutor, fly, rows, run


def check(row):
    (t, j), _, _ = row
    b = fly((t, j, 30, 33, 3))
    return [t, j], next(rows(run(b, False)))[:8]


if __name__ == "__main__":
    feedback = json.loads(Path("ceilinglive.json").read_text())["feedback"]
    with ThreadPoolExecutor(5) as pool:
        out = list(pool.map(check, feedback))
    print(Counter(r[1] for _, r in out), Counter(r[2] for _, r in out if r[1] == 91))
    Path("ceilingfixed.json").write_text(json.dumps(out) + "\n")
