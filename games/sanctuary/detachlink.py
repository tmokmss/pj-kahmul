from detachledge import Path, ThreadPoolExecutor, encode, json, rows, run, runup, v
from select_run import compact

start = encode(Path("detachshaft.txt").read_text())
assert start[12878:] == v[6758:-100]


def joined(a):
    return start[:12878] + runup(a[-1])[6758 : 2 * a[4]] + v[7136:-100]


def test(a):
    p = next(rows(run(joined(a), False)))
    return [-p[1], p[2], a]


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(test, json.loads(Path("detachledge.json").read_text())))
    print(sum(x[0] == -91 for x in out), out[:2])
    Path("detachlink-search.json").write_text(json.dumps(out) + "\n")
    if out[0][0] == -91:
        Path("detachlink.txt").write_text(compact(joined(out[0][-1])))
