import json
import shutil
import subprocess
import tempfile
from pathlib import Path

import run
from pressstockcheck import base, best, swap

if __name__ == "__main__":
    results = []
    with tempfile.TemporaryDirectory(dir=".local") as tmp:
        folder = Path(tmp).resolve() / "engine"
        shutil.copytree(
            ".local/engine", folder, ignore=shutil.ignore_patterns(".git", "target")
        )
        weapon = folder / "src/game/weapon/mod.rs"
        code = weapon.read_text()
        assert code.count("    refire_timer: u16,") == 1
        weapon.write_text(
            code.replace("    refire_timer: u16,", "    pub(crate) refire_timer: u16,")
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
        if let Some(w)=w {
            if w.wtype as u8==10 && (10940..=13790).contains(&i) {
                println!("CLOCK {} {} {} {} {}",i,self.nikumaru.tick,w.refire_timer,w.ammo,key[0]);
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
        for z in (base, swap((5, 0, 1)), best):
            expected = run.run(z)
            try:
                run.exe = folder / "target/release/doukutsu-rs"
                log = run.run(z)
            finally:
                run.exe = original
            assert (
                "".join(l for l in log.splitlines(True) if not l.startswith("CLOCK "))
                == expected
            )
            clocks = [
                list(map(int, l.split()[1:]))
                for l in log.splitlines()
                if l.startswith("CLOCK ")
            ]
            print(clocks[-9:])
            results.append(clocks)
    Path("pressclock.json").write_text(json.dumps(results) + "\n")
