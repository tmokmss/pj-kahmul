import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from dashside import attack
from keymap import keyboard
from run import encode, rows, run
from select_run import compact


def read(v):
    r = next(rows(run(v, False)))
    b = list(map(int, r[-1].split("|340,")[1].split("|")[0].split(",")))
    return (b[2], b[0], r[3] // 512, r[7], b[-1], v)


def play(side, pool):
    start = attack((8776, 8825, 1, 7) if side else (8785, 8825, 0, 7))
    start = bytes(start[: 8841 * 2])
    live = [start]
    trace = []
    for t in range(8841, 8953, 8):
        actions = []
        for horizontal in ("", "l", "r"):
            for aim in ("u", "", "d") if t < 8865 else ("u", ""):
                for swaps in (True, False):
                    a = bytearray(keyboard(encode(horizontal + aim + "f8")))
                    if swaps:
                        for i in [1, 5]:
                            a[i * 2 + 1] |= 1
                            a[i * 2 + 5] |= 2
                    actions.append(bytes(a))
        batch = [v + x for v in live for x in actions]
        batch.append(
            bytes(
                attack((8776, 8825, 1, 7) if side else (8785, 8825, 0, 7))[
                    : (t + 8) * 2
                ]
            )
        )
        out = sorted(pool.map(read, batch), key=lambda z: (z[0], abs(z[1] - z[2])))
        trace.append([t + 8, len(batch), out[0][:-1]])
        print(side, t + 8, out[0][:-1], flush=True)
        if not out[0][0]:
            wins = []
            for hp, x, p, h, state, v in out:
                if hp:
                    break
                a = list(rows(run(v + bytes(4))))
                r = next(r for r in a if r[-1].startswith("WaitTicks(900,"))
                n = r[0]
                v = (v + bytes(4))[: 2 * n]
                ammo = (
                    r[14]
                    if r[11] == 10
                    else next(rows(run(v + encode("p"), False)))[14]
                )
                wins.append([n, -ammo, r[:15], compact(v[8841 * 2 :])])
            return trace, sorted(wins)
        keep = {}
        for hp, x, p, h, state, v in out:
            keep.setdefault(((p - x) // 4, state, v[-5] & 3), v)
        live = list(keep.values())[:12]
    return trace, []


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        for side in (1, 0):
            trace, res = play(side, pool)
            Path(f".local/dash{side}").write_text(json.dumps([trace, res]))
            print(len(res), [r[:2] for r in res[:4]], flush=True)
