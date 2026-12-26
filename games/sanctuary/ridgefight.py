from ridgeledge import setup
from ridgepresscheck import (
    Path,
    ThreadPoolExecutor,
    defend,
    encode,
    finish,
    json,
    keyboard,
    land,
    rows,
    run,
)


def fight(s):
    z, k = setup(s)
    w = finish(
        defend(land(z, k, (392, 4)), k, (2, 44, 25, "l")), (".", 1, 21, 5)
    ) + keyboard(encode("l19 .5 uf500"))
    a = [r for r in rows(run(w, seed=s)) if r[0] > len(w) // 2 - 500]
    return [s, a[0][:19], min(a, key=lambda r: r[15])[:19], a[-1][:19]]


if __name__ == "__main__":
    seeds = [
        r[0]
        for r in json.loads(Path("ridgepresscheck.json").read_text())
        if len(r) == 6 and r[5][3]
    ]
    with ThreadPoolExecutor(4) as pool:
        data = list(pool.map(fight, seeds))
    print([(s, r[7], r[11:13], b[15], c[7], c[16]) for s, r, b, c in data])
    Path("ridgefight.json").write_text(json.dumps(data) + "\n")
