import json
from pathlib import Path
from tempfile import TemporaryDirectory

from salvosave import save, start
from xpfield import run, trace


def drops(events):
    groups = []
    for i, n, k, x, y, amount, action, counter in events:
        if i < 14200 or k != 86:
            continue
        if not groups or groups[-1][0] != n or groups[-1][-3] != i - 1:
            groups.append([n, amount, i, x, y, i, x, y])
        groups[-1][-3:] = [i, x, y]
    return groups


if __name__ == "__main__":
    with TemporaryDirectory(dir=".local") as tmp:
        folder = Path(tmp).resolve()
        a = drops(trace(folder, start))
        v = save((14242, 0))
        original = run.run(v)
        old = run.exe
        run.exe = folder / "engine/target/release/doukutsu-rs"
        try:
            chunks = run.run(v).split("~")
        finally:
            run.exe = old
        assert "".join(chunks[::2]) == original
        b = drops([list(map(int, x[2:].split())) for x in chunks[1::2]])
        print(len(a), len(b), a[:3], b[:3])
        Path("salvodrop.json").write_text(json.dumps([a, b]) + "\n")
