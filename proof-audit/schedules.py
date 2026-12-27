"""Check interval driver arguments without running the box searches."""
from fractions import Fraction as F
import ast
import re


def schedule(path):
    """Execute the scheduling code with a recorder in place of the band test."""
    source = path.read_text("utf-8-sig")
    link = re.search(r"^from (\w+) import run$", source, re.M)
    library = path.with_name(link[1] + ".py") if link else path
    tree = ast.parse(library.read_text("utf-8-sig"))
    start = next(i for i, node in enumerate(tree.body)
                 if isinstance(node, ast.Assign) and
                 any(isinstance(t, ast.Name) and t.id == "tab26" for t in node.targets))
    tree.body = tree.body[start:]
    calls = []
    env = {"F": F, "__name__": library.stem if link else "__main__",
           "band": lambda *args: calls.append(args)}
    exec(compile(tree, str(library), "exec"), env)
    if link:
        exec(compile(source.replace(link[0], ""), str(path), "exec"), env)
    return calls


def check_windows(bands):
    # AV10 for ranks 13-21 and AV18 for ranks 22-23.
    # Mid, LW30 and WN13 supply the lower cases separately.
    first = [24, 24, 26, 30, 30, 31, 32, 35, 37, 39, 42]
    last = [46, 47, 48, 48, 49, 50, 51, 52, 53, 47, 47]
    domain = {(k, r) for k, (a, b) in enumerate(zip(first, last), 13)
              for r in range(a, b + 1)}
    observed = {(k, r) for ranges in bands.values() for k, a, b in ranges
                for r in range(a, b + 1)}
    assert domain == observed, sorted(domain ^ observed)
    return len(domain)
