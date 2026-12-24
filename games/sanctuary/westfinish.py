from firstpass import advance
from shiftboss import Path, encode

if __name__ == "__main__":
    beam = list(
        dict.fromkeys(
            encode(Path(".local/westeyes" + str(i)).read_text())[: 2 * 10798]
            for i in range(11, 16)
        )
    )
    advance(5000, 120, 913, True, beam, 9, 10, 30, "westfinish", 5)
