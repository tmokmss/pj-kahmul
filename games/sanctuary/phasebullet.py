import json
import os
import shutil
import subprocess
import tempfile
from collections import Counter
from pathlib import Path

import run
from phaseshot import shot

if __name__ == "__main__":
    inputs = [shot((0, 10100, n, 4)) for n in range(5)]
    assert "BULLET_TEST" not in os.environ
    refs = [run.run(v) for v in inputs]
    with tempfile.TemporaryDirectory(dir=".local") as tmp:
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
        if i==10090 {
            if let Ok(seed)=std::env::var("BULLET_TEST") {
                self.bullet_manager.seeder=crate::util::rng::XorShift::new(seed.parse().unwrap());
            }
        }
        if i==10720 {
            println!("BULLET_STATE {}",self.bullet_manager.seeder.dump_state());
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
        run.exe = folder / "target/release/doukutsu-rs"
        states = []
        for v, ref in zip(inputs, refs, strict=True):
            lines = run.run(v).splitlines(True)
            assert "".join(x for x in lines if not x.startswith("BULLET_STATE ")) == ref
            states.append(
                next(int(x.split()[1]) for x in lines if x.startswith("BULLET_STATE "))
            )
        out = {}
        for seed in range(199001, 199065):
            os.environ["BULLET_TEST"] = str(seed)
            out[seed] = [next(run.rows(run.run(v, False)))[1:3] for v in inputs]
        print(states)
        print([Counter(x[i][0] for x in out.values()) for i in range(5)])
        print(
            [sum(x[i] == [91, 6488] for x in out.values()) for i in range(5)],
            sum([91, 6488] in x for x in out.values()),
        )
        Path("phasebullet.json").write_text(
            json.dumps({"states": states, "trials": out}) + "\n"
        )
