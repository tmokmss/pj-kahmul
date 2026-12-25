import json
import os
import shutil
import subprocess
import tempfile
from collections import Counter

import run
from run import Path, encode, rows


def test():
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
                """if self.stage_id == 85 {
            if let Ok(seed) = std::env::var("ROOM85_SEED") {
                state.game_rng = crate::util::rng::XorShift::new(seed.parse().unwrap());
            }
        }
        """
                + at,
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
        assert "ROOM85_SEED" not in os.environ
        for name in ("backearly", "ceilingdoor", "ceilingmenu"):
            b = encode(Path(name + ".txt").read_text())
            expected = run.run(b)
            end = next(r[0] for r in rows(expected) if r[1] == 88)
            run.exe = folder / "target/release/doukutsu-rs"
            try:
                assert run.run(b) == expected
                trials = []
                for seed in range(164001, 164065):
                    os.environ["ROOM85_SEED"] = str(seed)
                    a = list(rows(run.run(b[: 2 * end])))
                    trials.append([seed, a[6731][19], a[-1][:8]])
                assert len({z[1] for z in trials}) == 64
                result[name] = trials
                print(name, Counter(tuple(z[2][1:5]) for z in trials))
            finally:
                os.environ.pop("ROOM85_SEED", None)
                run.exe = original
    Path("ceilingseed.json").write_text(json.dumps(result) + "\n")


if __name__ == "__main__":
    test()
