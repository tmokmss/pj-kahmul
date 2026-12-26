import json
import os
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import run
from landcheck import fast, new
from landmatch import candidates, match
from wallreserve import base


def observe(cases):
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
        if (12685..=13068).contains(&i) {
            for npc in self.npc_list.iter_alive(&self.npc_token){
                if npc.npc_type==325 {
                    println!("BOLT {} {} {} {} {} {} {} {}",i,self.nikumaru.tick,npc.id,npc.x,npc.y,npc.action_counter,npc.damage,npc.life);
                }
            }
        }
""",
            )
        )
        hit = folder / "src/game/player/player_hit.rs"
        damage = "self.damage(npc.damage as i32, state, npc_list);"
        code = hit.read_text()
        assert code.count(damage) == 2
        hit.write_text(
            code.replace(
                damage,
                "let hp=self.life;"
                + damage
                + 'if self.life<hp {println!("BOLT -1 {} {} {} {} {} {} {}",npc.npc_type,npc.id,npc.x,npc.y,npc.action_counter,npc.damage,npc.life);}',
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
                assert "".join(l for l in lines if not l.startswith("BOLT ")) == refs[i]
                hits = [
                    list(map(int, l.split()[1:]))
                    for l in lines
                    if l.startswith("BOLT ")
                ]
                out[i] = hits
        finally:
            run.exe = old
        return out


if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    cases = {
        name: v[: 2 * 13068]
        for name, v in zip(
            ["landend", "wallend", "early", "pickup", "shift", "shift2"],
            [fast, new, base, match((0, 11267, 46)), *candidates],
        )
    }
    Path("landbolt.json").write_text(
        json.dumps(observe(cases), separators=(",", ":")) + "\n"
    )
