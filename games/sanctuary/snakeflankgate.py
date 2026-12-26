import json
import os
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import run
from run import encode, rows
from snakeflank import flank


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
            """if npc.npc_type == 46 && npc.event_num == 290 {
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


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    v = flank((1, 2, 43, 1)) + encode("l300")
    fast = encode(Path("mesahoverfast.txt").read_text())[: 2 * 8500]
    with TemporaryDirectory(dir=".local") as tmp:
        path = Path(tmp).resolve()
        events = trace(path, fast)
        old = run.exe
        run.exe = path / "engine/target/release/doukutsu-rs"
        try:
            chunks = run.run(v).split("~")
        finally:
            run.exe = old
        assert "".join(chunks[::2]) == run.run(v)
        extra = [list(map(int, x[2:].split())) for x in chunks[1::2]]
    out = []
    for z, data in [(fast, events), (v, extra)]:
        a = list(rows(run.run(z)))
        cross = [
            [i, a[i][2], a[i][3], a[i][4], x, y]
            for i, _, _, x, y, *_ in data
            if abs(x - a[i][3]) < 8 * 512
        ]
        closest = min(cross, key=lambda t: abs(t[3] - t[5])) if cross else None
        after = next(
            (r[:15] for r in a if r[2] > 1900 and "322,1792," not in r[-1]), None
        )
        result = [len(data), min(e[4] for e in data), closest, after, a[-1][:15]]
        print(result)
        out.append(result)
    Path("snakeflankgate.json").write_text(json.dumps(out) + "\n")
