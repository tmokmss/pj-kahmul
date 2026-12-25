import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from keymap import keyboard
from run import encode, rows, run
from select_run import compact
from snakesupply import base


def step(v):
    r = next(rows(run(v, False)))
    if r[7] == 31:
        return r[:17], v


def search():
    live = [base[: 6035 * 2]]
    history = []
    with ThreadPoolExecutor(6) as pool:
        for i in range(24):
            t = 6035 + 10 * i
            cycle = bytearray(base[6035 * 2 : 6039 * 2] * 3)
            if i % 2:
                cycle = cycle[4:]

            choices = [
                ".10",
                "j10",
                "r10",
                "l10",
                "lj10",
                "rj10",
                ".4 j6",
                "j4 .6",
                "l4 r6",
                "r4 l6",
                ".4 r6",
                ".4 l6",
            ]
            actions = [
                bytes((a & ~67) | b for a, b in zip(cycle, keyboard(encode(x))))
                for x in choices
            ]
            batch = [v + x for v in live for x in actions] + [base[: (t + 10) * 2]]
            out = sorted(
                filter(None, pool.map(step, batch)),
                key=lambda z: (z[0][15], abs(z[0][3] - 81920), z[0][4]),
            )
            if not out:
                break
            groups = {}
            for r, w in out:
                groups.setdefault(
                    (r[3] // 3072, r[4] // 6144, r[5] // 768, r[6] // 768), w
                )
            live = list(groups.values())[:12]
            r, w = out[0]
            print(t, r[15], r[14], len(live), flush=True)
            history.append([len(batch), len(out), r])
            if r[15] == 0:
                z = next(r for r in rows(run(w + bytes(4))) if r[16] == 501)
                w = w[: z[0] * 2] + base[6184 * 2 :]
                a = list(rows(run(w)))
                print(z[:17], a[-1][:17])
                Path("fullpress.txt").write_text(compact(w))
                history.append([z[:17], a[-1][:17]])
                break
    Path("fullpress.json").write_text(json.dumps(history) + "\n")


if __name__ == "__main__":
    search()
