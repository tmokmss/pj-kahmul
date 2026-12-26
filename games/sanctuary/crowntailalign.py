import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from crowntailsecond import change
from run import rows, run

pts = [
    t[2] for t in json.loads(Path("crowntailsecond.json").read_text()) if t[0] == 4696
]


def align(p):
    v = bytearray(change(p))
    for i, d in enumerate([2, 2, 0, 2, 2, 0, 2, 1], 14627):
        v[2 * i] = (v[2 * i] & 252) | d
    return bytes(v)


def test(p):
    v = align(p)
    a = list(rows(run(v)))
    start = a[14636]
    r = a[min(len(a) - 1, 15311)]
    hp = [
        max(0, int(s.split(",")[3]) - 899)
        for s in r[-1].split("|")
        if s.startswith("342,")
    ]
    return [-r[16], sum(hp), p, start[:19], r[:19], hp, a[-1][:17]]


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        out = sorted(pool.map(test, pts))
    print(len(out), {t[3][17] for t in out}, out[:1])
    Path("crowntailalign.json").write_text(json.dumps(out) + "\n")
