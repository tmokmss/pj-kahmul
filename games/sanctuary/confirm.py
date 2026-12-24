import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def validate(file, realtime):
    output = Path(file).with_suffix(".json")
    args = [sys.executable, "verify.py", file]
    if realtime:
        args.append("realtime")
        output = output.with_name(output.stem + "-normal.json")
    result = subprocess.check_output(args)
    record = json.loads(result)
    if output.exists():
        assert json.loads(output.read_text())["trace_sha256"] == record["trace_sha256"]
    else:
        output.write_bytes(result)
    return record


if __name__ == "__main__":
    file = sys.argv[1]
    fast = validate(file, False)
    print(fast["ticks"], fast["runs"], flush=True)
    with ThreadPoolExecutor(2) as pool:
        normal = pool.submit(validate, file, True)
        if not Path(".local", file + ".mp4").exists():
            subprocess.run([sys.executable, "movie.py", file], check=True)
        assert normal.result()["trace_sha256"] == fast["trace_sha256"]
    assert (
        Path(".local", file + ".movie.trace").read_bytes()
        == Path(".local", file + "True.trace").read_bytes()
    )
    print("OK", file, fast["ticks"])
