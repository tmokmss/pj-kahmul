from pathlib import Path

from run import encode
from select_run import compact
from turndive import dive

winner = bytes(dive((0, 712, 1, 2, 1, 744)))

if __name__ == "__main__":
    p = Path("turnearly.txt")
    if not p.exists():
        p.write_text(compact(winner))
    assert encode(p.read_text()) == winner
