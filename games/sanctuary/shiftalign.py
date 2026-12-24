import ast
import re

from shiftaim import Path, ThreadPoolExecutor, build, rows, run

choices = [
    c
    for _, n, _, c in ast.literal_eval(Path(".local/shiftaim").read_text())
    if n == 222
]


def align(c):
    i, t, h = c
    b = build(choices[i])
    a = bytearray(b)
    for k in range(t, 10562):
        a[k * 2] = a[k * 2] & 128 | 2
    return a[: 2 * (10623 - h)] + a[2 * 10623 :]


def test(c):
    r = next(rows(run(align(c)[:21860], False)))
    eyes = [int(x) for x in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21", r[-1])]
    return -r[16], sum(h - 899 for h in eyes), -r[7], c, len(eyes)


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as pool:
        out = sorted(
            pool.map(
                test,
                [
                    (i, t, h)
                    for i in range(len(choices))
                    for t in range(10530, 10564, 3)
                    for h in range(-2, 4)
                ],
            )
        )
    print(out[:5])
    Path(".local/shiftalign").write_text(repr(out))
