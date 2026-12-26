import os
import shutil
import subprocess
import tempfile

import run
from eyeclimb import Path, ThreadPoolExecutor, fast, json, paths, rows


def measure(v):
    a = list(rows(run.run(v)))
    phase = next((p for p in a if p[1] == 87 and p[16] == 222), None)
    ammo = (
        next((r[14] for r in reversed(a[: phase[0]]) if r[11] == 10), None)
        if phase
        else None
    )
    return [
        a[-1][:8],
        phase[2] - 1 if phase else None,
        ammo,
        next((p[2] for p in a if p[1] == 87 and p[16] == 400), None),
    ]


def full(seed):
    return [seed, next(rows(run.run(paths[4645], False, seed=seed)))[:8]]


if __name__ == "__main__":
    result = {}
    with ThreadPoolExecutor(5) as pool:
        result["full"] = list(pool.map(full, range(388001, 388065)))
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp) / "engine"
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
                """if self.stage_id==87 {
            if let Ok(seed)=std::env::var("ROOM87_SEED") {
                state.game_rng=crate::util::rng::XorShift::new(seed.parse().unwrap());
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
        old = run.exe
        assert "ROOM87_SEED" not in os.environ
        variants = [fast, paths[4645]]
        expected = [run.run(v) for v in variants]
        result["room"] = []
        try:
            run.exe = folder / "target/release/doukutsu-rs"
            assert [run.run(v) for v in variants] == expected
            result["control"] = [measure(v) for v in variants]
            for s in range(389001, 389065):
                os.environ["ROOM87_SEED"] = str(s)
                result["room"].append([s, *[measure(v) for v in variants]])
        finally:
            os.environ.pop("ROOM87_SEED", None)
            run.exe = old
    Path("eyeroom.json").write_text(json.dumps(result) + "\n")
    print(result["control"])
