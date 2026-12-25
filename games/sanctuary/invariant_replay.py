import json
import time
from pathlib import Path

from invariant_heart import keys
from invariant_menu import replay
from select_run import compact


def verify(target, seed, decision):
    start = time.monotonic()
    first, digest = replay(target, seed)
    hit = next(r[0] for r in first if r[25].startswith("Running(40, 0)"))
    assert first[hit][7] > 0 and first[-1][25].startswith("WaitConfirmation(40,")
    details = {
        "seed": seed,
        "death": hit,
        "sha256": [digest],
        "observations": [
            r[:15] + [r[25].split(" |")[0]]
            for r in first
            if r[0] in (hit - 1, hit, hit + 1, len(first) - 1)
            or r[25].startswith(("Msg(40,", "WaitConfirmation(40,"))
            and not first[r[0] - 1][25].startswith(("Msg(40,", "WaitConfirmation(40,"))
        ],
    }
    for fast in (True, True, False):
        trial, digest = replay(target, seed, fast)
        assert first == trial
        details["sha256"].append(digest)
    details["seconds"] = round(time.monotonic() - start, 2)
    Path(decision).write_text(json.dumps(details, indent=2) + "\n")


if __name__ == "__main__":
    Path("invariant_death.txt").write_text(compact(keys))
    verify(keys, 881876, "invariant_replay.json")
    if Path("invariant_fixed.txt").exists():
        from run import encode

        verify(
            encode(Path("invariant_fixed.txt").read_text()),
            12345,
            "invariant_fixed_replay.json",
        )
