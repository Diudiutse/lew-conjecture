# Guide to the detailed proof

The [whiteboard](../whiteboard/board.pdf) gives the main argument on printed pages 1–11. Its appendices summarize the estimates. The [index](../INDEX.md) links each identifier to the full derivation, prerequisites, programs and outputs. Start at [Lew](../INDEX.md#lew) to read backwards.

## Notation

For $m$ distinct $d$-element sets put $r=d-1$. Call the sets faces and their $r$-element subsets ridges. A ridge clique consists of the faces containing one ridge. Its size is the ridge degree. Exchange distance counts the elements of one set outside another equally sized set.

The signed boundary matrix $D$ has one column per face. Put $N=D^\top D-rI$. The diagonal entries are one and the nonzero off-diagonal entries are signed adjacencies. With eigenvalues in decreasing order put

$$
S_j(A)=\sum_{i=1}^j\lambda_i(A),\qquad
T_j(A)=\sum_{i=1}^j\max(\lambda_i(A),0).
$$

The shifted target is $T_j(N)\le m+\binom j2$. See [G1](../INDEX.md#g1) for equivalence and [G2](../INDEX.md#g2) for removing common vertices. The reduced dimension $r$ can be smaller than the original dimension. In the case split the rank $k$ is the first failing prefix length.

## Two extremal choices

[G4](../INDEX.md#g4) minimizes size among failing families at the given face size and chooses a prefix maximizing excess. This gives the [rank cutoff](../INDEX.md#p267). After the cutoff, [G3](../INDEX.md#g3) minimizes the failing rank first, minimizes the family size and then maximizes the spectral sum. This second choice supplies the shorter prefix inequalities.

## How to check a calculation

Follow the prerequisites in the [ledger](ledger.csv) or open the [dependency explorer](graph.html) locally. Graph arrows point from a prerequisite to a use. Read the local notation and parameter restrictions, compare them with the branch tests and endpoint arguments in the program, then [reproduce the output](../VERIFICATION.md).

For example, [NG1](../INDEX.md#ng1) bounds cuts for components of a given size. [NG2](../INDEX.md#ng2) uses those bounds to establish a nonnegative correction for the specified ranks and degrees. [netproof.py](netproof.py) checks integer partitions and repeats the minimization by recurrence. The estimate applies to the stated weighted distribution of starting groups.

The historical diagnostics mentioned in some sections explain why cases were split. Only entries of [certificates.txt](certificates.txt) serve as computational certificates. The graph case uses [Kothari and Tudose, Theorem 3.1](https://arxiv.org/pdf/2606.12197) as an external result.
