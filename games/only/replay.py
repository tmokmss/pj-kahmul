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
                "--no-window",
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
