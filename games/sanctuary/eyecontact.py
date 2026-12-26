import os
import shutil
import subprocess
import tempfile

import run
from eyepierce import Path, json, paths, pierce


def measure(v):
    raw = run.run(v)
    hits = []
    for line in raw.splitlines():
        if line.startswith("@ "):
            i = int(line.split()[1])
        if line.startswith("HIT "):
            hits.append([i + 1, *map(int, line.split()[1:])])
    return raw, hits


if __name__ == "__main__":
    result = {}
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp) / "engine"
        shutil.copytree(
            ".local/engine", folder, ignore=shutil.ignore_patterns(".git", "target")
        )
        file = folder / "src/scene/game_scene.rs"
        code = file.read_text()
        at = "self.npc_list.set_rng_seed(state.game_rng.next());"
        assert code.count(at) == 1
        file.write_text(
            code.replace(
                at,
                """if self.stage_id==87 {
            if let Ok(seed)=std::env::var("ROOM87_SEED") {
                state.game_rng=crate::util::rng::XorShift::new(seed.parse().unwrap());
            }
        }
        """
                + at,
            )
        )
        hit = folder / "src/game/player/player_hit.rs"
        code = hit.read_text()
        at = "self.damage(npc.damage as i32, state, npc_list);"
        assert code.count(at) == 2
        hit.write_text(
            code.replace(
                at,
                """let hp_before=self.life;
        self.damage(npc.damage as i32, state, npc_list);
        if self.life<hp_before && npc.npc_type==342 {
            println!("HIT {} {} {} {} {} {} {} {}",npc.id,npc.action_num,npc.life,npc.npc_flags.shootable() as u8,npc.x,npc.y,hp_before,self.life);
        }""",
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
        assert "ROOM87_SEED" not in os.environ
        variants = [
            v[:33820] for v in [paths[4645], pierce((4645, 16885, 0, 16890, 16906))]
        ]
        expected = [run.run(v) for v in variants]
        try:
            run.exe = folder / "target/release/doukutsu-rs"
            for s in [0, *range(390001, 390065)]:
                if s:
                    os.environ["ROOM87_SEED"] = str(s)
                result[s] = []
                for i, v in enumerate(variants):
                    raw, hits = measure(v)
                    if not s:
                        assert (
                            "".join(
                                l
                                for l in raw.splitlines(True)
                                if not l.startswith("HIT ")
                            )
                            == expected[i]
                        )
                    result[s].append(hits)
        finally:
            os.environ.pop("ROOM87_SEED", None)
            run.exe = old
    Path("eyecontact.json").write_text(json.dumps(result) + "\n")
    print(result[0])
