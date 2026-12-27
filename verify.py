"""Verify the evidence ledger or replay selected programs in a temporary copy."""
import argparse
import csv
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent
AUDIT = ROOT / "proof-audit"
sys.path.insert(0, str(AUDIT))
from sources import closure, sha
from endpoint import bands, check, check_windows
from reader_check import check_reader_files


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def rows(name):
    with (AUDIT / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def run_checks():
    manifest = json.loads((AUDIT / "integrity.json").read_text("utf8"))
    for name, digest in manifest.items():
        require(sha(ROOT / name) == digest, f"Changed file: {name}")
    print(f"{len(manifest)} files match the English edition manifest.")
    deps = {}
    sections = {}
    for p in AUDIT.glob("*.md"):
        if p.name == "README.md":
            continue
        for key in re.findall(r"^## (\w+) ", p.read_text("utf-8-sig"), re.M):
            require(key not in sections, f"Duplicate proof section: {key}")
            sections[key] = p.name
    ledger = rows("ledger.csv")
    for row in ledger:
        key = row["id"]
        before = row["requires"].split()
        require(key not in deps and set(before) <= deps.keys(), f"Invalid order: {key}")
        require(sections.get(key) == row["proof"], f"Missing proof: {key}")
        deps[key] = set(before)
    require(len(deps) == 712 and set(sections) == set(deps), "Incomplete ledger")
    deps["Graph"].add("External:3.1")
    deps["External:3.1"] = set()
    for name in ("evidence.tex", "checks.tex"):
        source = (ROOT / "whiteboard" / name).read_text("utf-8-sig")
        if name == "evidence.tex":
            require(re.findall(r"\\evidence\{([^}]+)\}", source) ==
                    [r["id"] for r in ledger], "Whiteboard order differs from ledger")
        require(set(re.findall(r"\\nd\{([^}]+)\}", source)) <= sections.keys(),
                f"Unresolved references in {name}")
    certs = rows("certificates.csv")
    expected = [line.split() for line in (AUDIT / "certificates.txt").read_text().splitlines()]
    require([[r["certificate"], *r["steps"].split()] for r in certs] == expected,
            "Certificate applications differ")
    require(re.findall(r"\\hypertarget\{c([^}]+)\}", source) ==
            [r["certificate"] for r in certs], "Whiteboard certificate index differs")
    count = 0
    for row in certs:
        key = row["certificate"]
        node = "C:" + key
        require(node not in deps, f"Duplicate certificate: {key}")
        deps[node] = set()
        for step in row["steps"].split():
            require(step in sections, f"Unknown application: {step}")
            deps[step].add(node)
        log = ROOT / row["log"]
        entry = AUDIT / row["entry"]
        require(sha(log) == row["log_sha256"], f"Log digest: {key}")
        record = json.loads(log.read_bytes())
        require(record["file"] == key + ".py" and record["exit"] == 0
                and sha(entry) == record["sha256"], f"Source or exit mismatch: {key}")
        inputs = set(row["inputs"].split())
        needed = {p.relative_to(ROOT).as_posix() for p in closure(entry)}
        if any("Lew-proof-r3.zip" in (ROOT / p).read_text("utf-8-sig")
               for p in needed if p.endswith(".py")):
            needed.update(p.relative_to(ROOT).as_posix() for p in
                          (ROOT / "research").glob("check_*.py"))
        if "proof-audit/range148.py" in needed:
            needed.add("research/link_eighth_low.py")
        if "proof-audit/b15.py" in needed:
            needed.update(["research/link_range_fifteen_bounds.py",
                           "research/link_eighth_fifteen.py"])
        require(needed == inputs and inputs <= manifest.keys(), f"Input mismatch: {key}")
        if key in bands:
            checked = check(key, bands[key])
            require(checked == int(row["intervals"]), f"Interval count: {key}")
            require(row["rank_first_last"] == " ".join("/".join(map(str, b))
                    for b in bands[key]), f"Interval bounds: {key}")
            count += checked
    pairs = check_windows(bands)
    check_reader_files(ROOT, deps)
    print(f"{pairs} rank-dimension pairs. All scheduled caps, index links and embedded proofs match.")
    reachable = set()
    stack = ["Lew"]
    while stack:
        v = stack.pop()
        if v not in reachable:
            reachable.add(v)
            stack.extend(deps[v])
    edges = {(u, v) for v, sources in deps.items() for u in sources}
    dot = (AUDIT / "full.dot").read_text("utf8")
    require(edges == set(re.findall(r'"([^"]+)" -> "([^"]+)"', dot)), "Graph mismatch")
    require(len(certs) == 223 and len(edges) == 2272 and count == 2784 and
            reachable == deps.keys() and len(reachable) == 936, "Incomplete evidence")
    print("712 mathematical entries, 223 certificates, 1 external theorem, 2272 edges.")
    print(f"{len(bands)} logs, {sum(map(len, bands.values()))} ranges, {count} interval records.")
    return certs


def replay(certs, names):
    lookup = {r["certificate"]: r for r in certs}
    require(set(names) <= lookup.keys(), "Unknown certificate. See certificates.csv.")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        audit = root / "proof-audit"
        shutil.copytree(AUDIT, audit)
        shutil.copytree(ROOT / "research", root / "research")
        # Preserve the archived programs' lookup convention for seven parameter sources.
        with zipfile.ZipFile(root / "Lew-proof-r3.zip", "w") as z:
            for p in sorted((root / "research").glob("check_*.py")):
                z.write(p, "research/" + p.name)
            require(len(z.namelist()) == 7, "Expected seven parameter sources")
        for key in names:
            row = lookup[key]
            record = json.loads((ROOT / row["log"]).read_bytes())
            proc = subprocess.run([sys.executable, "-B", row["entry"]], cwd=audit,
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            text = proc.stdout.decode("utf8", "replace").replace("\r\n", "\n")
            require(proc.returncode == 0 and text == record["stdout"].replace("\r\n", "\n"),
                    f"Replay differs: {key}\n{text[-1000:]}")
            print(f"{key} matched", flush=True)


if __name__ == "__main__":
    require(__debug__, "Enable Python assertions.")
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--replay", nargs="+", help="certificate keys without .py")
    group.add_argument("--all", action="store_true", help="recompute all certificates")
    args = parser.parse_args()
    certs = run_checks()
    if args.all or args.replay:
        replay(certs, [r["certificate"] for r in certs] if args.all else args.replay)
