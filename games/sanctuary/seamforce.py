import json
import random
import shutil
import subprocess
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

import run
from run import Path, encode, rows

src = encode(Path("hilltight.txt").read_text())
before = """let before_push = (self.player1.x, self.player1.y);
            """
after = """if self.stage_id == 82 && self.player1.x > 2300*512 {
                let p=&self.player1;
                for n in self.npc_list.iter_alive(&self.npc_token) {
                    if n.event_num==302 {
                        println!("BAND {} {} {} {} {} {} {} {}", before_push.0,before_push.1,p.x,p.y,n.x,n.y,n.hit_bounds.right,n.hit_bounds.top);
                    } else if (n.npc_flags.solid_soft() || n.npc_flags.solid_hard()) && n.x>2200*512 {
                        println!("SOLID {} {} {}",n.npc_type,n.x,n.y);
                    }
                }
            }
            """


def test(c):
    side, s = c
    log = run.run(src[: 2 * 3403] + encode(s), False)
    band = []
    solids = set()
    for line in log.splitlines():
        if line.startswith("SOLID "):
            solids.add(int(line.split()[1]))
        if line.startswith("BAND "):
            a, b, x, y, u, v, w, h = map(int, line.split()[1:])
            if abs(y - v) <= 24 * 512:
                band.append((abs(x - u), abs(x - a), abs(y - b), u, v, w, h))
    r = next(rows(log))
    return (
        side,
        r[3] < 500 * 512,
        sorted(solids),
        min(band, default=None),
        max((x[1] + x[2] for x in band), default=0),
        s,
    )


def main():
    ref = run.run(src)
    with tempfile.TemporaryDirectory(dir=".local") as temp:
        folder = Path(temp).resolve() / "engine"
        shutil.copytree(
            ".local/engine", folder, ignore=shutil.ignore_patterns(".git", "target")
        )
        file = folder / "src/scene/game_scene.rs"
        code = file.read_text()
        for pos, addition in [
            ("self.player1.tick_npc_collisions(", before),
            ("self.player2.tick_npc_collisions(", after),
        ]:
            assert code.count(pos) == 1
            code = code.replace(pos, addition + pos)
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
        old = run.exe
        run.exe = folder / "target/release/doukutsu-rs"
        try:
            log = run.run(src)
            assert (
                "".join(
                    x
                    for x in log.splitlines(True)
                    if not x.startswith(("BAND ", "SOLID "))
                )
                == ref
            )
            print(
                next(x for x in log.splitlines() if x.startswith("BAND ")), flush=True
            )
            g = random.Random(918)
            cases = []
            for side, back in [("r", "l"), ("l", "r")]:
                for _ in range(480):
                    s = f"{side}{g.randint(29, 66)} {back}{g.randint(1, 20)} "
                    s += " ".join(
                        g.choice(
                            [
                                back,
                                back + "j",
                                back + "uj",
                                back + "dj",
                                "uj",
                                "dj",
                                side + "j",
                                back + "f",
                                ".",
                                back + "ji . e " + back + "j",
                            ]
                        )
                        + str(g.randint(1, 18))
                        for _ in range(14)
                    )
                    cases.append((side, s))
            with ThreadPoolExecutor(6) as pool:
                out = list(pool.map(test, cases))
            for side in ["l", "r"]:
                a = [v for v in out if v[0] == side]
                valid = [v for v in a if v[3]]
                print(
                    side,
                    len(valid),
                    sum(v[1] for v in a),
                    Counter(tuple(v[2]) for v in a),
                    min((v[3] for v in valid), default=None),
                    max(v[4] for v in a),
                )
            Path("seamforce.json").write_text(json.dumps(out) + "\n")
        finally:
            run.exe = old


if __name__ == "__main__":
    main()
