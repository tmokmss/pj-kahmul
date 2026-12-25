import json
import subprocess
import sys
from itertools import groupby
from pathlib import Path

from run import encode, rows


def cut(file):
    movie = Path(".local", file + ".mp4")
    trace = list(rows(movie.with_suffix(".movie.trace").read_text()))
    keys = encode(Path(file).read_text())
    assert len(keys) == 2 * trace[-1][0]
    spans = []
    for tick, group in groupby(trace, key=lambda r: r[2]):
        block = list(group)
        msg = next(
            (
                r
                for r in block
                if r[-1].startswith(("Msg(", "WaitInput(", "WaitConfirmation("))
            ),
            None,
        )
        if msg is None:
            continue
        # 画像は更新後、トレースは入力前。入口の移動は計時開始前にも残す。
        start = msg[0] - 1 if tick == 0 else block[0][0]
        if start > 0 and keys[2 * (start - 1)] & 32:
            start -= 1
        end = block[-1][0]
        if start < end:
            spans.append((start, end))
    out = movie.with_suffix(".short.mp4")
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
