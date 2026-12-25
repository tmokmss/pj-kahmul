import json
import shutil
import subprocess
import tempfile
from pathlib import Path

import run
from speedplatform import flight


def main():
    inputs = [flight((10480, 20, "r")), flight((10440, 12, "l"))]
    logs = [run.run(v) for v in inputs]
    with tempfile.TemporaryDirectory(dir=".local") as temp:
        folder = Path(temp).resolve() / "engine"
        shutil.copytree(
            ".local/engine", folder, ignore=shutil.ignore_patterns(".git", "target")
        )
        f = folder / "src/game/player/player_hit.rs"
        s = f.read_text()
        old = "let flags: Flag;"
        assert s.count(old) == 1
        s = s.replace(old, old + "\n        let before=self.x;")
        old = "if !npc.cond.drs_boss() && flags.0 != 0 {"
        assert s.count(old) == 1
        s = s.replace(
            old,
            """if (self.x-before).abs()>1535 {
            println!("CONTACT {} {} {} {} {} {} {} {} {}",npc.npc_type,npc.x,npc.y,npc.vel_x,before,self.x,self.y,self.vel_x,flags.0);
        }
        """
            + old,
        )
        f.write_text(s)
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
        try:
            run.exe = folder / "target/release/doukutsu-rs"
            out = []
            for v, ref in zip(inputs, logs):
                lines = run.run(v).splitlines(True)
                assert "".join(l for l in lines if not l.startswith("CONTACT ")) == ref
                for l in lines:
                    if l.startswith("@ "):
                        i = int(l.split()[1])
                    if l.startswith("CONTACT ") and i > 10440:
                        out.append([i, *map(int, l.split()[1:])])
            print(out)
            Path("speedcontact.json").write_text(json.dumps(out) + "\n")
        finally:
            run.exe = original


if __name__ == "__main__":
    main()
