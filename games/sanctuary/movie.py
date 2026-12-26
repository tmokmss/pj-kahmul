from dialogue import cut
from run import Path, encode, exe, os, root, subprocess, sys
from verify import inspect, profile_path, replay_seed, story_input, verify

env = dict(
    os.environ,
    CAVESTORY_DATA_DIR=str(root.parent),
    SDL_VIDEODRIVER="dummy",
    SDL_RENDER_DRIVER="software",
    SDL_AUDIODRIVER="dummy",
    FAST="1",
    TRACE="1",
)
cmd = [
    str(exe).replace("/engine/", "/movie/"),
    "--window-width",
    "640",
    "--window-height",
    "480",
]


def record(file):
    import tempfile

    if b"Recording with NullAudio" not in Path(cmd[0]).read_bytes():
        raise SystemExit("Run sh movie-setup.sh to rebuild the silent recorder")
    keys = encode(Path(file).read_text())
    with tempfile.TemporaryDirectory(dir=".local") as tmp:
        p = Path(tmp).resolve()
        (p / "data").symlink_to(root.parent)
        (p / "user").mkdir()
        import shutil

        shutil.copy(profile_path(file), p / "user" / "Profile.dat")
        env.update(CAVESTORY_DATA_DIR=str(p / "data"), SEED=str(replay_seed(file)))
        pipe = p / "pipe"
        os.mkfifo(pipe)
        env["MOVIE"] = str(pipe)
        with (
            open(".local/" + file + ".movieerr", "wb") as err,
            open(".local/" + file + ".movie.trace", "wb") as dest,
        ):
            enc = subprocess.Popen(
                [
                    "ffmpeg",
                    "-loglevel",
                    "error",
                    "-y",
                    "-f",
                    "rawvideo",
                    "-pixel_format",
                    "rgb24",
                    "-video_size",
                    "640x480",
                    "-framerate",
                    "50",
                    "-i",
                    str(pipe),
                    "-vf",
                    "trim=start_frame=3,setpts=PTS-STARTPTS",
                    "-c:v",
                    "libx264",
                    "-preset",
                    "veryfast",
                    "-crf",
                    "17",
                    "-pix_fmt",
                    "yuv420p",
                    "-an",
                    ".local/" + file + ".mp4",
                ]
            )
            keep = os.open(pipe, os.O_RDWR)
            try:
                subprocess.run(
                    cmd,
                    input=keys,
                    cwd=root.parents[1],
                    env=env,
                    stderr=err,
                    stdout=dest,
                    timeout=480,
                    check=True,
                )
            finally:
                os.close(keep)
                assert enc.wait(timeout=12) == 0
    return keys, Path(".local/" + file + ".movie.trace").read_text()


if __name__ == "__main__":
    file = sys.argv[1]
    keys, out = record(file)
    assert (
        inspect(out, keys, 52 if story_input(file) else 36)["trace_sha256"]
        == verify(file, True)["trace_sha256"]
    )
    print(file, len(keys) // 2, "updates match")
    cut(file)
