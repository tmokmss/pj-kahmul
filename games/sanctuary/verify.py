import hashlib
import itertools
import json
import shutil
import sys
import tempfile
import time

from run import Path, encode, root, rows, run


def replay_seed(file):
    return 329030 if Path(file).stem == "flareup" else 12345


def story_input(file):
    return Path(file).stem in (
        "story5998",
        "story5941",
        "story5939",
        "story5938",
        "story5918",
        "story5910",
    )


def profile_path(file):
    if story_input(file):
        from storysave import generate

        saved = Path(".local/story/door.dat")
        assert saved.read_bytes()[:1540] == generate()[0]
        return saved
    return root.parents[1] / "user/Profile.dat"


def inspect(out, keys, equipment=36):
    a = list(rows(out))
    assert len(a) == len(keys) // 2 + 1 and all(
        r[0] == i and r[7] > 0 for i, r in enumerate(a)
    )
    stages = [r[1] for i, r in enumerate(a) if not i or a[i - 1][1] != r[1]]
    assert stages == [79, 80, 81, 82, 85, 88, 87, 91]
    assert a[0][2] == 0 and a[0][21] == equipment
    assert any(r[1] == 79 and "WaitFade(110," in r[-1] for r in a)
    assert any(r[1] == 80 and "Running(93," in r[-1] for r in a)
    enabled = next(r[0] for r in a if r[21] & 256)
    assert a[enabled][1] == 80 and "Msg(95," in a[enabled][-1]
    assert all(r[21] & 256 for r in a[enabled:])
    assert all(y[2] - x[2] in (0, 1) for x, y in itertools.pairwise(a))
    assert out.count("SAVE ") == 1
    score = int(out.split("SAVE ")[1].splitlines()[0])
    end = next(r[0] for r in a if r[1] == 91)
    assert score == a[end - 1][2] == a[end][2] and score > 0
    assert a[end - 1][1] == 87 and "WaitTicks(1001," in a[end - 1][-1]
    events = [
        ("entry", lambda r: r[1] == 80),
        ("start", lambda r: r[2] == 1),
        ("hell2", lambda r: r[1] == 81),
        ("hell3", lambda r: r[1] == 82),
        ("heavy_press", lambda r: r[1] == 82 and r[16] == 101),
        ("press_defeated", lambda r: r[1] == 82 and r[15] == 0 and r[16] == 501),
        ("hell42", lambda r: r[1] == 85),
        ("passage", lambda r: r[1] == 88),
        ("ballos", lambda r: r[1] == 87 and not r[24]),
        (
            "form1_defeated",
            lambda r: "WaitTicks(900," in r[-1] and ",0,1001" in r[-1] and r[1] == 87,
        ),
        ("form2_defeated", lambda r: r[1] == 87 and r[24] and r[16] in (221, 222)),
        ("eyes", lambda r: r[16] == 311 and r[1] == 87),
        ("eyes_defeated", lambda r: r[16] == 400 and r[1] == 87),
        ("final", lambda r: r[16] == 421 and r[1] == 87 and r[15] > 0),
        ("defeated", lambda r: r[16] == 1001 and r[15] == 0 and r[1] == 87 and r[24]),
        ("saved", lambda r: r[1] == 91),
    ]
    pos = 0
    splits = {}
    for name, pred in events:
        while not pred(a[pos]):
            pos += 1
        splits[name] = [pos, a[pos][2], a[pos][7]]
    return {
        "ticks": score,
        "seconds": score / 50,
        "passed": score <= 5999,
        "updates": end,
        "from_entry": end - splits["entry"][0],
        "input_sha256": hashlib.sha256(keys).hexdigest(),
        "trace_sha256": hashlib.sha256(out.encode()).hexdigest(),
        "splits": splits,
    }


def verify(file, fast):
    keys = encode(Path(file).read_text())
    with tempfile.TemporaryDirectory(dir=".local") as tmp:
        p = Path(tmp).resolve()
        (p / "data").symlink_to(root.parent)
        u = p / "user"
        u.mkdir()
        shutil.copy(profile_path(file), u / "Profile.dat")
        start = time.monotonic()
        out = run(keys, fast=fast, base=p / "data", seed=replay_seed(file))
        elapsed = time.monotonic() - start
        if not (u / "290.rec").exists():
            Path(".local", file + str(fast) + ".unsaved.trace").write_text(out)
        rec = (u / "290.rec").read_bytes()
        scores = [
            int.from_bytes(
                bytes(
                    (rec[i * 4 + j] - (rec[16 + i] if j < 3 else rec[16 + i] // 2))
                    % 256
                    for j in range(4)
                ),
                "little",
            )
            for i in range(4)
        ]
    info = inspect(out, keys, 52 if story_input(file) else 36)
    assert scores == [info["ticks"]] * 4
    Path(".local/" + file + str(fast) + ".trace").write_text(out)
    return info | {"wall_seconds": round(elapsed, 4), "rec": scores}


if __name__ == "__main__":
    file = sys.argv[1]
    fast = len(sys.argv) == 2
    results = [verify(file, fast) for _ in range(3 if fast else 1)]
    assert len({r["trace_sha256"] for r in results}) == 1
    print(
        json.dumps(
            dict(
                file=file,
                fast=fast,
                **results[0],
                runs=[[r["ticks"], r["wall_seconds"]] for r in results],
            ),
            indent=2,
        )
    )
