from coverexit import (
    Path,
    ThreadPoolExecutor,
    json,
    os,
    rows,
    run,
)
from exitshot import shoot

shots = [q for hp, q, r in json.loads(Path("exitshot.json").read_text()) if hp <= 968]


def test(q):
    v = shoot(q)
    off = len(v) // 2 - 18028
    p = next(rows(run(v[: 2 * (11649 + off)], False)))
    if p[3] > 680 * 512 or p[7] < 25:
        return
    r = next(rows(run(v, False)))
    return [r[1] != 91, r[2], q, p[:15], r[:17]]


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, shots)))
    print(len(shots), len(out), sum(not r[0] for r in out), out[:1])
    Path("exitjoin.json").write_text(json.dumps(out) + "\n")
