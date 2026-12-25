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
                """if self.stage_id == 82 {
            if let Ok(seed) = std::env::var("ROOM82_SEED") {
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
        assert "ROOM82_SEED" not in os.environ
        for name in ("sprinttrim", "shelfarm"):
            b = encode(Path(name + ".txt").read_text())
            expected = run.run(b)
            end = next(r[0] for r in rows(expected) if r[1] == 91)
            run.exe = folder / "target/release/doukutsu-rs"
            try:
                assert run.run(b) == expected
                trials = []
                for seed in range(193001, 193065):
                    os.environ["ROOM82_SEED"] = str(seed)
                    a = list(rows(run.run(b[: 2 * end])))
                    cross = next(
                        (r[2] for r in a if r[1] == 82 and r[3] <= 672 * 512), None
                    )
                    talk = next(
                        (
                            r[2]
                            for r in a
                            if r[1] == 82 and r[-1].startswith("Running(901,")
                        ),
                        None,
                    )
                    trials.append([seed, a[3344][19], a[-1][:8], cross, talk])
                assert len({z[1] for z in trials}) == 64
                result[name] = trials
                print(name, Counter((z[2][1], z[3], z[4]) for z in trials))
            finally:
                os.environ.pop("ROOM82_SEED", None)
                run.exe = original
    Path("shelfroom.json").write_text(json.dumps(result) + "\n")


if __name__ == "__main__":
    test()
