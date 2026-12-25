import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from bypassledge import base, ledge
from run import encode, rows, run
from select_run import compact


def rope(c):
    z, d, t = c
    return (
        ledge(z[-1])[: 2 * (312 + z[0])]
        + base[2684:3112]
        + encode("r") * (d - 10)
        + base[3112 : 2 * (1614 + t)]
        + base[3270:]
    )


def test(c):
    b = rope(c)
    a = next(rows(run(b[: -len(base[3338:])], False)))
    if a[1] == 81:
        return a[2], c


if __name__ == "__main__":
    opts = json.loads(Path(".local/bypassfine").read_text())
    cases = [
        (z, d, t)
        for z in opts[:15]
        for d in range(10, 20)
        for t in range(1, 23)
        if z[0] + d + t <= 919
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(filter(None, pool.map(test, cases)))
    print(len(cases), len(out), out[:1], flush=True)
    for tick, c in out:
        b = rope(c)
        r = next(rows(run(b, False)))
        if r[1] == 91:
            print(r[:8], c, flush=True)
            Path("bypassrope.txt").write_text(compact(b))
            break
    Path(".local/bypassrope").write_text(json.dumps(out))
