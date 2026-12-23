import json
import os
import subprocess
from pathlib import Path

base = Path(__file__).resolve().parent
work = base / ".work"


def play(name, blocks):
    route = work / f"{name}.json"
    trace = work / f"{name}.jsonl"
    route.write_text(json.dumps(blocks))
    trace.write_text("")
    with (work / f"{name}.log").open("w") as log:
        subprocess.run(
            [
                work / "Godot.app/Contents/MacOS/Godot",
                "--audio-driver",
                "Dummy",
                "--path",
                work / "measured",
                "--fixed-fps",
                "60",
                "--disable-render-loop",
            ],
            env=dict(
                os.environ, HOME=str(work / "home"), ROUTE=str(route), TRACE=str(trace)
            ),
            stdout=log,
            stderr=subprocess.STDOUT,
            check=True,
            timeout=30,
        )
    rows = list(map(json.loads, trace.read_text().splitlines()))
    assert len(rows) == sum(b["ticks"] for b in blocks), name
    return rows


for name, expected in [
    ("control", 3113),
    ("finish", 2858),
    ("chain", 2755),
    ("combined", 2642),
    ("route", 2573),
]:
    blocks = json.loads((base / "routes" / f"{name}.json").read_text())
    rows = play(name, blocks)
    end = next(r for r in rows if r["end"])
    assert end["tick"] == expected and rows[-1]["scene"] == "TheEnd"
    assert len(end["keys"]) == 4 and len(end["powers"]) == 3
    assert end["letters"] == ["level6_letter1"]
    print(name, expected, round(expected / 60, 2), end["deaths"], flush=True)

# 第2面の再ジャンプを一つずつ変更し、ほかの入力時刻は保つ。
blocks = json.loads((base / "routes/route.json").read_text())
frames = [b["held"] for b in blocks for _ in range(b["ticks"])]
for tick, death in [(312, 316), (337, 341)]:
    start = tick - 1
    assert frames[start : start + 4] == [["move_left", "jump"]] * 4
    for shift in (-1, 1, None):
        trial = frames[:395]
        trial[start : start + 4] = [["move_left"]] * 4
        if shift is not None:
            trial[start + shift : start + shift + 4] = frames[start : start + 4]
        result = play(f"jump-{tick}-{shift}", [{"ticks": 1, "held": f} for f in trial])
        first = next(r["tick"] for r in result if r["deaths"])
        print(tick, shift, first, flush=True)
        assert first == death
