from pressfloat import Path, best, floating, keyboard
from select_run import compact, encode

record = bytes(floating((0, 13010, 13022, 1))[: 2 * 13052] + best[2 * 13055 :])
if __name__ == "__main__":
    assert keyboard(record) == record
    p = Path("pressglide.txt")
    if not p.exists():
        p.write_text(compact(record))
    assert encode(p.read_text()) == record
