import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import run

if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir=".local") as tmp:
        folder = Path(tmp).resolve() / "engine"
        shutil.copytree(
            ".local/engine", folder, ignore=shutil.ignore_patterns(".git", "target")
        )
        p = folder / "src/scene/game_scene.rs"
        s = p.read_text()
        k = "let i=INDEX.fetch_add(1,Ordering::Relaxed);"
        assert s.count(k) == 1
        p.write_text(
            s.replace(
                k,
                k
                + """
        if i == 0 {
            for id in 20..=26 { state.set_skip_flag(id, true); }
        }
""",
            )
        )
        subprocess.run(
            [
                Path.home() / ".cargo/bin/cargo",
                "build",
                "--locked",
                "--offline",
                "--release",
                "--no-default-features",
                "--features",
                "exe,ogg-playback",
            ],
            cwd=folder,
            check=True,
        )
        run.exe = folder / "target/release/doukutsu-rs"
        file = sys.argv[1] if len(sys.argv) > 1 else "gatefour.txt"
        keys = run.encode(Path(file).read_text())
        original = list(run.rows(Path(".local", file + ".movie.trace").read_text()))
        spans = []
        for i, r in enumerate(original):
            if r[1] in (80, 81, 82, 85) and r[-1].startswith(
                ("Running(900, 0)", "Running(901, 0)")
            ):
                end = next(z[0] for z in original[i + 1 :] if z[2] > r[2]) - 1
                if end > i:
                    spans.append((i, end))
        assert len(spans) == 7
        for release in (False, True):
            v = bytearray(keys)
            if release:
                v[2 * (spans[5][0] - 1)] &= ~64
            for start, end in reversed(spans):
                del v[2 * start : 2 * end]
            log = run.run(v)
            a = list(run.rows(log))
            print(spans, release, a[-1][:8], flush=True)
            d = 0
            for start, end in spans:
                d += end - start
                if end + 1 - d >= len(a):
                    break
                print(start, a[end + 1 - d][:9], original[end + 1][:9], flush=True)
            if a[-1][1] == 91:
                from select_run import compact

                assert a[-1][2] == original[-1][2]
                assert not any(
                    r[1] in (80, 81, 82, 85)
                    and r[-1].startswith(("Msg(900,", "Msg(901,"))
                    for r in a
                )
                Path(".local", file + ".repeat-input.txt").write_text(compact(v))
                Path(".local", file + ".repeat.trace").write_text(log)
                break
        else:
            raise RuntimeError("Replay did not reach the ending")
