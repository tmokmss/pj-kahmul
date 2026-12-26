import json
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import run
from shelffuel import crossing, enter, fast, rows, unpack


def build(folder):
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
            """if self.stage_id==82 && npc.damage==8 && (npc.x-p.x).abs()<65536 {
                    print!("~$ {} {} {} {} {} {} {} {}~",i,npc.id,npc.npc_type,npc.x,npc.y,npc.vel_x,npc.action_num,npc.vel_y);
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
    return engine / "target/release/doukutsu-rs"


def trace(exe):
    ref = list(rows(run.run(fast)))
    old = run.exe
    out = []
    for seed in [12345, 385048, 385050, 385008]:
        if seed == 12345:
            p = ref[8303]
            v = fast
        else:
            _, w, p = crossing(seed, 112, fast, ref, unpack(fast))
            v = w + enter(p, 2)
        v = v[: 2 * (p[0] + 1900)]
        original = run.run(v, seed=seed)
        run.exe = exe
        try:
            chunks = run.run(v, seed=seed).split("~")
        finally:
            run.exe = old
        assert "".join(chunks[::2]) == original
        a = list(rows(original))
        for x in chunks[1::2]:
            i, n, k, u, y, _, act, _ = map(int, x[2:].split())
            r = a[i]
            t = r[2] - p[2] - 4 * (p[8] < 9)
            if 465 <= t <= 490 and (t != 469 and t != 471 or a[i - 1][2] != r[2]):
                out.append(
                    [seed, t, r[7], n, k, (u - r[3]) // 512, (y - r[4]) // 512, act]
                )
    Path("shelfsource.json").write_text(json.dumps(out) + "\n")
    print([z for z in out if abs(z[5]) < 12 and abs(z[6]) < 12][:25])


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        trace(build(Path(tmp)))
