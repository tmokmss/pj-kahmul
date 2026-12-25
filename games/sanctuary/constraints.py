import ast
import json
from collections import Counter
from pathlib import Path


def inventory(p):
    tree = ast.parse(p.read_text())
    data = {}

    def mark(kind, node):
        data.setdefault(kind, set()).add(node.lineno)

    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            name = ast.unparse(node.func).split(".")[-1]
            if name in {
                "range",
                "product",
                "combinations",
                "permutations",
                "randint",
                "randrange",
                "choice",
                "choices",
                "sample",
                "uniform",
                "repeat",
            }:
                mark("domain", node)
            if name in {
                "min",
                "max",
                "sorted",
                "sort",
                "filter",
                "next",
                "any",
                "all",
                "set",
                "setdefault",
            }:
                mark("selection", node)
            if name in {"encode", "pack", "bytes", "bytearray", "compact", "unpack"}:
                mark("encoding", node)
            if name in {"run", "live", "verify", "inspect"}:
                mark("replay", node)
            if name in {"time", "monotonic", "perf_counter"}:
                mark("time", node)
        if isinstance(node, ast.Subscript):
            if isinstance(node.slice, ast.Slice):
                mark("slice", node)
            elif isinstance(node.ctx, ast.Store):
                mark("write", node)
        if isinstance(node, (ast.If, ast.IfExp, ast.While, ast.Assert, ast.Match)):
            mark("condition", node)
        if isinstance(node, ast.comprehension):
            for cond in node.ifs:
                mark("condition", cond)
        if isinstance(node, (ast.Break, ast.Continue, ast.Return, ast.Raise)):
            mark("exit", node)
        if isinstance(node, ast.Compare) and any(
            isinstance(x, ast.Constant) and isinstance(x.value, (float, int))
            for x in (node.left, *node.comparators)
        ):
            mark("threshold", node)
        if (
            isinstance(node, ast.Constant)
            and isinstance(node.value, str)
            and node.value.endswith((".txt", ".json", ".trace"))
        ):
            mark("artifact", node)
    return {k: sorted(v) for k, v in sorted(data.items())}


if __name__ == "__main__":
    files = {
        p.name: inventory(p)
        for p in sorted(Path(".").glob("*.py"))
        if p.name != Path(__file__).name
    }
    counts = Counter(k for entries in files.values() for k in entries)
    print(len(files), counts)
    entries = [
        json.dumps({name: lines}, separators=(",", ":"))
        for name, lines in files.items()
    ]
    Path("constraints.json").write_text("[\n" + ",\n".join(entries) + "\n]\n")
