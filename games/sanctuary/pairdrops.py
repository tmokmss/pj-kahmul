from tempfile import TemporaryDirectory

import run as engine
from pairfinishcheck import Path, capsule, finish, json, pair, rows, run
from xpfield import trace


def drops(keys, events):
    a = list(rows(run(keys)))
    result = {}
    for i, n, k, x, y, amt, act, count in events:
        if k != 1 or not 745 <= i <= 1490:
            continue
        if i < 1350 and n != 259:
            continue
        p = a[i]
        rec = result.setdefault(n, [])
        if not rec or rec[-1][-1][0] + 1 != i:
            rec.append([])
        rec[-1].append([i, p[2], x, y, p[3], p[4], amt])
    return result


if __name__ == "__main__":
    cases = [finish[:3088], capsule((0, 0))[:3084], pair[:3084]]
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
    Path("pairdrops.json").write_text(json.dumps(out) + "\n")
    for case in out:
        print([(n, g[0][:4], g[-1][:2]) for n, v in case.items() for g in v])
