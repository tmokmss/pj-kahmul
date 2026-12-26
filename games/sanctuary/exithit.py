import json
import os
from pathlib import Path

from exitpair import pair
from landbolt import observe

if __name__ == "__main__":
    os.environ["HAZARDS"] = "1"
    hits = observe(
        {lead: pair((0, lead, 0, 12385))[: 2 * 11365] for lead in range(3, 9)}
    )
    print([v[-1] for v in hits.values()])
    Path("exithit.json").write_text(json.dumps(hits) + "\n")
