import json
import os
import shutil
import subprocess
import tempfile
from collections import Counter

import run
from reservewarm import warm
from run import Path, encode


def main():
    output = {}
    old = encode(Path("reservelast.txt").read_text())
    new = encode(Path("stockfinish.txt").read_text())
    inputs = {"old": old, "new": new, **{str(n): warm((3, 5, 1, n)) for n in range(5)}}
    assert "ROOM87_SEED" not in os.environ
    refs = {k: run.run(v) for k, v in inputs.items()}
    with tempfile.TemporaryDirectory(dir=".local") as temp:
        folder = Path(temp).resolve() / "engine"
        shutil.copytree(
            ".local/engine", folder, ignore=shutil.ignore_patterns(".git", "target")
        )
        file = folder / "src/scene/game_scene.rs"
        code = file.read_text()
        weapon = folder / "src/game/weapon/mod.rs"
        text = weapon.read_text()
        assert text.count("    refire_timer: u16,") == 1
        weapon.write_text(
            text.replace("    refire_timer: u16,", "    pub(crate) refire_timer: u16,")
        )
        pos = "let i=INDEX.fetch_add(1,Ordering::Relaxed);"
        assert code.count(pos) == 1
        code = code.replace(
            pos,
            pos
            + """
        if matches!(i,1039..=1045|1694|3403|3798..=3810|5068) {
            let w=(0..self.inventory_player1.get_weapon_count()).filter_map(|j|self.inventory_player1.get_weapon(j)).find(|w|w.wtype as u8==12).unwrap();
            println!("PROJECTILE {} {} {}",i,w.refire_timer,self.bullet_manager.seeder.dump_state());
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
                    int(x.split()[1]): list(map(int, x.split()[2:]))
                    for x in log.splitlines()
                    if x.startswith("PROJECTILE ")
                }
                print(name, output[name][1045], output[name][5068], flush=True)
            trials = []
            for seed in range(178001, 178065):
                os.environ["ROOM87_SEED"] = str(seed)
                trials.append(
                    [seed, *[next(run.rows(run.run(b, False)))[:8] for b in (old, new)]]
                )
            print(Counter((a[1], b[1]) for _, a, b in trials))
            output["room"] = trials
        finally:
            run.exe = original
            os.environ.pop("ROOM87_SEED", None)
    Path("stockroom.json").write_text(json.dumps(output) + "\n")


if __name__ == "__main__":
    main()
