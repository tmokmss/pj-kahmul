import json
import os
import shutil
import subprocess
import tempfile
from collections import Counter
from pathlib import Path

import run
from seamdoorcheck import aligned, best

if __name__ == "__main__":
    inputs = {"previous": aligned, "new": best}
    assert "ROOM88_SEED" not in os.environ
    refs = {k: run.run(v) for k, v in inputs.items()}
    with tempfile.TemporaryDirectory(dir=".local") as temp:
        folder = Path(temp).resolve() / "engine"
        shutil.copytree(
            ".local/engine", folder, ignore=shutil.ignore_patterns(".git", "target")
        )
        file = folder / "src/scene/game_scene.rs"
        code = file.read_text()
        init = "self.npc_list.set_rng_seed(state.game_rng.next());"
        assert code.count(init) == 1
        code = code.replace(
            init,
            """if self.stage_id==88 {
            if let Ok(seed)=std::env::var("ROOM88_SEED") {
                state.game_rng=crate::util::rng::XorShift::new(seed.parse().unwrap());
            }
        }
        """
            + init,
        )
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

        run.exe = folder / "target/release/doukutsu-rs"
        for k, v in inputs.items():
            assert run.run(v) == refs[k]
        trials = []
        for seed in range(207001, 207065):
            os.environ["ROOM88_SEED"] = str(seed)
            pair = []
            for v in inputs.values():
                a = list(run.rows(run.run(v)))
                entry = next((r[:9] for r in a if r[1] == 87), None)
                pair.append([entry, a[-1][:8]])
            trials.append([seed, *pair])
        print(
            Counter(
                (x[0][2] if x[0] else None, y[0][2] if y[0] else None, x[1][1], y[1][1])
                for _, x, y in trials
            )
        )
        Path("seamroom.json").write_text(json.dumps(trials) + "\n")
