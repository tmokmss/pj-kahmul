from leftorbit import base
from run import encode, rows, run

for k in range(9):
    b = bytearray(base[: 2 * 11127] + encode("f64"))
    b[2 * 11083 + 1] = 0
    if k:
        b[2 * (11055 + 4 * k - 2) + 1] = 2
    else:
        b[2 * 11055 + 1] = 0
    a = list(rows(run(b)))
    ammo = [r[14] for r in a if r[0] >= 11056 and r[11] == 10]
    e = next((r for r in a if r[16] == 1001), a[-1])
    print(k, 9 - min(ammo, default=9), e[0] - 11036, e[7], e[15], e[16])
