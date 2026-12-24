import json
from concurrent.futures import ThreadPoolExecutor

from adaptive import unpack
from run import Path, encode, rows, run

k = encode(Path("capsule.txt").read_text())
a = unpack(k)
ref = list(rows(run(k)))


def change(indices, kind):
    b = k
    for i in sorted(indices, reverse=True):
        replacement = {
            "inventory": a[i - 1] + "i . e",
            "early": a[i],
            "hold": a[i - 1],
        }[kind]
        b = b[: 2 * (i - 1)] + encode(replacement) + b[2 * (i + 1) :]
    return b


def outcome(b):
    z = next(rows(run(b + bytes(100), False)))
    return [z[1], z[2], z[7]]


def test(i):
    z = outcome(change([i], "inventory"))
    if z[0] == 91 and z[1] < ref[-1][2]:
        return i


def sample(i, cmd):
    z = next(rows(run(k[: 2 * i] + encode(cmd), False)))
    return z[:10]


if __name__ == "__main__":
    idx = [
        i
        for i in range(1, len(a) - 1)
        if "j" in a[i - 1]
        and "j" not in a[i]
        and "j" in a[i + 1]
        and ref[i - 1][22] & 2
    ]
    with ThreadPoolExecutor(6) as pool:
        cuts = list(filter(None, pool.map(test, idx)))
    cases = {
        kind: [outcome(change(pair, kind)) for pair in [[i] for i in cuts] + [cuts]]
        for kind in ["inventory", "early", "hold"]
    }
    b = change(cuts, "inventory")
    assert encode(Path("cancel.txt").read_text()) == b
    assert cases["inventory"][-1] == [91, 9543, 6]
    jumps = {
        cmd: sample(1750, cmd)
        for cmd in ["rjs rjs", "rjs r", "r rjs", "rjsi . e rjs", "rjsi . e rjsi . e lj"]
    }
    damage = {cmd: sample(13280, cmd) for cmd in ["us u", "usi . e us", "usi . e " * 6]}
    Path("cancel-check.json").write_text(
        json.dumps(
            {
                "tested": len(idx),
                "cuts": cuts,
                "cases": cases,
                "jump": jumps,
                "damage": damage,
            },
            indent=2,
        )
        + "\n"
    )
