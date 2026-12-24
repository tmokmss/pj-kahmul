import struct
import sys

from data import root


def build(case):
    b = bytearray(1540)
    struct.pack_into(
        "<8s5I4H5I",
        b,
        0,
        b"Do041220",
        79,
        0,
        11 * 8192,
        8 * 8192,
        0,
        50,
        0,
        50,
        0,
        0,
        0,
        36,
        0,
        0,
    )
    weapons = [(13, 0), (9, 0), (10, 10)]
    if case in "FG":
        weapons = [(1, 0), (12, 0), (10, 10)]
    if case == "E":
        weapons = [(12, 0), (13, 0), (10, 10)]
    if case == "G":
        weapons[-1] = (10, 30)
    for i, (w, a) in enumerate(weapons):
        struct.pack_into("<5I", b, 56 + i * 20, w, 1, 0, a, a)
    struct.pack_into("<4I", b, 216, 22, 23, 19, 15 if case != "A" else 0)
    b[536:540] = b"FLAG"
    flags = [201, 202, 743, 1644]
    if case in "CEFG":
        flags += [
            1273,
            1341,
            1390,
            1391,
            1392,
            101,
            102,
            220,
            270,
            271,
            304,
            412,
            540,
            642,
            1040,
            1043,
        ]
    if case in "FG":
        flags.append(721)
    if case == "G":
        flags.extend([200, 218, 550, 766, 880, 920])
    for f in flags:
        b[540 + f // 8] |= 1 << (f % 8)
    return b


if __name__ == "__main__":
    if sys.argv[1:] not in (["A"], ["B"], ["C"], ["E"], ["F"], ["G"]):
        raise SystemExit("python3 profile.py A|B|C|E|F|G")
    u = root.parents[1] / "user"
    u.mkdir(exist_ok=True)
    (u / "Profile.dat").write_bytes(build(sys.argv[1]))
