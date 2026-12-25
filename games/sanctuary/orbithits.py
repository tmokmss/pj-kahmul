import json
import shutil
import subprocess
import tempfile
from collections import Counter
from contextlib import contextmanager
from pathlib import Path

import run
from orbitedge import place


def measure(keys):
    trace = run.run(keys)
    seen = Counter()
    for line in trace.splitlines():
        if line.startswith("HIT "):
            _, tick, part, kind, dmg = line.split()
            if 6839 <= int(tick) < 6868:
                seen[int(part), int(kind)] += int(dmg)
    clean = "".join(x for x in trace.splitlines(True) if not x.startswith("HIT "))
    return clean, sorted([i, k, d] for (i, k), d in seen.items())


@contextmanager
def observation_engine():
    with tempfile.TemporaryDirectory(dir=".local") as tmp:
        folder = Path(tmp).resolve() / "engine"
        shutil.copytree(
            ".local/engine", folder, ignore=shutil.ignore_patterns(".git", "target")
        )
        src = folder / "src/scene/game_scene.rs"
        code = src.read_text()
        point = "let shock = npc.shock;"
        assert code.count(point) == 1
        src.write_text(
            code.replace(
                point,
                point
                + '\n                    println!("HIT {} {} {} {}", self.nikumaru.tick, i, bullet.btype, bullet.damage);',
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
        yield folder / "target/release/doukutsu-rs"


if __name__ == "__main__":
    result = []
    with observation_engine() as observer:
        original = run.exe
        for left in (0, 1, 2):
            keys = place((11179, 11200, 11251, 11229, 37, left))
            expected = run.run(keys)
            run.exe = observer
            try:
                actual, hits = measure(keys)
            finally:
                run.exe = original
            assert actual == expected
            end = next(r for r in run.rows(actual) if r[1] == 91)
            result.append((left, end[2], hits))
            print(result[-1])
    Path("orbithits.json").write_text(json.dumps(result) + "\n")
