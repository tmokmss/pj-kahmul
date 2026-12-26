import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from archwindow import new
from run import rows, run


def masks():
    air = {}
    for bits in range(512):
        distance = sum(32 * (j + 1) for j in range(9) if bits >> j & 1)
        air.setdefault(distance, []).append(bits)
    targets = {x: [] for x in range(403944, 403969)}
    for ground in range(65536):
        x, v = 475903, 0
        for i in reversed(range(16)):
            v = v + 34 if ground >> i & 1 else max(0, v - 51)
            if v > 51:
                x -= v
        x -= 44 * 1535 + 9 * v
        for target, group in targets.items():
            for bits in air.get(x - target, []):
                group.append((ground << 9) | bits)
    for x, group in targets.items():
        for mask in group[:: max(1, len(group) // 24)][:24]:
            yield x, mask


def test(pair):
    x, mask = pair
    z = bytearray(new)
    for i in range(9390, 9415):
        z[2 * i] = (z[2 * i] & 254) | ((mask >> (9414 - i)) & 1)
    a = list(rows(run(z[:19560]).split("@ 9458 ", 1)[1]))
    assert a[0][3] == x
    r = next(rows(run(z, False)))
    return [x, mask, a[0][3:25], a[-1][13], r[:15]]


if __name__ == "__main__":
    with ThreadPoolExecutor(3) as pool:
        out = list(pool.map(test, masks()))
    Path("archhistory.json").write_text(json.dumps(out) + "\n")
    print(len(out), sum(e[1] == 91 for x, m, s, w, e in out))
    for x in sorted({r[0] for r in out}):
        group = [r for r in out if r[0] == x]
        print(
            x,
            len(group),
            sum(r[-1][1] == 91 for r in group),
            len({tuple(r[2]) for r in group}),
        )
