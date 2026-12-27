# Rank-four degree cap

## FC1 Rank-four minimality

Take a G3 rank-four counterexample after K3 and lower ranks. Delete any face on a ridge with no outside neighbor by L1. Its second endpoint is at most the residual count plus six by AS6 after accounting for the remaining clique size. The first follows by minimality. Thus each clique member has an exterior neighbor. For the first four frame $V$ with projection $\Pi$ transpose face row $i$ to $u$ and write $a=u^\top u,w=(N\Pi)_{ii}$. At $a=1$ the coordinate vector is in the image and K3 excludes the remaining three dimensions. Deleting the coordinate leaves Gram $I-uu^\top$ with inverse $I+uu^\top/(1-a)$. The compression subtracts $u e_i^\top NV$ and its transpose from $V^\top NV$ then adds $uu^\top$. Multiply by the inverse and trace. Since $N\Pi=\Pi N$ the result is $S_4-(w-a)/(1-a)$ and minimality gives $w>1$. Alternatively interpolate ranks three and four on the deleted block at trace $4-a$. Degree $D$ must satisfy $2\sqrt{Da(1-a)}>1+2a$ and $(1+2a)^2-12a(1-a)=(1-4a)^2$ forces at least four neighbors.

Each component outside any ridge clique has size $n\ge3$ by degree and at most two contacts per face. Write its projection trace $t$. Sum $w$ using one-way cross squares at most $2n$ and projection squares at most $t$ to obtain $n<nt+\sqrt{2nt}$. Hence $t>.45$ by $3\cdot.55^2>.9$, leaving at most eight components. Traversing a tree from a touching face uses at most $n+1$ exterior points per component, so clique size is at most the exterior face count plus eight.

## FC2 Block trace

In block notation $H,C;C^\top,A$ assume $H\preceq aI,\|C\|_F^2\le D$ and inner prefix bounds $b_j$ starting at zero. For a rank $t$ projection write the internal compression eigenvalues $r_j$ decreasingly padded with zeros. Decompose into nested projections with weights $r_j-r_{j+1}$. Internal trace is at most $\sum r_j(b_j-b_{j-1})$. Cross squares are $\sum r_j(1-r_j)$ so for $g>0$ the two-way cross term costs at most $D/g+g\sum r_j(1-r_j)$. Complete squares in $1-r_j$ to get
$$
S_t\le b_t+D/g+\sum(g+a-b_j+b_{j-1})_+^2/(4g).
$$
Call this bound $\mathcal C(s,n,H_0,t,a)$ with $D=2H_0 n$, internal proper subfamily of $n$ faces and degree at most $s$. Take $b_j=\min(j\mu,n+\binom j2)$ where $\mu=(s+\sqrt{(s-2)^2+8(n-1)})/2$ comes from Inv2 and other bounds by minimality. For an empty block use $ta$. In cap.py mu rounds upward at six decimals. The bound routine partitions by positive-part breakpoints. Each piece is a constant divided by $g$ plus an affine function. Substitute positive rationals near stationary points and round upward. Each trial is valid independently so an exact minimizer is unnecessary.

## FC3 Two-ridge projection

Write $p,s$ for the leading degrees with $h$ common faces, $y$ faces outside both and $n=s+y-h$ outside the first. PA8 gives $2\le s\le219$ (lower by exterior contacts). H10 and H15 give $y\le\min(188,s+111)$. Residual maximum degree is at most 77 so enhanced PA7 margins apply. Near pairs have at least two nongraph faces by Graph or the FC1 four-neighbor condition. Write $a=1,2$ for near and far respectively with $C=4+a$ and $\eta=6-h-C+\epsilon$. The covered block of $W=N-BB^\top$ has norm at most $a$. Starting from $y+C-\epsilon$ use slope
$$
E=\min((y+6)/2,\max(0,\max_{t=3,4}(\mathcal C(s,y,2,t,a)-y-5+\epsilon)/(t-2)))
$$
for a positive contraction of trace $2+\delta$ by FC2 interpolation and bounding the third by half the first two positive sum. Let $Q$ project onto the two columns and write $\delta=2-\operatorname{tr}\Pi Q$ and $V_0=\|(I-Q)WQ\|_F^2$. Loss is at least $(s-h)\delta$, compression costs at most $\operatorname{tr}QW+a\delta$ and cross at most $2\sqrt{V_0\delta}$. Thus for $s>2+E$ completing squares requires $\eta<\operatorname{tr}QW+V_0/(s-2-E)$.

For far pairs the trace vanishes and H6 coordinate cancellation gives $V_0\le(2y+4)/s$. For near pairs with $t$ matches there are $M=p+s-2h-2t$ unmatched faces needing residual contacts. Each residual face meets at most two unmatched faces, at most one per external point for graph faces, while two candidates for a nongraph face with both centers among its three exterior points would match. Thus $M\le2y,p\le s+2y$. Switch both column supports positive, making matches negative. Then $B^\top WB$ has diagonal $-h$ and cross term $-(t+h)$. Gram inversion yields trace $-hM/(ps-h)$. Each covered image column is the negative restriction of the other column to $j=t+h$ positions. Projecting onto the other column leaves squared residuals totaling $2j-j^2/s-j^2/p\le\min(M,s)$ and exterior cost at most $2y$, so $V_0\le(2y+\min(2y,s))/(s-1)$. If $h=1,2y\le s$ retain trace bound $-M/[s(s+2y)]$. The resulting coefficient of $M$ is nonnegative so replace it by $2y$ as in penalty.

## FC4 At most 138 faces

Subtract the first ridge to get $K$. FC2 gives $S_3(K)\le\mathcal C(s,n,1,3,0)$. Alternatively split along the normalized second column. The quotient of $W$ there is nonpositive and output squares at most $V_1=(y+2)/s$ far or $1+y/s$ near by FC3 counting. With directional loss $\delta'$ the complement has trace $2+\delta'$. For $s>E$ completing squares yields $S_3(K)\le n+6-\eta+V_1/(s-E)$.

The leading value exceeds $p$ by at most $\mu(p,p+n)-p$. Also split into first-clique constant, first-clique zero sums and exterior. Constant-to-exterior squares are at most $n/p$ by cancellation, zero-sum-to-exterior at most $2n$ and the zero-sum diagonal block vanishes. At the top $\lambda\ge p$ eliminate zero sums to get exterior resolvent denominator at least $d=p-\mu(s,n)-2n/p$. Hence for $d>0$ the excess is at most $n/(pd)$. Both bounds are nonincreasing in $p$ (the first radical is $\sqrt{(p+2)^2+8(n-1)}$). Let $A$ be their minimum. Interlacing requires $n+6<A+\mathcal C(s,n,1,3,0)$ and when $s>E$ also $\eta<A+V_1/(s-E)$.

The cap.py enumeration tests every FC3 pair $s,y$ and three types $(a,h)$. For $m\ge139$ use $p=\max(s,139-n)$ to maximize the allowance. FC1's $p\le n+8$ excludes 6305 groups. Two-ridge and the two successive one-ridge tests exclude 104157,4424 and 170 more, exhausting all cases. Thus $m\le138$. The test that excludes one group differs from the original calculation because of the choice of $g$ and rounding.
