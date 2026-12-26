import json
import os
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import run
from landcheck import fast, new
from wallfinish import cases

if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = dict(zip(["landend", "wallend", "early", "wait"], [fast, new, *cases]))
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
        for npc in self.npc_list.iter_alive(&self.npc_token){
            if npc.npc_type==86 {
                println!("AMMO {} {} {} {} {} {} {} {} {}",i,self.nikumaru.tick,self.stage_id,npc.id,npc.x,npc.y,self.player1.x,self.player1.y,npc.exp);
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
                assert "".join(l for l in lines if not l.startswith("AMMO ")) == refs[i]
                hits = [
                    list(map(int, l.split()[1:]))
                    for l in lines
                    if l.startswith("AMMO ")
                ]
                out[i] = []
                active = {}
                for r in hits:
                    k = tuple(r[2:4])
                    if k not in active or active[k][1][0] + 1 != r[0]:
                        active[k] = [r, r, r]
                        out[i].append(active[k])
                    active[k][1] = r
                    active[k][2] = min(
                        active[k][2],
                        r,
                        key=lambda z: (z[4] - z[6]) ** 2 + (z[5] - z[7]) ** 2,
                    )
        finally:
            run.exe = old
        Path("landammo.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")
