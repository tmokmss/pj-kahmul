import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from archshock import brake
from keymap import keyboard
from run import rows, run

cases = [
    r[2] for r in json.loads(Path("archshock-search.json").read_text()) if r[5][15] == 0
]


def test(q):
    z = brake(q)
    a = rows(run(z[:22200]).split("@ 10900 ", 1)[1])
    kill = next(r for r in a if r[16] == 501)
    v = z[: 2 * kill[0]] + z[2 * 10975 :]
    assert keyboard(v) == v
    b = list(rows(run(v).split("@ 11000 ", 1)[1]))
    exitroom = next((r[:17] for r in b if r[1] == 85), None)
    return [q, kill[:17], exitroom, b[-1][:17]]


if __name__ == "__main__":
    with ThreadPoolExecutor(3) as pool:
        out = list(pool.map(test, cases))
    print(len(out), {r[1][2] for r in out}, {r[3][1] for r in out}, out[:1])
    Path("dropalign.json").write_text(json.dumps(out) + "\n")
