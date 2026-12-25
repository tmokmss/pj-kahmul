import json
import shutil
import subprocess
import tempfile

import run
from run import Path, encode

src = encode(Path("arcgate.txt").read_text())
code_log = """if self.stage_id == 82 && self.nikumaru.tick >= 3470 && self.nikumaru.tick <= 3536 {
                for (i,b) in self.bullet_manager.bullets.iter().enumerate() {
                    if b.cond.alive() && (b.btype == 30 || b.btype == 33) {
                        println!("ARC {} {} {} {} {} {} {}", self.nikumaru.tick,i,b.btype,b.x,b.y,b.vel_x,b.vel_y);
                    }
                }
            }
            """
hit = """if npc.npc_type == 322 && npc.x == 368*512 && self.stage_id == 82 {
                        println!("HIT {} {} {} {} {}",self.nikumaru.tick,bullet.btype,bullet.x,bullet.y,bullet.damage);
                    }
                    """


def trace(src, code_log, hit):
    ref = run.run(src)
    with tempfile.TemporaryDirectory(dir=".local") as temp:
        folder = Path(temp).resolve() / "engine"
        shutil.copytree(
            ".local/engine", folder, ignore=shutil.ignore_patterns(".git", "target")
        )
        file = folder / "src/scene/game_scene.rs"
        code = file.read_text()
        for pos, extra in [
            ("self.tick_npc_bullet_collissions(state);", code_log),
            (
                "if npc.npc_flags.shootable() {\n                    npc.life = (npc.life as i32).saturating_sub(bullet.damage",
                hit,
            ),
        ]:
            assert code.count(pos) == 1
            code = code.replace(pos, extra + pos, 1)
        file.write_text(code)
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
        try:
            log = run.run(src)
        finally:
            run.exe = old
    assert (
        "".join(x for x in log.splitlines(True) if not x.startswith(("ARC ", "HIT ")))
        == ref
    )
    result = {
        k: [
            list(map(int, x.split()[1:]))
            for x in log.splitlines()
            if x.startswith(k + " ")
        ]
        for k in ["ARC", "HIT"]
    }
    return result


if __name__ == "__main__":
    result = trace(
        src,
        code_log,
        hit.replace("if npc.npc_type", "if npc.npc_flags.shootable() && npc.npc_type"),
    )
    print(result["HIT"])
    Path("arctrace.json").write_text(json.dumps(result) + "\n")
