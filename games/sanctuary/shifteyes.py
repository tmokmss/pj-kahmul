from firstpass import advance
from shiftalign import align

if __name__ == "__main__":
    beam = [
        bytes(align((i, t, 0))[: 2 * 10615])
        for i in (1, 2, 3, 4, 5, 6, 7)
        for t in (10538, 10563)
    ]
    advance(6000, 140, 728, False, beam, 18, 18, 18, "shifteyes", 10)
