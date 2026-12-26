import json
import shutil
import subprocess
import tempfile
from pathlib import Path

import run
from ridgecover import pair, start
from ridgeprime import base
from shaftrejoincheck import fast

if __name__ == "__main__":
    results = []
    with tempfile.TemporaryDirectory(dir=".local") as tmp:
        folder = Path(tmp).resolve() / "engine"
        shutil.copytree(
            ".local/engine", folder, ignore=shutil.ignore_patterns(".git", "target")
        )
        scene = folder / "src/scene/game_scene.rs"
        code = scene.read_text()
        point = "let w=self.inventory_player1.get_current_weapon();"
        assert code.count(point) == 1
        scene.write_text(
            code.replace(
                point,
                point
                + """
        if self.stage_id == 82 && (9126..=9131).contains(&i) {
            for npc in self.npc_list.iter_alive(&self.npc_token){
                if npc.id>=256 {
                    println!("ITEM {} {} {} {} {} {} {} {} {}",i,npc.id,npc.npc_type,npc.x,npc.y,npc.vel_x,npc.vel_y,npc.exp,npc.action_num);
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
        original = run.exe
        for z in (fast, base, start, pair((9241, 128))):
            expected = run.run(z)
            try:
                run.exe = folder / "target/release/doukutsu-rs"
                log = run.run(z)
            finally:
                run.exe = original
            assert (
                "".join(l for l in log.splitlines(True) if not l.startswith("ITEM "))
                == expected
            )
            items = [
                list(map(int, l.split()[1:]))
                for l in log.splitlines()
                if l.startswith("ITEM ")
            ]
            print(
                [
                    r
                    for r in items
                    if r[2] == 1
                    and abs(r[3] // 512 - 1024) < 3
                    and abs(r[4] // 512 - 208) < 5
                ][:5]
            )
            results.append(items)
    Path("ridgeitems.json").write_text(json.dumps(results) + "\n")
