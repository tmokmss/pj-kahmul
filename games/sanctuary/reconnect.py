import combat
import finalrush
from run import Path, encode, rows, run
from select_run import compact


def rebuild():
    source = encode(Path("capsule.txt").read_text())
    move = encode(
        "lf4 ljf43 luf10 ljf53 lf10 ljf4 l3 ljf23 ljf17 lf5 lf8 ljf2 l4 l8 ljf65 lf240"
    )
    lower = (
        source[: 2 * 5009]
        + move[: 2 * 340]
        + source[2 * 5288 : 2 * 5505]
        + source[2 * 5717 : 2 * 5756]
        + encode("f105")
        + source[2 * 5900 :]
    )
    assert lower == encode(Path("lower.txt").read_text())
    first = encode(Path(".local/rush10380-468-19").read_text())
    second = first + encode(".40 l117 .175") + lower[2 * 10952 : 2 * 11609]
    eyes = encode(combat.search(3, second, 2450, 70, 121, 18, 13))
    end = finalrush.search(eyes + encode("uf708"), 3550, 70, 173)
    assert end
    result = end[: 2 * 8405] + end[2 * 8406 : 2 * 8854] + end[2 * 8855 :]
    Path(".local/close-rebuilt").write_text(compact(result))
    assert result == encode(Path("close.txt").read_text())
    print(next(rows(run(result, False)))[:8])


if __name__ == "__main__":
    rebuild()
