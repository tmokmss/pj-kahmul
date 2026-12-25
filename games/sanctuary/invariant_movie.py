import json
import subprocess
from pathlib import Path

from movie import env, record
from run import encode, rows, run

for name, seed in [
    ("invariant_death", 881876),
    ("invariant_jump", 881876),
    ("invariant_menu", 12345),
    ("invariant_control", 12345),
]:
    env["SEED"] = str(seed)
    trace = Path(".local", name + ".txt.movie.trace")
    if trace.exists() and Path(".local", name + ".txt.mp4").exists():
        keys, out = encode(Path(name + ".txt").read_text()), trace.read_text()
    else:
        keys, out = record(name + ".txt")
    assert out == run(keys, seed=seed)
    video = Path(".local", name + ".txt.mp4")
    (stream,) = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", video]
        )
    )["streams"]
    assert (
        stream["codec_type"] == "video"
        and stream["avg_frame_rate"] == "50/1"
        and int(stream["nb_frames"]) == len(keys) // 2
    )
    print(name, len(keys) // 2, list(rows(out))[-1][:10], flush=True)
