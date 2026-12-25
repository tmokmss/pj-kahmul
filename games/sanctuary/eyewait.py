import json

from run import Path, encode, rows, run

keys = encode(Path("eyefinish.txt").read_text())


def check(pause):
    b = keys[:21400] + encode(pause) + keys[21400:22250]
    a = list(rows(run(b)))
    start = a[10700]
    end = next(r for r in a[10701:] if r[16] == 420)
    paused = [r for r in a if r[-1].startswith("WaitConfirmation(7023,")]
    return {
        "updates": end[0] - start[0],
        "ticks": end[2] - start[2],
        "confirmation": len(paused),
        "positions": len({tuple(r[3:7]) for r in paused}),
        "actions": sorted({r[16] for r in paused}),
    }


if __name__ == "__main__":
    out = {}
    for name, wait in [("normal", ""), ("idle", ".600"), ("inventory", "i . " * 300)]:
        out[name] = check(
            "i .6 d . r .14 e f90 " + wait + " r . j .30 i .2" if wait else ""
        )
    print(out)
    Path("eyewait.json").write_text(json.dumps(out, indent=2) + "\n")
