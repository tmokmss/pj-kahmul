from lidbat import Path, ThreadPoolExecutor, json, rows, run, wait
from select_run import compact


def test(c):
    b = wait(c) + bytes(200)
    p = next(rows(run(b, False)))
    return -p[1], p[2], p[15], p[7], c


if __name__ == "__main__":
    cases = [
        x[-1] for x in json.loads(Path(".local/lidbat").read_text()) if x[1] == 401
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(pool.map(test, cases))
    print(len(out), sum(x[0] == -91 for x in out), out[:3])
    Path("lidfinish-cases.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        b = wait(out[0][-1]) + bytes(200)
        t = next(p[0] for p in rows(run(b)) if p[1] == 91)
        Path("lidfinish.txt").write_text(compact(b[: 2 * t]))
