"""Keep the two reading aids tied to the detailed proofs."""
from pathlib import Path
import json
import re


def check_reader_files(root, deps):
    audit = root / "proof-audit"
    index = (root / "INDEX.md").read_text("utf-8-sig")
    page = (audit / "graph.html").read_text("utf-8-sig")
    graph = json.loads(re.search(r"^const data=(.*);$", page, re.M)[1])
    assert graph.keys() == deps.keys()
    links = dict(re.findall(r"^## (\w+)\n\n\[[^\n]*?\]\((proof-audit/[^)]+)\)", index, re.M))
    assert links.keys() == deps.keys() - {k for k in deps if ":" in k}
    for key, (_, _, parents, filename, body, children) in graph.items():
        assert set(parents) == deps[key], key
        assert set(children) == {k for k in deps if key in deps[k]}, key
    for file in audit.glob("*.md"):
        if file.name == "README.md":
            continue
        lines = file.read_text("utf-8-sig").splitlines()
        offsets = [i for i, s in enumerate(lines) if s.startswith("## ")] + [len(lines)]
        for i, j in zip(offsets, offsets[1:]):
            _, key, title = lines[i].split(" ", 2)
            assert graph[key][3] == file.name, key
            assert graph[key][4] == "\n".join([title, *lines[i+1:j]]).strip(), key
            assert links[key] == f"proof-audit/{file.name}?plain=1#L{i+1}-L{j}", key
