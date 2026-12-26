import json
import os
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import run
from curlystock import stock
from curlyvolley import best, volley

if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = {
        "record": best[:24120],
        "skip": stock((1, 11684, 11703))[:24120],
        "replace": volley((11155, 8, 3, 128))[:24120],
    }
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
        if (11160..=11190).contains(&i) || (11684..=11733).contains(&i) || (12053..=12060).contains(&i) {
            println!("ARC {} {} 0 {}",i,self.nikumaru.tick,self.bullet_manager.seeder.dump_state());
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
                    list(map(int, l.split()[1:])) for l in lines if l.startswith("ARC ")
                ]
        finally:
            run.exe = old
        Path("curlyflight.json").write_text(
            json.dumps(out, separators=(",", ":")) + "\n"
        )
