from shaftpot import Path, ThreadPoolExecutor, compare, json

if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        out = list(pool.map(compare, range(153001, 153129)))
    print(sum(t is not None for _, s, t in out))
    for i in (1, 2):
        print(
            sum(bool(z[i][0][7]) for z in out if z[i]),
            sum(bool(z[i][0][7]) and z[i][0][3] <= 900 * 512 for z in out if z[i]),
        )
    print(sum(bool(t[1][7]) for _, s, t in out if t and t[1]))
    Path("potcheck.json").write_text(json.dumps(out) + "\n")
