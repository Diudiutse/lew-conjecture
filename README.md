# Partial sums of up-Laplacian eigenvalues of simplicial complexes

This repository presents our proof of [Lew's Conjecture 1.5](https://arxiv.org/pdf/2508.04209#page=3), together with the detailed case arguments, executable calculations and recorded outputs.

Let $X$ be a finite simplicial complex, let $f_r(X)$ count its $r$-dimensional faces, and take the oriented simplices as an orthonormal basis over $\mathbb R$. For the up-Laplacian $L^\uparrow_{r-1}=\partial_r\partial_r^{\mathsf T}$, list eigenvalues in nonincreasing order with multiplicity. For $1\le r\le\dim X$ and $1\le \ell\le f_{r-1}(X)$, the bound is

$$
\sum_{i=1}^{\ell}\lambda_i(L^\uparrow_{r-1})
\le f_r(X)+r\ell+\binom{\ell}{2}.
$$

Our main theorem treats $r\ge 2$. At $r=1$, the right-hand side becomes $|E|+\binom{\ell+1}{2}$, so the claim follows from [Kothari and Tudose, Theorem 3.1](https://arxiv.org/pdf/2606.12197). The same graph theorem enters the higher-dimensional reduction at [Graph](INDEX.md#graph).

- **English proof whiteboard** · [PDF](whiteboard/board.pdf) · [LaTeX](whiteboard/board.tex) · [Main argument](whiteboard/proof.tex)
- **Full derivations** · [English index of all 712 steps](INDEX.md) · [Final contradiction](INDEX.md#lew) · [Notation and reading guide](proof-audit/README.md) · [Closing argument](proof-audit/finish.md)
- **Calculations** · [Program guide](VERIFICATION.md) · [223 certificates](proof-audit/certificates.csv) · [Recorded outputs](proof-audit/logs)
- **Dependencies** · [Proof ledger](proof-audit/ledger.csv) · [Complete graph](proof-audit/full.dot) · [Offline explorer](proof-audit/graph.html) (open locally after cloning)

## Authors

**Dongxiu Cai**, **Zhengbo Chen**, **Jia Yang** and **Xiao-Dong Zhang**

School of Mathematical Sciences, MOE-LSC, SHL-MAC, Shanghai Jiao Tong University,  
800 Dongchuan Road, Shanghai 200240, P.R. China

| Author | Email |
|---|---|
| Dongxiu Cai | [diudiutse@sjtu.edu.cn](mailto:diudiutse@sjtu.edu.cn) |
| Zhengbo Chen | [czb911@sjtu.edu.cn](mailto:czb911@sjtu.edu.cn) |
| Jia Yang | [yangjia2020@sjtu.edu.cn](mailto:yangjia2020@sjtu.edu.cn) |
| Xiao-Dong Zhang (corresponding author) | [xiaodong@sjtu.edu.cn](mailto:xiaodong@sjtu.edu.cn) |

## How the proof works

The whiteboard gives the main argument on printed pages 1–11. Appendices A–I summarize the proof steps. Appendix J connects programs to those steps. The 82 English proof files in [proof-audit](proof-audit) give the detailed case calculations. Use the same identifier in the PDF and the [index](INDEX.md) to move between them.

| Step | What must be shown | Where to check |
|---|---|---|
| Spectral reduction | Pass to the shifted column Gram matrix and remove common vertices while preserving a violation. | [G1](INDEX.md#g1), [G2](INDEX.md#g2) |
| First failure | Obtain a violating prefix of length at most 267 before making the extremal choice at the first failing rank. | [G4](INDEX.md#g4), [P267](INDEX.md#p267), [G3](INDEX.md#g3) |
| Low ranks and dimensions | Exclude ranks through 12 and reduced dimensions through 23. | [K12](INDEX.md#k12), [D23](INDEX.md#d23) |
| Remaining ranges | Exclude ranks 50–267, then narrow the remaining cases to ranks 13–15 and dimensions 24–32. | [High](INDEX.md#high), [Mid](INDEX.md#mid) |
| Final count | Seven disjoint rows cover the remaining 27 pairs. Transfer the result back to the up-Laplacian, including zero eigenvalues. | [End](INDEX.md#end), [Lew](INDEX.md#lew) |

## Quick verification

Use Python 3.14 with assertions enabled. The archive checks use the standard library.

~~~bash
git clone https://github.com/Diudiutse/lew-conjecture.git
cd lew-conjecture
python -B verify.py
~~~

The command checks the English edition manifest, the correspondence between proof sections and program inputs, and the interval endpoints. It should report 712 mathematical entries, 223 certificates, one external theorem and 2,272 dependency edges. To recompute selected outputs or all 223 programs, follow the [replay instructions](VERIFICATION.md).

For an example of how to audit a calculation, read [NG2](INDEX.md#ng2) for the deduction that must be nonnegative, inspect [netproof.py](proof-audit/netproof.py) for the partition enumeration, then compare its [recorded output](proof-audit/logs/netproof.json) with a fresh run.

## Scope of verification

The proof combines mathematical arguments with finite calculations. The programs check the inequalities and ranges encoded in their inputs. Checking that those inputs cover the mathematical cases requires reading the linked derivations.
The graph theorem is an external input. The proof has no end-to-end proof-assistant formalization.

The [manifest](proof-audit/integrity.json) identifies the files of this English edition. The [verification guide](VERIFICATION.md) explains the mathematical scope of the checks and how to recompute the outputs.
