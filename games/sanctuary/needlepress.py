import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from select_run import compact

initial = encode(Path("needle.txt").read_text())


def test(v):
    r = next(rows(run(v, False)))
    if r[7]:
        return r[:17], v


def search(pool):
    live = [initial]
    history = []
    for step in range(36):
        actions = [
            keyboard(encode(d + j + "uf10")) for d in ["", "l", "r"] for j in ["", "j"]
        ]
        actions.extend(
            keyboard(encode(x))
            for x in [
                "luf4 ruf6",
                "ruf4 luf6",
                "uf4 luf6",
                "uf4 ruf6",
                "ujf4 uf6",
                "uf4 ujf6",
                "uf4 lujf6",
                "uf4 rujf6",
            ]
        )
        batch = [v + x for v in live for x in actions]
        results = sorted(
            filter(None, pool.map(test, batch)),
            key=lambda z: (z[0][15], abs(z[0][3] - 160 * 512), z[0][4]),
        )
        if not results:
            break
        chosen = {}
        for r, v in results:
            key = (r[3] // 4096, r[4] // 8192, r[5] // 1024, r[6] // 1024)
            chosen.setdefault(key, v)
        live = list(chosen.values())[:14]
        best, w = results[0]
        history.append([len(batch), len(results), best])
        print(step, best[3] // 512, best[4] // 512, best[15], len(live), flush=True)
        Path(".local/needlelead").write_text(compact(w))
        if not best[15]:
            break
    Path(".local/needlebeam").write_text(json.dumps(history))


def replay():
    from snakesupply import base

    w = encode(Path(".local/needlelead").read_text()) + keyboard(encode("uf20"))
    a = list(rows(run(w + base[6184 * 2 :])))
    defeat = next(r for r in a if r[16] == 501)
    assert defeat[0] == len(w) // 2
    arrival = next(r for r in a if r[1] == 87)
    assert min(r[7] for r in a[6079 : arrival[0] + 1]) == 4
    v = (w + base[6184 * 2 :])[: arrival[0] * 2]
    assert keyboard(v) == v
    Path("needlepress.txt").write_text(compact(v))
    assert encode(Path("needlepress.txt").read_text()) == v
    comparison = [list(rows(run(v))) == a[: arrival[0] + 1] for _ in range(3)]
    assert all(comparison)
    result = {
        "steps": json.loads(Path(".local/needlebeam").read_text()),
        "defeat": defeat[:17],
        "arrival": arrival[:17],
        "continuation": a[-1][:17],
        "replays": comparison,
    }
    Path("needlepress.json").write_text(json.dumps(result) + "\n")


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        search(pool)
    replay()
