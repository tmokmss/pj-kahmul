import json
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from select_run import compact
from takeoff import Path, encode, end, keys, rows, run

source = (
    keys[: 2 * 10494]
    + encode(json.loads(Path("takeoff.json").read_text())["best"][0][-1])[:186]
    + end
)


def test(move):
    start, cmd = move
    a = (source[: 2 * start] + encode(cmd))[: 2 * 10708]
    z = next(rows(run(a, False)))
    if z[0] != 10708 or not z[7]:
        return
    return (0 if z[16] >= 220 else z[15], -z[7], z[16], start, cmd)


def vary(g):
    if g.randrange(2):
        i = g.randint(10620, 10633)
        return (
            i,
            f"ruf{g.randint(10635, 10644) - i} q djf{g.randint(12, 28)} rdf{g.randint(1, 16)} df100",
        )
    i = g.randint(10620, 10637)
    n = g.randint(1, 31)
    m = g.randint(1, 23)
    j = g.randint(1, 19)
    d = g.choice(["ruf", "rf", "rdf", "df", "f"])
    e = g.choice(["rf", "ruf", "df", "rdf", "f", "ldf", "djf"])
    h = g.choice(["df", "rd", "rf", "f", "rdf"])
    return i, f"{d}{n} q {e}{m} {h}{j} df100"


if __name__ == "__main__":
    count, limit, seed = map(int, sys.argv[1:])
    start = time.monotonic()
    g = random.Random(seed)
    top = []
    with ThreadPoolExecutor(6) as pool:
        for i in range(0, count, 64):
            batch = [vary(g) for _ in range(min(count - i, 64))]
            top = sorted(top + list(filter(None, pool.map(test, batch))))[:12]
            if time.monotonic() - start > limit or top[0][0] == 0:
                break
    print(i + len(batch), top[:3])
    Path("landing.json").write_text(
        json.dumps({"count": i + len(batch), "best": top}, indent=2) + "\n"
    )
    for hp, _, state, t, m in top:
        if hp:
            break
        a = (source[: 2 * t] + encode(m))[: 2 * 10708]
        tr = [r for r in rows(run(a + encode("uf"))) if r[0] >= 10659]
        assert not any(r[16] == 204 for r in tr)
        r = next(r for r in tr if r[16] in (221, 222))
        a += encode("uf")
        print(r[:19])
        Path(".local/land" + str(r[0])).write_text(compact(a[: 2 * r[0]]))
