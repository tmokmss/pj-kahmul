from firstpass import advance
from leftorbit import place

if __name__ == "__main__":
    advance(
        6200,
        180,
        1774,
        False,
        [bytes(place((211, 9))[:20228])],
        16,
        15,
        24,
        "lefttrack",
        7,
    )
