import re
import struct
from profile import build as profile
from tempfile import TemporaryDirectory

from firstgate import Path, Random, ThreadPoolExecutor, build, rows, run, src
from run import root


def test(c):
    b = build((*c, 12))
    r = next(rows(run(b[:7500], False, base=folder)))
    m = re.search(r"\|322,1648,56,(\d+),(\d+)", r[-1])
    if m and r[7]:
        return -int(m[2]), int(m[1]), -r[7], r[11], c


if __name__ == "__main__":
    with TemporaryDirectory(dir=".local") as tmp:
        p = Path(tmp).resolve()
        folder = p / "data"
        folder.symlink_to(root.parent)
        (p / "user").mkdir()
        data = profile("G")
        struct.pack_into("<I", data, 76, 9)
        (p / "user/Profile.dat").write_bytes(data)
        for d in (None, folder):
            print(next(rows(run(src[:6746], False, base=d)))[:15], flush=True)
        g = Random(73)
        cases = [
            (
                g.randint(3670, 3710),
                g.randint(1, 12),
                g.randint(10, 55),
                g.randint(1, 10),
                g.randint(3660, 3715),
            )
            for _ in range(1000)
        ]
        with ThreadPoolExecutor(6) as pool:
            out = sorted(filter(None, pool.map(test, cases)))
        print(len(out), sum(z[0] == -2 for z in out), out[:3])
        Path(".local/bladegate").write_text(repr(out))
