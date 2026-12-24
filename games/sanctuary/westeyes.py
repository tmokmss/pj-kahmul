from firstpass import advance
from shiftalign import align

if __name__ == "__main__":
    beam = [
        bytes(align((i, t, 0))[: 2 * 10615])
        for i in (0, 8, 9)
        for t in (10530, 10547, 10563)
    ]
    advance(5600, 140, 746, False, beam, 16, 16, 20, "westeyes", 7)
