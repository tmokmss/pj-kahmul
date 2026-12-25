import json
import os
import shutil
import subprocess
import tempfile
from collections import Counter
from contextlib import contextmanager
from pathlib import Path

import run
from phaseshot import shot


@contextmanager
def bullet_engine(inputs, start, sample):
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
        if i==START {
            if let Ok(seed)=std::env::var("BULLET_TEST") {
                self.bullet_manager.seeder=crate::util::rng::XorShift::new(seed.parse().unwrap());
            }
        }
        if i==SAMPLE {
            println!("BULLET_STATE {}",self.bullet_manager.seeder.dump_state());
        }
""".replace("START", str(start)).replace("SAMPLE", str(sample)),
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
        run.exe = folder / "target/release/doukutsu-rs"
        try:
            states = []
            for v, ref in zip(inputs, refs, strict=True):
                lines = run.run(v).splitlines(True)
                assert (
                    "".join(x for x in lines if not x.startswith("BULLET_STATE "))
                    == ref
                )
                states.append(
                    next(
                        int(x.split()[1])
                        for x in lines
                        if x.startswith("BULLET_STATE ")
                    )
                )
            yield states
        finally:
            run.exe = original
            os.environ.pop("BULLET_TEST", None)


def compare(inputs, start, sample, seeds):
    with bullet_engine(inputs, start, sample) as states:
        out = {}
        for seed in seeds:
            os.environ["BULLET_TEST"] = str(seed)
            out[seed] = [next(run.rows(run.run(v, False)))[1:3] for v in inputs]
        return states, out


if __name__ == "__main__":
    inputs = [shot((0, 10100, n, 4)) for n in range(5)]
    states, out = compare(inputs, 10090, 10720, range(199001, 199065))
    print(states)
    print([Counter(x[i][0] for x in out.values()) for i in range(5)])
    print(
        [sum(x[i] == [91, 6488] for x in out.values()) for i in range(5)],
        sum([91, 6488] in x for x in out.values()),
    )
    Path("phasebullet.json").write_text(
        json.dumps({"states": states, "trials": out}) + "\n"
    )
