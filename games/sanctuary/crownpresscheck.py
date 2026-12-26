import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from flarepass import trial
from flarewing import data

if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    jobs = [r for r in json.loads(Path("driftcarry.json").read_text()) if r[4][2]]
    with ThreadPoolExecutor(3) as pool:
        result = list(pool.map(lambda r: trial(r, data["search"][0])[0], jobs))
    assert result == data["trials"]
    print(len(result))
