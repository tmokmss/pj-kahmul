import json
import os
import shutil
import subprocess
import tempfile
from collections import Counter

import run
from keymap import keyboard
from run import Path, encode, rows


def devils(row):
    return [
        tuple(map(int, x.split(",")[1:3]))
        for x in row[-1].split(" |")
        if x.startswith("338,")
    ]


def avoid_shooting(a, b):
    before = devils(a[16954])
    if a[16955][16] != 312 or a[16955][7] != 19 or not before:
        return b
    for x, y in devils(a[16955]):
        u, v = min(before, key=lambda p: abs(p[0] - x) + abs(p[1] - y))
        if abs(x - u) > 2 or abs(y - v) > 5:
            continue
        for dt in range(1, 14):
            if abs(x + (x - u) * dt - 52) < 11 and abs(y - 180 + 3 * dt) < 20:
                w = bytearray(b)
                for j in range(16955, 16955 + dt):
                    w[2 * j] &= 127
                    w[2 * j + 1] &= 127
                assert keyboard(w) == w
                return bytes(w)
    return b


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
                    start = next(r for r in a if r[1] == 87)
                    phases = [
                        next((r[:19] for r in a if r[1] == 87 and r[16] == phase), None)
                        for phase in (203, 222, 311, 400, 421)
                    ]
                    trials.append([seed, start[19], a[-1][:8], hits, phases])
                assert len({z[1] for z in trials}) == 64
                result[name] = trials
                if name == "orderend":
                    adaptive = []
                    for seed in range(363001, 363065):
                        os.environ["ROOM87_SEED"] = str(seed)
                        a, hits = trace(b)
                        w = avoid_shooting(a, b) if len(a) > 16955 else b
                        c, h = trace(w) if w != b else (a, hits)
                        adaptive.append(
                            [
                                seed,
                                w != b,
                                [
                                    [
                                        t[16970][:17] if len(t) > 16970 else None,
                                        t[-1][:17],
                                        hit,
                                    ]
                                    for t, hit in [(a, hits), (c, h)]
                                ],
                            ]
                        )
                    result["adaptive"] = adaptive
                print(name, Counter(tuple(z[2][1:3]) for z in trials))
            finally:
                os.environ.pop("ROOM87_SEED", None)
                run.exe = original
    Path(output).write_text(json.dumps(result) + "\n")


if __name__ == "__main__":
    compare(("gazeend", "orderend"), 362001, "orderroom.json")
