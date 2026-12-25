import itertools
import json
import re
import struct
from pathlib import Path

from data import root, script
from run import rows

if __name__ == "__main__":
    a = list(rows(Path(".local/keyboard.txtTrue.trace").read_text()))
    observed = {(x[1], y[1]) for x, y in itertools.pairwise(a) if x[1] != y[1]}
    result = []
    for stage, name in [
        (80, "Hell1"),
        (81, "Hell2"),
        (82, "Hell3"),
        (84, "Hell4"),
        (85, "Hell42"),
        (87, "Ballo1"),
        (88, "Ostep"),
    ]:
        raw = (root / (name + ".pxe")).read_bytes()
        assert raw[:3] == b"PXE"
        npcs = list(struct.iter_unpack("<6H", raw[8:]))
        assert len(npcs) == int.from_bytes(raw[4:8], "little")
        for event, block in re.findall(
            r"#(\d{4})([^#]*)", script(root / (name + ".tsc"))
        ):
            for target, arrival, x, y in re.findall(
                r"<TRA(\d{4}):(\d{4}):(\d{4}):(\d{4})", block
            ):
                result.append(
                    [
                        stage,
                        int(event),
                        int(target),
                        int(arrival),
                        int(x),
                        int(y),
                        sum(n[3] == int(event) for n in npcs),
                        (stage, int(target)) in observed,
                    ]
                )
    print(result)
    Path("transitions.json").write_text(json.dumps(result) + "\n")
