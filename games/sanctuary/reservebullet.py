import json
import os
import shutil
import subprocess
import tempfile
from collections import Counter

import run
from reservecheck import new, old
from run import Path


def main():
    output = {}
    inputs = {"original": old, "saved": new}
    for n in (0, 1):
        b = bytearray(new)
        for i in [1040, 1048][n:]:
            b[2 * i - 1] = b[2 * i + 1] = 0
            b[2 * i] &= 127
        inputs[str(n)] = b
    assert "ROOM87_SEED" not in os.environ
    refs = {k: run.run(v) for k, v in inputs.items()}
    with tempfile.TemporaryDirectory(dir=".local") as temp:
        folder = Path(temp).resolve() / "engine"
        shutil.copytree(
            ".local/engine", folder, ignore=shutil.ignore_patterns(".git", "target")
        )
        file = folder / "src/scene/game_scene.rs"
        code = file.read_text()
        pos = "let i=INDEX.fetch_add(1,Ordering::Relaxed);"
        assert code.count(pos) == 1
        code = code.replace(
            pos,
            pos
            + """
        if matches!(i,850|930|1035|1050|1694|3403|5068|5074|5420|6330|9246|10964) {
            println!("PROJECTILE {} {}", i,self.bullet_manager.seeder.dump_state());
        }""",
        )
        init = "self.npc_list.set_rng_seed(state.game_rng.next());"
        assert code.count(init) == 1
        code = code.replace(
            init,
            """if self.stage_id==87 {
            if let Ok(seed)=std::env::var("ROOM87_SEED") {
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
        original = run.exe
        run.exe = folder / "target/release/doukutsu-rs"
        try:
            for name, b in inputs.items():
                log = run.run(b)
                assert (
                    "".join(
                        x
                        for x in log.splitlines(True)
                        if not x.startswith("PROJECTILE ")
                    )
                    == refs[name]
                )
                output[name] = {
                    int(x.split()[1]): int(x.split()[2])
                    for x in log.splitlines()
                    if x.startswith("PROJECTILE ")
                }
                print(name, output[name][1050], output[name][5068], flush=True)
            trials = []
            for seed in range(176001, 176065):
                os.environ["ROOM87_SEED"] = str(seed)
                trials.append(
                    [seed, *[next(run.rows(run.run(b, False)))[:8] for b in (old, new)]]
                )
            print(Counter((a[1], b[1]) for _, a, b in trials))
            output["room"] = trials
        finally:
            run.exe = original
            os.environ.pop("ROOM87_SEED", None)
    Path("reservebullet.json").write_text(json.dumps(output) + "\n")


if __name__ == "__main__":
    main()
