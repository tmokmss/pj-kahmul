import ctypes as c
import subprocess as sp
import sys
import time
from pathlib import Path

cg = c.CDLL("/System/Library/Frameworks/CoreGraphics.framework/CoreGraphics")
cf = c.CDLL("/System/Library/Frameworks/CoreFoundation.framework/CoreFoundation")
P = c.c_void_p
U = c.c_uint32


class Rect(c.Structure):
    _fields_ = [(k, c.c_double) for k in "xywh"]


def bind(lib, name, res, *args):
    f = getattr(lib, name)
    f.restype = res
    f.argtypes = args
    return f


shot = bind(cg, "CGWindowListCreateImage", P, Rect, U, U, U)
release = bind(cf, "CFRelease", None, P)
width = bind(cg, "CGImageGetWidth", c.c_size_t, P)
height = bind(cg, "CGImageGetHeight", c.c_size_t, P)
stride = bind(cg, "CGImageGetBytesPerRow", c.c_size_t, P)
provider = bind(cg, "CGImageGetDataProvider", P, P)
copy = bind(cg, "CGDataProviderCopyData", P, P)
address = bind(cf, "CFDataGetBytePtr", P, P)
rect = Rect.in_dll(cg, "CGRectNull")
window = int(sys.argv[1])


def grab():
    img = shot(rect, 8, window, 1 | 8)
    if not img:
        return None
    w, h, n = width(img), height(img), stride(img)
    data = copy(provider(img))
    pixels = c.string_at(address(data), n * h)
    release(data)
    release(img)
    return w, h, n, pixels


if __name__ == "__main__":
    w, h, n, pix = grab()
    print(w, h, n, flush=True)
    folder = Path(sys.argv[2])
    assert n == w * 4
    encoder = sp.Popen(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-y",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "bgra",
            "-s",
            f"{w}x{h}",
            "-r",
            "30",
            "-i",
            "-",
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
            str(folder / "external.mp4"),
        ],
        stdin=sp.PIPE,
    )
    start = time.monotonic()
    i = 0
    try:
        while time.monotonic() - start < 100 and not (folder / "stop").exists():
            frame = grab()
            if not frame or frame[:3] != (w, h, n):
                break
            while i <= int((time.monotonic() - start) * 30):
                encoder.stdin.write(frame[3])
                i += 1
            time.sleep(max(0, start + i / 30 - time.monotonic()))
    finally:
        encoder.stdin.close()
        assert encoder.wait() == 0
        print("frames", i)
