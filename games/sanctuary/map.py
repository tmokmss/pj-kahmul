import struct
import sys

from data import root


def show(n):
    b = (root / (n + ".pxm")).read_bytes()
    name = (root.parent.parent / "Doukutsu.exe").read_bytes()
    i = name.find(n.encode() + b"\0", 600000)
    p = name[i - 32 : i].split(b"\0")[0].decode()
    a = (root / (p + ".pxa")).read_bytes()
    w, h = struct.unpack("<HH", b[4:8])
    print(n, p, w, h, {a[x] for x in b[8 : 8 + w * h]})
    for y in range(h):
        print(
            f"{y:2d}",
            "".join(
                {
                    0: " ",
                    1: " ",
                    2: " ",
                    3: " ",
                    4: " ",
                    5: " ",
                    7: " ",
                    0x41: "#",
                    0x43: "X",
                    0x42: "*",
                    0x44: "%",
                    0x40: " ",
                }.get(a[x], hex(a[x])[-1])
                for x in b[8 + y * w : 8 + (y + 1) * w]
            ),
        )


for n in sys.argv[1:]:
    show(n)
