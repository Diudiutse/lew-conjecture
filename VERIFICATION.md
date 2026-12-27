# Reproducing the calculations

Run all commands from the repository root. The checks were tested on Windows with Python 3.14.6. Leave Python assertions enabled. The wrapper works on a temporary copy when a tool writes files.

## 1. Check the archived evidence

~~~bash
python -B verify.py
~~~

1. The wrapper compares the files against [integrity.json](proof-audit/integrity.json). This manifest describes the English edition. Git attributes preserve line endings.
2. It checks that each of the 712 ledger entries has exactly one proof section, every mathematical dependency precedes its use, the whiteboard follows the ledger order and all 936 vertices are reachable from the final theorem. The graph includes 223 computational certificates and [one external theorem](https://arxiv.org/pdf/2606.12197).
3. For each certificate it checks the archived exit status, log and program digests, the transitive input list and the links to mathematical applications. [sources.py](proof-audit/sources.py) tracks imported modules, local scripts and data. The wrapper also accounts for auxiliary parameter files.
4. [endpoint.py](proof-audit/endpoint.py) checks 2,784 interval records across 57 parameter ranges in 45 logs by rational arithmetic. The log records identify the rank and lower dimension ratio. The [schedule check](proof-audit/schedules.py) runs the interval drivers with a recorder in place of the inner band test. For each call it compares the rank, goal, band endpoints, two thresholds and proportion interval with the log, and the dimension cap with the declared range. The union covers 199 distinct rank and dimension pairs. LW30 handles dimensions 24 and 25 at rank 15 separately. The schedule check does not test the inequalities within a box.
5. The [reader check](proof-audit/reader_check.py) verifies all 712 line ranges in the index and compares the proof text and dependency lists embedded in the offline explorer with the detailed derivations and the ledger.

These are structural and computational checks. Read the derivations to check the reductions, inequalities and use of the external graph theorem. A matching digest establishes file identity only.

## 2. Recompute the finite cases

For full replay, install Node.js (tested with v24.18.0) and NumPy (tested with 2.5.1). Make sure the node executable is on PATH. Use a virtual environment if desired.

~~~bash
python -m pip install numpy==2.5.1
python -B verify.py --replay entry9 netproof
~~~

Choose names from the first column of [certificates.csv](proof-audit/certificates.csv). The remaining columns list the mathematical users, entry script, transitive inputs, log path, log SHA-256, interval count and applicable rank/dimension ranges. Several entries share helper modules. Each listed program runs as a separate process in the audit directory.

To rerun every entry sequentially, use

~~~bash
python -B verify.py --all
~~~

The archived durations add up to roughly 35 hours. Actual runtime varies by machine. The wrapper checks the archived program identity and compares exit status and standard output, normalizing CRLF to LF and ignoring the elapsed time field. A nonzero exit stops the run. The first difference stops replay and requires inspection, since execution environments can affect output formatting.

## 3. Trace a derivation

Start with [Lew](INDEX.md#lew) and follow its prerequisites. Each linked heading in the index opens the source lines in the detailed audit. For an offline view, open [graph.html](proof-audit/graph.html) locally. The ledger gives each identifier, direct mathematical prerequisites, proof file, heading and printed PDF page. The program and log links appear in the index immediately below the steps that use them. The offline explorer shows both prerequisites and downstream uses. Regenerate it locally with `python -B proof-audit/graph.py`.

### Reproduction details

- The 223 program outputs are preserved byte for byte. For Windows compatibility the program and log for the original key `com3` are stored as [case_com3.py](proof-audit/case_com3.py) and [case_com3.json](proof-audit/logs/case_com3.json). Use the original key for replay.
- Six entry points use parameter tables read through a ZIP interface. The wrapper creates a temporary ZIP from seven [parameter sources](research), preserving the paths and the original source bytes. The other three files there support the link routines. No historical archive is needed. To check every entry that depends on the ZIP interface, run

~~~bash
python -B verify.py --replay floor5 pivotlayers spec19 spec20 twospec weighted5
~~~

- The mathematical dependency graph and certificate applications follow the earlier proof ledger. Earlier review reports concern a different text and are not evidence of a fresh review of this edition.

## 4. Rebuild the English whiteboard

Use a TeX distribution with pdfLaTeX and newtx. Compile twice for cross-references.

~~~bash
cd whiteboard
pdflatex -halt-on-error -interaction=nonstopmode board.tex
pdflatex -halt-on-error -interaction=nonstopmode board.tex
~~~

The source includes [the main proof](whiteboard/proof.tex), [English proof notes](whiteboard/evidence.tex) and [the certificate table](whiteboard/checks.tex). Rebuilding the PDF leaves the computational records unchanged.
