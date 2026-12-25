import json
import os
import shutil
import subprocess
import tempfile
from collections import Counter

import run
from run import Path, encode, rows


def compare(names, first, output):
    result = {}
    with tempfile.TemporaryDirectory(dir=".local") as tmp:
        folder = Path(tmp).resolve() / "engine"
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
                """if self.stage_id == 87 {
            if let Ok(seed) = std::env::var("ROOM87_SEED") {
                state.game_rng = crate::util::rng::XorShift::new(seed.parse().unwrap());
            }
        }
        """
                + at,
            )
        )
        hit = folder / "src/game/player/player_hit.rs"
        damage = "self.damage(npc.damage as i32, state, npc_list);"
        code = hit.read_text()
        assert code.count(damage) == 2
        hit.write_text(
            code.replace(
                damage,
                """let prev_life=self.life;
            self.damage(npc.damage as i32, state, npc_list);
            if self.life<prev_life {println!("HIT {} {} {} {} {} {}", npc.npc_type, npc.action_num, npc.damage, prev_life,self.life,npc.id);}""",
            )
        )

        def trace(b):
            raw = run.run(b)
            hits = []
            tick = 0
            for line in raw.splitlines():
                if line.startswith("@ "):
                    tick = int(line.split(" ", 4)[3])
                if line.startswith("HIT ") and tick >= 4516:
                    hits.append([tick, *map(int, line.split()[1:])])
            return list(rows(raw)), hits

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
        assert "ROOM87_SEED" not in os.environ
        for name in names:
            b = encode(Path(name + ".txt").read_text())
            expected = run.run(b)
            end = next(r[0] for r in rows(expected) if r[1] == 91)
            run.exe = folder / "target/release/doukutsu-rs"
            try:
                baseline, hits = trace(b)
                assert baseline == list(rows(expected))
                result[name + "_control"] = hits
                trials = []
                for seed in range(first, first + 64):
                    os.environ["ROOM87_SEED"] = str(seed)
                    a, hits = trace(b[: 2 * end])
                    talk = next(
                        r[2] for r in a if r[1] == 87 and "500," in r[-1].split("|")[0]
                    )
                    trials.append([seed, a[7833][19], a[-1][:8], hits, talk])
                assert len({z[1] for z in trials}) == 64
                result[name] = trials
                print(name, Counter(tuple(z[2][1:3]) for z in trials))
            finally:
                os.environ.pop("ROOM87_SEED", None)
                run.exe = original
    Path(output).write_text(json.dumps(result) + "\n")


if __name__ == "__main__":
    compare(("slitsalvo", "carryfinal"), 171001, "ballosseed.json")
