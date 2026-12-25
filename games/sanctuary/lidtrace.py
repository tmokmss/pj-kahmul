import json
import shutil
import subprocess
import tempfile
from collections import Counter
from pathlib import Path

import run
from lidcheck import best, old
from lidpress import attack


def trace(v, folder):
    ref = run.run(v)
    original = run.exe
    try:
        run.exe = folder / "target/release/doukutsu-rs"
        lines = run.run(v).splitlines(True)
    finally:
        run.exe = original
    assert "".join(l for l in lines if not l.startswith("OBS ")) == ref
    a = list(run.rows(ref))
    events = []
    for line in lines:
        if line.startswith("@ "):
            i = int(line.split()[1])
        if line.startswith("OBS ") and (6000 <= i <= 6300 or i >= 10600):
            p = a[i]
            events.append(
                [i, p[2], p[7], p[9], p[15], line.split()[1], int(line.split()[2])]
            )
    return events


def main():
    with tempfile.TemporaryDirectory(dir=".local") as temp:
        folder = Path(temp).resolve() / "engine"
        shutil.copytree(
            ".local/engine", folder, ignore=shutil.ignore_patterns(".git", "target")
        )
        for name, old_line, log in [
            (
                "player/mod.rs",
                "self.shock_counter = 0;",
                'if self.shock_counter>0 { println!("OBS clear {}",self.shock_counter); }',
            ),
            (
                "weapon/super_missile_launcher.rs",
                "match player.direction {",
                'println!("OBS missile {}",self.ammo);',
            ),
            (
                "weapon/bullet.rs",
                "let mut bullet = Bullet::new(x, y, btype, owner, direction, constants);",
                'println!("OBS shot {}",btype);',
            ),
        ]:
            p = folder / "src/game" / name
            s = p.read_text()
            assert s.count(old_line) == 1
            p.write_text(s.replace(old_line, log + "\n" + old_line))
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
        data = {
            k: trace(v, folder)
            for k, v in [
                ("old", old),
                ("best", best),
                ("contact", attack((6078, 12, 2))),
            ]
        }
        for k, events in data.items():
            print(
                k,
                [
                    Counter((r[-2], r[-1]) for r in events if lo <= r[1] < hi)
                    for lo, hi in [(3767, 3919), (6336, 6378)]
                ],
            )
        Path("lidtrace.json").write_text(json.dumps(data) + "\n")


if __name__ == "__main__":
    main()
