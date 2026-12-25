import json
import subprocess
import sys
from itertools import groupby
from pathlib import Path

from run import encode, rows


def story_spans(trace):
    # Hell1〜3とHell42でSKJ0020〜0026を持つイベントだけを対象にする。
    spans = []
    for _, group in groupby(trace, key=lambda r: r[2]):
        block = list(group)
        first = block[0]
        if first[1] not in (80, 81, 82, 85):
            continue
        for event in (900,) if first[1] == 85 else (900, 901):
            if first[-1].startswith(f"Running({event}, 0)") and any(
                r[-1].startswith(f"Msg({event},") for r in block
            ):
                spans.append((first[0], block[-1][0]))
    return spans


def cut(file):
    movie = Path(".local", file + ".mp4")
    trace = list(rows(movie.with_suffix(".movie.trace").read_text()))
    keys = encode(Path(file).read_text())
    assert len(keys) == 2 * trace[-1][0]
    spans = story_spans(trace)
    out = movie.with_suffix(".repeat.mp4")
    remove = "+".join(f"between(n,{a},{b - 1})" for a, b in spans) or "0"
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-i",
            movie,
            "-vf",
            f"select='not({remove})',setpts=N/(50*TB)",
            "-an",
            "-c:v",
            "libx264",
            "-preset",
            "veryfast",
            "-crf",
            "16",
            "-pix_fmt",
            "yuv420p",
            "-movflags",
            "+faststart",
            out,
        ],
        check=True,
    )
    (stream,) = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", out]
        )
    )["streams"]
    frames = trace[-1][0] - sum(b - a for a, b in spans)
    assert (
        stream["codec_type"] == "video"
        and stream["avg_frame_rate"] == "50/1"
        and int(stream["nb_frames"]) == frames
    )
    print(out, frames, spans, flush=True)


if __name__ == "__main__":
    cut(sys.argv[1])
