import json
import os
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import run
from orderarc import best, fire


def shot(i):
    v = bytearray(fire((11648, i, 4)))
    v[2 * 11716 :] = best[2 * 11716 : 2 * 12065]
    return bytes(v)


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = {i: shot(i) for i in range(11652, 11690)}
    cases[0] = best[: 2 * 12065]
    refs = {i: run.run(v) for i, v in cases.items()}
    with TemporaryDirectory(dir=".local") as tmp:
        folder = Path(tmp).resolve() / "engine"
        shutil.copytree(
            ".local/engine", folder, ignore=shutil.ignore_patterns(".git", "target")
        )
        p = folder / "src/scene/game_scene.rs"
        s = p.read_text()
        key = "let i=INDEX.fetch_add(1,Ordering::Relaxed);"
        assert s.count(key) == 1
        p.write_text(
            s.replace(
                key,
                key
                + """
        if i>=11648 {
            for b in self.bullet_manager.bullets.iter(){
                if (28..=33).contains(&b.btype) {
                    println!("ARC {} {} {} {} {} {} {} {} {} {}",i,self.nikumaru.tick,b.btype,b.counter1,b.action_counter,b.x,b.y,b.vel_x,b.vel_y,b.life);
                }
            }
        }
""",
            )
        )
        subprocess.run(
            [
                Path.home() / ".cargo/bin/cargo",
                "build",
                "--offline",
                "--locked",
                "--release",
                "--no-default-features",
                "--features",
                "exe,ogg-playback",
            ],
            cwd=folder,
            check=True,
        )
        old = run.exe
        run.exe = folder / "target/release/doukutsu-rs"
        out = {}
        try:
            for i, v in cases.items():
                lines = run.run(v).splitlines(True)
                assert "".join(l for l in lines if not l.startswith("ARC ")) == refs[i]
                out[i] = [
                    list(map(int, l.split()[1:]))
                    for l in lines
                    if l.startswith("ARC ") and (not i or int(l.split()[1]) > i)
                ]
        finally:
            run.exe = old
        Path("orderflight.json").write_text(
            json.dumps(out, separators=(",", ":")) + "\n"
        )
