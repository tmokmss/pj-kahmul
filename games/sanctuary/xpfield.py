import json
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import run
from centersplice import splice

early = splice([753, 766, 765, 784, 0, 1, 804])


def trace(folder, b):
    original = run.run(b)
    engine = folder / "engine"
    shutil.copytree(
        ".local/engine", engine, ignore=shutil.ignore_patterns(".git", "target")
    )
    p = engine / "src/scene/game_scene.rs"
    s = p.read_text()
    marker = "if (matches!(npc.npc_type,279|294|322)"
    assert s.count(marker) == 1
    p.write_text(
        s.replace(
            marker,
            """if matches!(npc.npc_type,1|316|318|86|87) {
                    print!("~$ {} {} {} {} {} {} {} {}~",i,npc.id,npc.npc_type,npc.x,npc.y,npc.exp,npc.action_num,npc.action_counter);
                }
                """
            + marker,
        )
    )
    subprocess.run(
        [
            Path.home() / ".cargo/bin/cargo",
            "build",
            "--locked",
            "--offline",
            "--release",
            "--no-default-features",
            "--features",
            "exe,ogg-playback",
        ],
        cwd=engine,
        check=True,
    )
    old = run.exe
    run.exe = engine / "target/release/doukutsu-rs"
    try:
        out = run.run(b)
    finally:
        run.exe = old
    chunks = out.split("~")
    assert "".join(chunks[::2]) == original
    return [list(map(int, x[2:].split())) for x in chunks[1::2]]


def summarize(events):
    a = list(run.rows(run.run(early[: 2 * 8860])))
    active = {}
    drops = []
    for i, n, k, x, y, amount, action, counter in events:
        r = a[i]
        key = n, k
        if key not in active or active[key]["end"] + 1 != i:
            active[key] = {
                "npc": n,
                "type": k,
                "amount": amount,
                "stage": r[1],
                "update": i,
                "tick": r[2],
                "spawn": [x, y],
                "player": [r[3], r[4]],
            }
            drops.append(active[key])
        active[key]["end"] = i
    return {
        "b2": sum(d["stage"] == 81 for d in drops),
        "b3": [d for d in drops if d["stage"] == 82 and d["update"] > 6587],
    }


if __name__ == "__main__":
    with TemporaryDirectory(dir=".local") as tmp:
        events = trace(Path(tmp).resolve(), early[: 2 * 8860])
    Path("xpfield.json").write_text(json.dumps(summarize(events), indent=2) + "\n")
