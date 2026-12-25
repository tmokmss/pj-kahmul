import re

from eyepixel import Counter, Path, ThreadPoolExecutor, shift
from run import rows, run


def stop(c):
    k, t, n, d = c
    b = shift((k, 9491, 0, 9948))
    for i in range(t, t + n):
        b[2 * i] = d
    return b


def check(c):
    b = stop(c)
    r = next(rows(run(b[:20962], False)))
    hp = [int(x) - 899 for x in re.findall(r"\|342,-?\d+,-?\d+,(\d+),21", r[-1])]
    return -int(r[16] in (400, 401)), sum(hp), len(hp), -r[7], r[16], c


if __name__ == "__main__":
    cases = [
        (k, t, n, 2 if k >= 141 else 1)
        for k in (139, 140, 141, 143, 145)
        for t in range(9510, 9560)
        for n in range(1, 7)
    ]
    with ThreadPoolExecutor(6) as pool:
        out = sorted(pool.map(check, cases))
    print(Counter(z[4] for z in out), out[:2])
    Path(".local/eyestop").write_text(repr(out))
