from tempfile import TemporaryDirectory

import run as engine
from lipdive import Path, json, run, winner
from lipgem import bases
from pairdrops import drops
from xpfield import trace

if __name__ == "__main__":
    cases = [v[:3088] for v in (winner, *bases)]
    with TemporaryDirectory(dir=".local") as tmp:
        folder = Path(tmp).resolve()
        events = trace(folder, cases[0])
        out = [drops(cases[0], events)]
        for keys in cases[1:]:
            old = engine.exe
            engine.exe = folder / "engine/target/release/doukutsu-rs"
            try:
                chunks = run(keys).split("~")
            finally:
                engine.exe = old
            assert "".join(chunks[::2]) == run(keys)
            out.append(
                drops(keys, [list(map(int, x[2:].split())) for x in chunks[1::2]])
            )
    Path("lipdrops.json").write_text(json.dumps(out) + "\n")
    for case in out:
        print([(n, g[0][:4], g[-1][:2]) for n, v in case.items() for g in v])
