# Two designated ridges

## PA1 Two ridges

For two designated ridges use $W=N-BB^\top$ with their transposed rows as columns of $B$. Complete both cliques. We bound $T_2(W)$ by the target below. Let $H$ be the covered block, $c_X$ its cross columns and $Y$ the residual family of size $y$. Set $m_X=\|c_X\|^2,k_X=c_X^\top Hc_X,D_{XZ}=N_{XZ}c_X^\top c_Z$. Beyond the two principal moments the second trace gains $2\sum m_X$ and the third gains $3\sum(m_X+k_X)+6\sum_{X\sim Z}D_{XZ}$. The last sum counts each edge once and uses signed intermediates by Sign. Use target $y+C-\epsilon$ with $C=6,5$ for far and near respectively. For a near pair $Fa,Fb$ call a residual face a graph face if it contains $F$. With no nongraph faces take $\epsilon=0$. With exactly one nongraph face take only $\epsilon=1/40$. The graph block calculation below treats both cases separately. For a far pair, or a near pair with at least two nongraph faces, take $\epsilon=1/40$ in general. In this last range, if $Y$ has maximum ridge degree $p\le77$ and $y\ge16$, also test $\epsilon=1/5$ for $16\le y\le21$ and $\epsilon=1/2$ for $y\ge22$. H1 implies second value above $3-\epsilon$ on failure.

When $Y$ has edges select maximum ridge $T$ with clique $V$ leaving $Z$ of size $z$. Since $\|H\|\le2$ (one when near), elimination puts the first value below the Inv2 upper bound plus eight by $4y/(\lambda_1-\|H\|)<8$. Thus $z-11.5<\sqrt{p^2+4p+8z-4}$. At $z=p+27$ the squared left side minus the radicand is $19p+28.25$ and increases thereafter. Hence $z\le p+26$.

Let $i$ denote the type below and start at $a=p+i$. The first two sum exceeds $a+b$ with $b=z+C-i-\epsilon$. Use $x=\max(a,(a+b)/2)$ and $a+b-x$ directly for moment lower bounds. Write $R_j$ for each bound less $a^j$. In what follows $r,e$ count nonedges and edges of $Z$. Use DS2 for $G$ with degree cap $p$. Three times internal positives plus positive intermediates in $V$ number at most $(p-2)e$ and the other two cliques add at most $2e$. Uniform necessary conditions are
$$
w=A-2r-R_2>0,\qquad R_3-B-6e-6G<(w+d)^{3/2}.
$$
Here $A$ already deducts tail baseline squares. By NS2 convexity a baseline cube sum $L_3$ with deepest negative magnitude squared $d$ permits subtracting $L_3+d^{3/2}$ from cube excess.

Each residual face has $V$ neighbor count $q_X\le2$ with double contacts forming one negative triangle. Thus second increment is $z^2-2r+2\sum(q_X+m_X)$ and third at most $6e+6G$ plus per face
$7+3(m_X+k_X)+6\sum_{X'\in V,X'\sim X} D_{XX'}$.

## PA2 Three distant cases

By H0 and DS3 at distance two orient the nonzero part of $H$ by the common upper face as negative biclique $K_{2,2}$, otherwise zero. The square trace is at most eight and cube trace zero. For ridges $Fab,Fcd$ the four doubly adjacent ridges consist of $F$ and one point from each difference. Each residual face contains at most one. Thus $k_X\le2$, $D\le2$ with values above one requiring a doubly adjacent common ridge, and $m_X\le4$ per column.

Type $i$ counts designated ridges near $T$. For $i=0,1$ each far clique adds at most eight squares and six cubes by B3. Use RG1 for a near star. At most two double-contact faces add at most twelve cubes. Hence the principal block $U\cup V$ has square trace at most $p^2+24,p^2+4p+16$ and cube trace at most $p^3+24,(p+1)^3+17$. Its first value is at least $p+i$. For type one retain $p-2$ positive and $p$ negative tail units.

For $i=2$ the ridge $T$ is doubly adjacent. Each column has a common center and private leaf in each clique, so the column Gram is $2(I+J)$. The two centers are an edge of $H$ making a positive triangle with the residual face. Thus their coordinates are opposite in this orientation. The zero-sum image lies in the kernel of $H$ giving $p-1$ pairs $\pm\sqrt2$. The unit constant maps to the $2,-2,0$ eigenspaces with squared norms $p,0,p+2$ (the positive-two unit vector takes opposite halves on opposite sides). Thus minus two persists and the other three dimensions give polynomial $(x-p)x(x-2)-px-(p+2)(x-2)=(x-p-2)(x^2-2)$. Retain minus two, $p$ negative square roots of two and $p-1$ positive square roots of two as tail baseline.

At $i=2$ each $V$-face contains only one doubly adjacent ridge $T$, hence across $V,Z$ we have $D\le1$. An edge of $Z$ with two covered positive intermediates cannot have another in $V$. Therefore use $G$ capacities $3e,3e,2e$ respectively, with per-face cube terms at most $49,49,37$. Subtracting spectral baselines yields
$$
A=z^2+12z+(24,17,2),\quad B=(24+49z,18+49z,-5+37z),\quad d=(0,2,4).
$$
For $i=1$ relax the right base correction one to two. In the last case use $2\sqrt2<3$.

## PA3 Near graph block

Designate $Fa,Fb$ and enlarge exterior point count $M$ to at least three. Delete the core and the two graph boundary rows. Thus $H$ consists of $M$ matches and an isolated minus one with $H^2=I$. A graph face $Fuv$ gives $(m_X,k_X)=(4,4)$. For a one-omission face the three external points containing one center give only two same-side positions $(2,0)$. Both centers give opposite matching endpoints and the common face with $(3,-3)$. Others give zero. For graph and nongraph pairs the respective same-type bounds on $D$ are two and one. Mixed pairs have upper bound zero by uniqueness of restoring an omitted point. With $g$ residual graph faces the graph row Gram is the graph Laplacian plus twice the identity. Shifted column values are graph values plus one and $M+1+g$ negative units. Graph gives pair sum at most $g+5$ and top at most $g+2$. The pair bound can be sharp when $y=g$. A residual triangle has Laplacian eigenvalues $3,3,0$, giving the two leading shifted values $4,4$. For one nongraph face with diagonal projection $f$ and at most two graph neighbors, interpolation gives $g+5-2f+2\sqrt{2f(1-f)}\le g+4+\sqrt3$. With three neighbors a full triangle boundary lies in the negative unit space. The coupled two-block gives opposite twos, pair sum at most $g+5$. In either one-face case $y=g+1$ and $g+4+\sqrt3<y+5-1/40$. Henceforth assume at least two nongraph faces in the near case.

## PA4 Main near block

Break degree ties toward higher type. Let $E_j$ be the principal moments less $a^j$ and baseline moments.

* $i=2,T=Fx$. PA3 gives $p+2$, $p-1$ twos, $M-p$ ones and $M+p+1$ negative units. Retain all but the first two, giving $E_2=4,E_3=8$.
* $i=1,T=F-j+ab$. The cross block has column Gram matrix $2I+J$ and its image lies in the $-1$ eigenspace of $H$. The constant direction yields $p+1,-2$ and remaining directions each $1,-2$, plus $M$ positive and $M+1-p$ negative units. Removing the first two gives $E_2=E_3=1$.
* $i=1,T=F-j+ax$ or its reflection. Let $e_0$ be the indicator column for completion $b$, zero if absent, with $\rho=\|e_0\|^2$. Columns agree at $Fax$. Ordinary columns add a same-side leaf, the special one the matched endpoint and common face. Hence $C_V^\top C_V=I+J+e_0e_0^\top$ and $C_V^\top HC_V=-{\bf1}e_0^\top-e_0{\bf1}^\top-e_0e_0^\top$. Eliminate at $\lambda=p+1$ using $(\lambda I-H)^{-1}=(\lambda I+H)/(\lambda^2-1)$. Multiplying the Schur block by $\lambda^2-1$ and applying to the all-ones column gives $(\rho-1){\bf1}$, sufficient for the leading bound. Orthogonal to the two columns the elimination equation is $\lambda(\lambda^2-2)=0$ giving at least $p-2$ square-root pairs. Interlacing $H$ reserves $M-2$ positive and $M+1$ negative units with $u=(p-3)_+,v=p-2$ respectively raised to square-root-of-two magnitude. The two Grams give principal moments $2M+1+p^2+4p+2\rho,(p+1)^3-2-6\rho$, hence $E_2\le8,E_3\le1+(v-u)(2\sqrt2-1)\le2\sqrt2$.
* Remaining $i=0$ cases use the clique for the first value and only $H$ interlacing, giving $E_2=2+2\sum_V m_X$. With one omission, $T=F-j+xy$, the completions $j,a,b$ give $4,2,2$. With two omissions restore either, at most two columns of three. More omissions give no contacts. Each clique sees at most two columns, opposite when both occur. The squared column sum is therefore at most four (counting the shared position twice only enlarges the bound), and $\sum k_X\le4$. Thus $E_3\le -1+3+3(4+4)=26$.

## PA5 Mixed contacts

For type zero assume $p\ge4$ (PA6 treats smaller degrees). At most one graph face belongs to $V$. The per-face cube bound is $7+3(m_X+k_X)+6\sum_{X'\in V,X'\sim X}D_{XX'}$. A graph face can gain positives only via the unique possible clique graph neighbor, so use $7+24+12=43$. A nongraph face has at most two positive intermediaries, giving $7+6+12=25$.

Put $b=\min(z,2(p-3))$. We claim
$$\sum_V m_X+\sum_Z(q_X+m_X)\le 8+b+5z.$$
Nongraph faces satisfy $q_X+m_X\le5$. Graph faces can exceed five only when $q_X=2$. For $T=F-j+xy$ a residual graph face is neither $Fxy$ (that would belong to $V$) nor uses $a,b$. Two clique neighbors require $Fxt$ or $Fyt$ with neighbors $Fxy$ and $F-j+xyt$ (interchange x and y as needed). Thus no excess without $Fxy$. If present let $u$ count clique faces completing with $a,b$. Then $\sum_V m_X=4+2u$. At most $p-1-u$ ordinary completions $t$ each give at most two excesses. Thus $4+2u+\min(z,2(p-1-u))\le\min(8+z,2p+2)=8+b$. If $T$ misses two points its three exterior points offer only three residual graph faces, with $\sum_V m_X\le6$ and hence $6+\min(z,3)\le8+b$. More omissions give no excess.

By PA4 use $A=z^2+10z+18+2b$ and $B=24+43z,d=4$ since $(w+4)^{3/2}-(w+1)^{3/2}\ge7$ permits relaxing $26-1$ to 24. Use capacity $3e$.

In type one there are no graph faces in $V$. Residual graph faces have at most one clique neighbor, possible only for $F-j+ax$ adding another external point. The second count is at most five per face. Cube terms are at most 31 for graph and 25 for nongraph faces. Graph pairs cannot have a positive clique intermediary and nongraph pairs allow at most one covered positive, giving capacity $2e$. Thus $A=z^2+10z+8,B=31z,d=4$. In both subtypes $E_3$ is covered by the cube of the deepest negative magnitude. When $p=2,r\le2$ tie-breaking makes residual graph faces independent and at most two, so reduce $B$ by $6(z-2)_+$.

Type two has $c$ residual graph and $l=z-c\ge2$ nongraph faces. DS5 yields $r\ge(\binom c2-c(p-1))_++l(c-3)_+$. Each nongraph face has at most three graph neighbors including mixed adjacencies. Residual graph contacts with star edges use only leaf endpoints, giving at most $p(p-1)$. Thus
$A=z^2+12z+4-2[3l+(lc-r)_++(2c-p(p-1))_+]$.
Cube terms are at most 55 and 13 respectively, so $B=8+55c+13l,d=1$. Graph pairs have at most three positive intermediates, mixed pairs none and nongraph pairs one. Use $3u+\min(e-u,\binom l2)$ with $u=\min(e,\binom c2)$.

## PA6 Small degree

With no edges the leading square sum is at most $8+9y$ far or $2+9y$ near after subtracting tail units of $H$. Both are below half the target squared by completing squares for $y<16$ with $1/40$ and thereafter $1/2$. For far $p=2$ count $e,L$ over all $Y$. Internal triangles are negative. Only four double-extension ridges occur, each on at most two faces. Thus covered positive intermediates number at most $e+4$ and $\sum k_X\le16$, giving moment caps $9y+2e+8,13y+12e+72-6L$.

In near type zero with $p=2,3$ take all $Y$ with $c$ graph and $l\ge\max(2,p-1)$ nongraph faces. Higher types have degree at most $p-1$, giving graph adjacency count at most $u=\min(\binom c2,c(p-2))$ and total edges at most $u+\binom l2+l\min(3,c)$. Positive covered intermediates require higher types with at most three such ridges per nongraph face. Thus capacity $2u+\min(\binom l2,2l(p-2))$ and three times internal positives plus covered positives at most $(p-1)e$. Deducting the $H$ tail baseline leaves at most $2+9y-2l+2e$ squares and, deducting another unit for the negative cube correction, $1+25y-18l+6e+6G$ cubes. Both branches use mean lower bounds directly.

## PA7 Three deficit ranges

pair.py scales target coordinates by 80, keeping half sums integral. Enumerate $0\le z<104,\max(2,z-26)\le p\le P=\max(z+6,22-z)$. For larger $p$ averaging is unnecessary, $3t\le(z-2)e$ renders the degree cap redundant, the type-two $p(p-1)$ term saturates and $b=z$. The representative has $P+z\ge22$. If $P\le77$ use the strongest margin $1/2$. Otherwise larger degrees also need only $1/40$. The small routine counts the whole family, enumerating internal positives. Elsewhere try every nonedge count with $w>0$, using DS2 gain and explicitly capping internal third faces per edge at $z-2$. Compare moments scaled by $80^2,80^3$. Counts in the far cases are 279833, 415983 and 542922. Near counts are 430137, 398861 and 1273748. All pass. The $z-2$ cap is essential in a near type-two case. The corrected disjoint.py, stars.py and pair.py runs all pass.

For $z\ge104$ necessarily $p>77$. Put $j=(z-p)_+\le26$. At the infinite endpoint use $s=z+C-i,D=(s-a)_+$. Averaging the pair relative to $a^k+s^k$ loses $D^2/2,3(a+s)D^2/4$. Lowering the total costs at most $k\epsilon s^{k-1}$ since the smaller term is at most $s$. We have $D\le j+6$ and when positive $a+s\le2z+12$. In type zero $A+4-(z+5)^2\le2z-3$, hence uniformly $w+d\le6z+4+(j+6)^2/2+(z+6)/20$. With $6G\le2(z-j-2)e+6\,\mathrm{capacity}$ all far cases satisfy $s^3-B-6e-6G\ge6z^2+jz(z-1)$ by expansion with quadratic coefficient at least six and nonnegative lower terms. Near types zero and one give at least $6z^2-18z+jz(z-1)$. Near type two gives at least $-18z+jz(z-1)$. Relax also to $j=0$. If $c\ge z/2$ then $r\ge l(c-3)\ge2(z-5)$ by minimizing a concave quadratic at endpoints, saving at least $2r(z-2)$. Otherwise capacity is at most $e+2\binom c2$, saving at least $12(\binom z2-\binom c2)$. Thus use $-18z+\max(jz(z-1),4(z-5)(z-2))$ uniformly when near. Subtract $3(2z+12)(j+6)^2/4+3(z+6)^2/40$ and divide by $z^2$ to obtain an increasing lower bound, while the upper bound for $(w+d)^{3/2}/z^2$ decreases. The program checks 54 endpoints.

## PA8 Leading degree constraints

In a rank-four failure, if a near pair has no nongraph face then all faces contain the common core $F$, which Graph excludes. With one nongraph face PA3 already gives the ordinary margin. Thus no enhanced margin is needed in this argument. Use $C=5,6$ for near and far. H10 and H15 leave $y\le111+77=188$ outside the leading pair. Use only the ordinary $1/40$ margin. The derivation in H13 through the quadratic does not require $h\ge3$. Substituting $h=2,t=3,4$ gives whole-axis maxima $11/2+(25/6)^2/(4\cdot11/3)<7$ and $27/4+25/16<9$. Thus the rank-three and rank-four sums are at most $y+42,y+72$ and slope 40 is valid from rank two. For second degree at least 220 use H6 with $h=2,S=220$. Covered overlap at most $6-C$ gives $\Delta\ge C-5$, hence $1/40+177\delta<\sqrt{V(A+4\delta)}$ and $V\le818/219,A=2/220^2$. Completing squares requires $1/40<V/177+177A/4$, contradicted exactly by pair.py. Therefore second degree is at most 219 and at most 407 faces lie outside the leading clique.
