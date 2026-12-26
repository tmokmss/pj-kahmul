from arctrace import code_log, trace
from hammerreturncheck import Path, encode, json, keyboard, rows, run, selected

if __name__ == "__main__":
    b = selected[2][: 2 * 7210] + keyboard(encode("l39 dj15 lq l44 lf140"))
    a = list(rows(run(b)))
    start = next(
        r for r in a if r[3] == 1885 * 512 and r[4] == 192 * 512 and r[11] == 10
    )
    assert all(p[3:5] == start[3:5] for p in a[start[0] :])
    code = (
        code_log.replace("3470", str(start[2] + 2))
        .replace("3536", str(a[-1][2]))
        .replace("== 30", "== 29")
        .replace("== 33", "== 32")
    )
    result = trace(b, code, "")
    print(start[:15], a[-1][:15])
    for kind in (29, 32):
        part = [r[3] / 512 for r in result["ARC"] if r[2] == kind]
        print(kind, len(part), min(part), max(part))
    Path("lowerflight.json").write_text(
        json.dumps(dict(start=start[:15], end=a[-1][:15], **result)) + "\n"
    )
