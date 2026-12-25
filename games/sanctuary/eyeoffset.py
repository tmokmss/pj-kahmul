from pressfinecheck import Path, ThreadPoolExecutor, json, product, rows, run, selected
from select_run import compact


def shift(c):
    left, drop, delay = c
    b = bytearray(selected)
    for t in range(1474, 1474 + left):
        b[2 * (11604 + t)] |= 1
    i = 11604 + 2077 + delay
    del b[2 * (i - drop) : 2 * i]
    return b


def test(c):
    b = shift(c)
    a = list(rows(run(b[: 2 * (11604 + 2280)])))
    if len(a) < 11604 + 2250 or a[11604 + 1800][16] != 222:
        return
    p = a[-1]
    eyes = [int(x.split(",")[3]) for x in p[-1].split("|") if x.startswith("342,")]
    x = a[11604 + 1800][17]
    q = next(rows(run(b, False)))[:3] if p[16] >= 400 else None
    return [sum(max(0, h - 899) for h in eyes), x, c, p[2:10], p[16], q]


if __name__ == "__main__":
    cases = [
        (l, d, k)
        for l, d, k in product(range(1, 41), range(17), [0, 3, 7, 11])
        if d <= l + 2 and (d or not k)
    ]
    with ThreadPoolExecutor(5) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:3], flush=True)
    Path("eyeoffset-search.json").write_text(json.dumps(out) + "\n")
    wins = sorted((q[2], c) for _, x, c, _, _, q in out if q and q[1] == 91)
    print(wins[:3])
    if wins:
        Path("eyeoffset.txt").write_text(compact(shift(wins[0][1])))
