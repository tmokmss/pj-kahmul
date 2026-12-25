import json
from itertools import product
from pathlib import Path

from lid import encode, keyboard, rows, run, v
from lidbat import b


def control(menu, aim, shot):
    z = v[: 2 * 9476]
    for i in range(9476, 9480):
        k = v[2 * i : 2 * i + 2]
        if i % 2 and aim:
            k[0] = 1
        if i % 2 and shot:
            k[0] |= 128
            k[1] |= 128
        if menu:
            k[0] |= 32
            k[1] |= 16
            k += encode(". e")
        z += k
    z += v[2 * 9480 :]
    assert keyboard(z) == z
    if menu and aim and shot:
        assert z[: 2 * 9509] == b[: 2 * 9509]
    a = list(rows(run(z[: 2 * 9700])))
    t = next((p[0] for p in a[9480:] if p[16] == 222), None)
    return {
        "menu": menu,
        "aim": aim,
        "shot": shot,
        "transition": a[t][:17] if t else None,
        "after": a[t + 2][:17] if t and t + 2 < len(a) else None,
        "hp": a[-1][15],
    }


if __name__ == "__main__":
    out = [control(*c) for c in product([False, True], repeat=3)]
    print([(r["transition"][2] if r["transition"] else None, r["hp"]) for r in out])
    Path("lidproof.json").write_text(json.dumps(out) + "\n")
