# Excluding the last possible first failures

## Mid Joining intervals

Under the extremal choice of G3, High and AT9 with their predecessors have excluded ranks down through 38. We have $k\ge13,r\ge24$. WN6 and WN11 exclude 27–37, WN12 with AV9, AV15 and AV16 excludes 24–26, and WN13 and AV18 exclude 22 and 23. Each lower interval below starts at 24, each upper interval ends at the AV10 cap. The extremal choice is unchanged between windows.

| Rank | Lower interval ends | Upper interval starts | Lower steps | Upper steps |
|---|---|---|---|---|
|21|36|37|LW5|AV19, 20|
|20|34|35|LW5|AV19, 20|
|19|31|32|LW10|AV19, 20, 22, 24, 28|
|18|30|31|LW11|AV19, 24, 28, 31|
|17|29|30|LW17|AV19, 24, 28, 31|
|16|29|30|LW20, 21, 25, 26, 27|AV19, 24, 28, 31|

For ranks 13–15 apply AV19, 24 and 28, leaving precisely the nine candidate dimensions 24–32 for each rank.

## EF1 Spectral means

Use squared spectral coordinates of the normalized projection vector $p$ as probabilities. Put $a=kg,s=\lambda/a\ge1,y^2=\mathbb E s,h'=1-1/y^2$. The multiplier of $H$ is $(a+q-2)/(\lambda+q-2)\ge1/s$. Thus

$$t^2=\|(P-H)p\|^2\le\mathbb E(1-1/s)^2\le(y^2-1)/4$$

by $s^2\ge4(s-1)$. The function $(1-1/s)^2$ is concave after two and meets $(s-1)/4$ with the same derivative there. Jensen on this concave majorant gives $t^2\le(1-y^{-2})^2$ for $y^2\ge2$.

For $a\le15$, subtract $(a-2)/\sqrt a$ from $(\mu-2)/\sqrt\mu$ and divide by $\sqrt a$. The result is at least $y-1+(2/15)(1-1/y)$. Subtract $h'/16$. Through 1.5 subdivide at 1, 1.25, 1.4, 1.5. Bound $[1+2/(15y)]/(1+y)$ below at right endpoints and $1/(16y^2)$ above at left endpoints. The difference is at least $2/5$. From 1.5 subtract $8(1-y^{-2})^2/5$ and multiply by $y^4$. All six coefficients about 1.5 are positive as recomputed in balanced.py. Thus we can deduct $8t^2/5+h'/16$. Completing the square for the WN4 linear remainder $Gt/(g\sqrt k)$ now costs $5\epsilon G^2/(32g^2\sqrt g)$. For the AV5 tangent at zero check $64B^2(\epsilon/g)^2\le g-\epsilon$. The original square completions remain separate alternatives.

## EF2 Matching coefficients

In AV11 and AV12 take $u\in[1-q,1+q]$, where $q$ bounds the maximum degree divided by $\sigma$. For $\lambda\le\sigma/2$ subtract $Lu\delta m$ with $L=2(\sigma/2-\lambda)/(2+q)$. AT3 makes the sum of the subtracted terms nonpositive. The magnitude of the negative diagonal square coefficient is at least $A=\min(u-\rho u^2-1/4)$ over the two endpoints. The remaining linear coefficient divided by $\delta$ is

$$
\begin{cases}
(\sigma/2-\lambda)(1-2u/(2+q)),&u\ge1,\\
u[(\sigma/2-\lambda)q/(2+q)-\sigma(1-u)^2/2],&u\le1.
\end{cases}
$$

Its magnitude is at most $\sigma q/(4+2q)$ using $u(1-u)\le1/4$. Thus a Gram coefficient $1/4+q^2/(4A(4+2q)^2)$ suffices. The balanced program checks the four off-diagonal corners, takes their minimum difference for $A$ and checks both endpoint matching costs of AV12 for five pairs $(q,\rho)$. The row coefficients are 0.660, 0.695, 0.730, 0.763 and 0.800. Combining the remaining mean terms leaves a positive coefficient. No extra check of $\lambda\le\sigma(1-q)$ is needed here. The fallback uses the original formula.

## EF3 Rounding for one face

If the expected total number of exceptions is at most $2k^2V$, take a traversal at most at the mean. Each traversal has $\ell\ge kb>0$, so one face on this traversal has $d\le\lfloor2kV/b\rfloor$. Replace $D$ by $(1+\epsilon A^*/g)\sqrt{\epsilon d}$ only for the separate single-face norm bound. Keep the original value for tangents using the averaged projection trace.

If two isolated ridges lie in different groups of sizes $l_i$, their neighbor sets have sizes at least $u-2(l_i-1)$ and intersection at most nine. Hence $y\ge2s_0+2h-9$ with $s_0=u-2(h-1)$. If both belong to a group of size $l$, AV3 deducts $2u-4(l-1)-(R-2)$ less $2(h-l)$, at least $2s_0-(R-2)$. Use only for a single-face budget without trace.

## EF4 Two sets of three ranks

The rowcheck program combines AV32 with EF1–EF3. Each segment allows the improvements whose hypotheses hold. The facewise bounds use integer face counts and traversal lower bounds for the same branch. Run rw13_31, rw14_30, rw15_30 followed by rw13_30, rw14_29, rw15_29. The upper dimension is $\max(30,n)$ and shifts are 3, 4, 4 respectively. The six logs cover the spectral range from $(k-1)/k$ to infinity. Together with LW30 and AV32 this leaves dimensions 24–29 for rank 13, 24–28 for rank 14 and 26–28 for rank 15.

## EF5 Fixing the designated count

Fix $h,a$ and put $t=h/k,x=a/k,e=1/k$. Let $d$ bound the maximum selected-ridge graph degree divided by $k$, and $D=s-e$. Adjoin the first lost vertex to the EF3 face $X$ to form $\Omega$. Let $j$ count designated ridges in it, $z=j/k$. Check $0\le j\le\lfloor\beta_{\rm up}h\rfloor$ individually. From each restricted clique remove one face in $\Omega$ and then $b_i\le k\min(d,t-z)$ duplicated outside faces, each involving a distinct nondesignated neighbor. UB5 gives $\sum b_i\le2k(t-z)$. Hence the sum of inverse restricted sizes, and the squared vector norm, are at most

$$ A=\min\left(\frac z{D-d},\frac{z+2e(t-z)/(D-\min(d,t-z))}{D}\right). $$

Only matchings to the other $j-1$ designated ridges enter the AT2 inner product. After division by $k$ use $I=A\min(d,(z-e)_+)$. The exceptional coordinate coefficient is $E=\min(A,(x+e)/(D-d))$.

Another designated ridge at distance two still meets the outside extension in only $r-2$ vertices and cannot become adjacent by extension. Thus each column incurs at most $2k(t-z)$ nonneighbor cost. By AT2 the squared covered error divided by $k^2$ is at most $A[\min(dz,x(x+e))+2e(t-z)A]$. Outside $\Omega$ the covered part of $f_0$ comes only from nondesignated ridges, at most $2k(t-z)$ units with cross errors of modulus at most $A$. Inside $\Omega$ group by common extension. The squared sum is at most $\min(j^2,a(a+1)+j)$. Treat the remainder by AT2. Together these give the squared bound $G$ in mixture.row. Each common extension belongs to at most $kd+1$ designated ridges and differs from the uncovered $X$, so the negative clique has size $q\ge1+\lceil j/(kd+1)\rceil$.

## EF6 A shared existing face

In class three the initial group contains every ridge. For a first-loss face $X$ with $j\ge2$ write $\Omega=O+w,X=O-x+w$. The ridges share the neighbor $O$ and have $h-j$ other distinct neighbors. Thus $M(X)+d_1(X)/3=h+1-2j/3$. Since $X$ loses an intersection vertex and is itself a first-loss face, it cannot serve again as an exceptional neighbor. Hence $D(X)=1$. Summing with the other faces of AV23 gives

$$\sum_X(d_X+\pi(j_X))\le2y(1-p_{\rm low}h/(h+1))-\ell,$$

where $\pi(j)=2j/(3(h+1))$ for $j\ge2$ and zero otherwise. First select a face at or below the weighted mean, then enumerate its possible $j$. The selected face must remain fixed.

For $j\ge2$ the restricted cliques lose only $O$, giving $A=z/D,I=A(z-e)$. Only matching contributes to the covered error. Inside $\Omega$ only $O$ can have nonzero $f_0$, of modulus at most $j$. The outside covered part vanishes. Hence $G=v(1+A)^2+z^2+A xz$. For $j\le1$ take $I=0,A=z/(D-x)$ and the original AT2 bound. Use $E=A$ in both cases. A negative integer upper bound excludes that $j$.

## EF7 Keeping the overlap

Let $c$ be the signed negative-clique vector with $c_X=1$, $c'=c-e_X$, and $b$ the signed indicator of exceptional neighbors. The $X$ column of $N$ gives $(\mu-1)\sqrt\alpha=\langle p,b-c'\rangle$. The second vector vanishes at $X$ and has squared norm $d_X+q-1$. Since $\alpha>1/\mu$, Cauchy on the complement yields $\mu-1<d_X+q-1$, hence $q>kg-d$. Put $m=kg,\lambda=m+q-2$. With the restricted vector $Z$ from UB5 put $U=(N+(q-2)I)(c-Z)$ and $v'=Z+U/\lambda$. Now $Z$ lies outside $\Omega$ and $(N+(q-2)I)c$ vanishes on $\Omega$. On $\Omega$, applying $N$ to each restricted column leaves the original ridge column times its restricted degree. Thus $v'_X=0$ and

$$-\langle c',v'\rangle=\sum_i\frac{m_i'}{(m_i'+q-2)\lambda}
\ge\frac{jb_0}{(b_0+q-2)\lambda},\quad
b_0=\lfloor k(D-\min(d_{\rm graph},t-z))\rfloor.$$

The WN4 signs give $\langle b,v'\rangle\ge-dE/\lambda$, where $d$ here bounds the exception count. Use $\beta\in[1/2,1]$ as mixing coefficient. The supports of $b,c'$ are disjoint. The squared norm of $b-(1-\beta)c'-\beta v'$ is therefore bounded by

$$B=d+\frac{2\beta dE}{\lambda}+\beta^2\left(A+\frac{2kI}{\lambda}+\frac{k^2G}{\lambda^2}\right)
+(1-\beta)^2(q-1)-\frac{2\beta(1-\beta)jb_0}{(b_0+q-2)\lambda}.$$

On the first $k$ spectral directions $H$ multiplies by $\lambda/(\lambda_i+q-2)$. Thus $\langle p,c\rangle=\langle p,v'\rangle+\langle(H-P)p,U\rangle/\lambda$. Consequently

$$(\mu-1-\beta)\sqrt\alpha\le\sqrt{B(1-\alpha)}+\beta k\sqrt G\,t_X/\lambda.$$

Here $G$ already bounds a square and $B$ has not been divided by $k$.

## EF8 Endpoints for the spectral mean

Use $y=\sqrt{\mu/m}$ in EF1. For $12\le m\le30$ take $(b,C)=(3/34,8/5)$ through 17, then $(1/30,3/2)$. In both cases $(1+\beta)/m\ge b$. Put $\tau=1/22$. On intervals of length 0.01 from 1 to 1.5 with right endpoint $v$ check $[1+b/v]/(1+v)-\tau/(v-0.01)^2\ge C/4$. From 1.5 multiply by $y^4$ and expand

$$y^5+(-1+b-\tau-C)y^4-by^3+(\tau+2C)y^2-C$$

about 1.5. Coefficients of degrees two through five are positive and the quadratic formed by the lowest three terms has negative discriminant. The mixture.verify routine checks this with fractions. Thus deduct $Ct_X^2+\tau h'$. Use $\alpha>1/\mu$ on the left and complete the square. Failure requires

$$W=m-1-\beta-\frac{\beta^2k^2G}{4C\lambda^2}
<\sqrt{B(m-1+h')}-m\tau h'.$$

If $W>0$ and $(m-1)B<W^2$, the right side at zero is below $W$ and its derivative there is strictly below $m/(2(m-1))-m\tau\le0$. Concavity gives a contradiction. Only the left spectral endpoint $m$ is restricted. The last interval extends to infinity.

## EF9 Integer comparison

The mixture.enough routine checks from the applicable integer lower bound for $q$ in EF5 and EF7 (always at least two) to the dimension cap plus two. The left endpoint is worst for positive inverse powers and $W$. The right endpoint is worst for $q-1$ and the favorable overlap. Scale by $10^{10}$, rounding $A,kI,k^2G,E$ upward first, then positive terms up and overlap down. The program uses hundredths for $m$ and scales $B,W$ by $144\cdot10^{10}$. Thus first check $W_{\rm int}>0$, then $(100m-100)B_{\rm int}\cdot144\cdot10^8<W_{\rm int}^2$. Each interval may try $\beta=6/12,\ldots,12/12$ independently. On failure both halves must pass. If the common-face penalty branch passes separately, use the same face-selection rule throughout its group of $j$ values. Only the single-face integer bounds justified by EF3 enter this comparison.

## EF10 Multiple isolated ridges

Each candidate in net bounds the total exception count for one start. Keep that start throughout the estimate. Let $L\le\ell$, let $p$ be the AV3 proportion lower bound and $n_i$ count neighboring residual faces. Then $\sum n_i\ge phy$. Two ridges in distinct original components in an auxiliary group of size $l$ give net deduction $G\ge n_i+n_j-(R-2)-2(h-l)$, hence total exceptions at most $2y-G-L$. Unconditionally $l\ge1,G\ge-2(h-1)$.

There are $h-a$ original components, largest size $m$, and at most $2a-\max(0,m-2)$ nonisolated ridges. Take $i=h-2a+\max(0,m-2)$ isolated ridges if $i\ge2$. If $pY>Y+7-s_0$, then $py>y+7-s_0$. Let $N_{\max}$ be a largest residual neighbor set. Then $|N_{\max}|\ge py$ by averaging. An isolated ridge in a different group of size $l\le h-1$ would have a neighbor set $N_i$ of size at least $u-2(l-1)\ge s_0+2$ by EF3. Thus

$$|N_i\cap N_{\max}|=|N_i|+|N_{\max}|-|N_i\cup N_{\max}|\ge s_0+2+py-y>9,$$

contrary to the bound for distinct groups. Thus the $i$ selected ridges are in one group. Average over pairs to get

$$G\ge2(ph-h+i)y/i-(R-2)-2(h-i).$$

The slope is at most two. For $h=m+2,a=m-1,m\ge3$ the sizes are exactly $m,1,1$. If the isolated ridges are together use EF3. Otherwise they contribute at most $y+9$ in total. When the large component forms its own group, divide by $w=2m/3$ in AV14 to get $G\ge((ph-1)y-9)/w-4$. If joined by one isolated ridge, that ridge has at least $s_0+2$ neighbors, so the other contributes at most $y+9-s_0-2$. Hence $G\ge((ph-1)y-9+s_0+2)/(w+1)-2$. Here $a\ge2$ permits $\kappa=1/3$. Take the minimum of the three bounds. Slopes are at most $(m+1)/w\le2$.

## EF11 First losses

Let $T$ consist of the $\ell$ vertices of the initial intersection $I$ first lost at single faces. A residual face containing $T$ is neither a first-loss face nor in any corresponding exceptional neighbor set. Deduct two. A common neighbor of two ridges missing $x\in T$ must contain their union minus $x$, of size at least $r+1$. For fixed $x$ at most one such face exists and it misses just one vertex of $I$. Deduct at least one. Thus double counting costs at most $\ell$, canceled by the original $-\ell$. The exception count is at most $2y-n_i-n_j+2(h-l)$.

Two isolated ridges in the same group immediately give $2Y-2s_0$. For two or three in different groups inclusion-exclusion requires $y\ge2s_0+2h-9$ or $y\ge3s_0+4h-27$. With two in different groups and $h\ge3$ the largest remaining count is at least $T(y)=((ph-1)y-9)/(h-2)$. If $T(y)>y+27-2s_0-2h$ at 0 and $Y$, inclusion-exclusion places the third ridge in one of the first two groups. Pair it with that group's isolated ridge in the preceding estimate to get $2y-s_0-T(y)$ of nonnegative slope. Taking the worse of this and the same-group estimate yields the program's $\min(T,s_0)$.

If $m<h$, let $A,B$ be the largest count and the largest outside its original component. Then $phy\le mA+(h-m)B$. Use $A\ge B$ when $2m\le h$ and $A\le y$ otherwise to get $A+B\ge(2-c)y$ with $c=\max(2,h/(h-m))(1-p)$. In one group use $cY+2(h-2)$. In different groups with $c<1$ we get $y\le9/(1-c)$ and use the unconditional EF10 bound.

## EF12 Group with the most neighbors

Restrict to $k=13,14$, $2p>1$. Let the auxiliary group containing the maximum count $M$ have size $l$. Every outside count is at most $y+9-M$. If $(2p-1)y\ge9+h$, then $l>h/2$, since otherwise the total is at most $h(y+9)/2$. The group mean is at least $py+(h-l)((2p-1)y-9)/l\ge py+h-l$. List original components consecutively. If the largest part is at most $l/2$, a cyclic shift by $\lfloor l/2\rfloor$ always crosses parts. Averaging EF11 gives $2(1-p)Y$. The condition holds when $4m\le h+1$, when all parts are pairs and $h\ge6$ ($l$ even), or when EF10 forces all isolated ridges into this group with at least $m$ of them (take $l\ge2$ in the all-isolated case).

For small $y$, an isolated ridge with $(2p-1)s_0\ge9+h$ is already impossible. Otherwise each of the three conditions supplies an original component of size $j\le3$, using $h\le14$ in the first. Write $l'$ for its group size. An isolated ridge gives $n\ge2(h-l')$. For pairs or triples the main routine of mixture.py calls giants.split with $D=k+1$ and internal edge bounds 1, 3. AV6 gives more than $2jw$ cut edges, using $w=(39,25),(47,33)$ for the two successive ranks. Other selected ridges meet at most $4j(l'-j)$ edges, and each ridge gives at most two per residual face. Some $n>w-2(l'-j)\ge2(h-l')$. Starting here gives $G\ge0$, hence $2(9+h)/(2p-1)-L$. The nonnegative deduction itself does not require $2p>1$.

## EF13 Special partitions

For $(h,a,m)=(5,2,2)$ put $P=5py$ and let $s$ be the isolated count. Since $u>54$, checking $P>2y+54-u$ at $Y$ covers the interval. For three separate groups, select the maximum in each. Inclusion-exclusion gives $P\le2y+54-s$ and $s\ge u$, impossible. For a group of four and a singleton, $P\le s+4(y+9-s)$. Cycling the four gives $G\ge(P-s)/2-R\ge(2P-2y-18)/3-R$. For three plus two, $s\ge u-4$ and each outside count is at most $y+9-s$. Pairing with the largest other count in the group gives $G\ge(P-2y-18+3(u-4))/2-R-2$. In the connected case pair the isolated ridge with each other ridge to get $G\ge(P+3(u-8))/4-R+2$. The condition $p\le4/5$ keeps slopes at most two.

For $(6,3,2)$ there are three pairs. In one group cycle to get $G\ge2py-(R-2)$. In separate groups the three maxima give $6py\le2y+54$ and EF12 allows $G\ge0$. For two plus four the smaller group's maximum $s$ satisfies $6py\le2s+4(y+9-s)$. Cycling the four gives $G\ge(6py-2s)/2-R-2\ge(6p-2)y-20-R$. The range $1/3<p\le2/3$ ensures positive division and monotone upper bounds for $2y-G$. Take the maximum over cases and subtract $L$.

## EF14 Coverage of the mixture test

The mixcheck program adds mixture.py to the EF4 traversal. In each AV17 box the lower and upper endpoints of $h$ control selected and residual degree respectively. Shifts at ranks 13, 14, 15 are 3, 4, 4. Initially $1\le h\le k,0\le a\le h-1,\lceil h/(h-a)\rceil\le m\le a+1$. The visit routine skips a rectangle only where $a\ge h$ throughout, bisects failed boxes and enumerates all $m$ at singleton boxes. Use the global maximum designated proportion $\beta$ and enumerate integer counts after fixing $h$. Both halves of a neighbor-proportion interval include the shared endpoint. Classify connected cases by AV28, using the general fourth class for complete graphs with $h=4,5$. Scan each extra loss limit. Every failed required leaf triggers an assertion. Floating square roots suggest positive integer parameters only. The inequalities are checked rationally.

Call row only for fixed $h,a$ with $L=k\cdot\mathrm{need}>0$ bounding $\ell$ below. With fixed $m$ allow any trace-free net budget. One start attaining the bound suffices since after choosing it all $j=0,\ldots,\lfloor\beta_{\rm up}h\rfloor$ and negative clique sizes $q$ are covered. Use $d$ from EF3, $A,I,G,E$ from EF5 and the maximum of two, the EF5 common-extension bound and the integer lower bound from EF7, as in the EF9 test. On failure class three can reselect by EF6, using that choice for every $j$. Successes at different $j$ from different selections cannot be combined. Single-face improvements never feed into the averaged trace bounds.

## EF15 First three pairs

The programs mix13_29, mix14_28 and mix15_28 take their target dimension also as cap, covering $(13,29),(14,28),(15,28)$. By EF14 all twelve spectral bands in each return positive counts. Ranks 13, 14, 15 now retain dimensions 24–28, 24–27 and 26–27 respectively.

## EF16 Rank fifteen

Use mix15_27 at $r=27$ and then mix15_26 at $r=26$. Both cover $14/15$ to infinity and proportions zero to one, with six intervals per band for the first four bands and three per band for the last eight. This completes rank fifteen.

## EF17 Rank fourteen

The lower ratio $25/14$ and cap $R=27$ in mix14_25 cover three dimensions. Then mix14_24 uses $R=24$ and $24/14$. In both, the first spectral band starts at $13/14$ and the last starts at two without upper limit. Each dimension bound applies only to its own branch.

## EF18 Rank thirteen

The shift in mix13_24 is three. The dimension-to-rank ratio is at least $24/13$ and $R=28$ gives $q\le30$, covering the remaining five dimensions. The endpoint script reads the logs from AV18 onward as fractions, covering 45 programs, 57 parameter groups and 2,784 outer intervals. For each rank it checks the starting value, twelve spectral bands, threshold parameters and continuous proportion coverage from zero to one. The dimension caps are checked against the actual arguments at each entry. Reduced fractions in the goal field alone do not determine them.

## End The last twenty-seven pairs

Delete the following inclusive intervals in order. Each cap need only bound the candidate pair under test.

| Step | Rank 13 | Rank 14 | Rank 15 | Remaining |
|---|---|---|---|---|
| After Mid | open 24–32 | open 24–32 | open 24–32 |27|
|LW30| | |24–25|25|
|AV32|32|31–32|31–32|20|
|EF4|30–31|29–30|29–30|14|
|EF15|29|28|28|11|
|EF16| | |26–27|9|
|EF17| |24–27| |5|
|EF18|24–28| | |0|

## Lew Theorem and conclusion

Let $X$ be a finite simplicial complex and $2\le r_0\le\dim X$. Write $m=f_{r_0}(X)$ and work over the reals with the oriented simplices orthonormal. For $1\le\ell\le f_{r_0-1}(X)$ the sum of the largest $\ell$ eigenvalues of $\partial_{r_0}\partial_{r_0}^{\top}$ is at most $m+r_0\ell+\ell(\ell-1)/2$.

Suppose otherwise. G1 gives a violating prefix at fixed face size. First use G4 and P267 to obtain some failure of rank at most 267. Then, in the original dimension, take the first failing rank, minimize family size and maximize spectral sum as in G3. G2 preserves the extremal properties on reduction. The all-ones case is immediate and Graph uses the external theorem for pairs. K1 through K12 exclude the first twelve ranks. D23 and its prerequisites exclude reduced dimensions through 23. High, Mid and End exhaust the remaining possibilities. This contradiction proves the assertion by G1, including the zero padding when $\ell$ exceeds the column count.
