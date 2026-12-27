# Nine omitted faces at rank six

## OM1 Two types of cross columns

By G3 and K1–5 assume first failure at rank six. Choose a vertex present in some but not all faces. Use G2 to raise to dimension fifteen and take all faces omitting it, or to fourteen and take a single component of those faces. This gives the small block $B$ of $t$ faces and remaining principal block $L=D^\top D-14I$ of size $s$, where $D$ is the link boundary or remaining-family boundary respectively. Absence of common vertices is used only before lifting. Ridges of degree greater than one come from original ridges by adding all new vertices. In the cross block $C$ only rows indexed by faces containing the chosen vertex can be nonzero. A small-block face $F$ has size $n=16$ or 15. Let the deletion set supporting its cross column have size $h$. Write $\delta=h-8,H=C^\top C,U=DC,K=U^\top U$. Then
$$H_{FF}=h,\quad K_{FF}=h(n-h)+(16-n)h=64-\delta^2.$$
Indeed a further deletion survives exactly when one deleted vertex was selected and one was not. The second type has $h$ additional terms from deleting the cut vertex. For nonadjacent faces the $H$ entry vanishes and $K$ has at most one shared coordinate. At adjacency the $H$ entry has modulus at most one. Shared $K$ terms must delete the vertex unique to $F$. If selected there are at most $n-h+(16-n)$ choices, and if unselected at most $h$. Thus the modulus is at most $8+|\delta|$. LL1 and DF3 with effective dimension fifteen exclude $t\le5$, leaving six through eight.

## OM2 Small principal block

Suppose $s\le100$. Apply a unit upper triangular congruence to $N-zI$ with top-right block $uC$, taking $u=1/(z+12),z\ge5$. The first block stays fixed. The new cross block is $uV=u(L+12I)C$ and the bottom diagonal block gains $uH+u^2(K-2H)$. This increment increases in semidefinite order for $u$ in $[0,1/17]$. At fixed diagonal blocks the Ky Fan sum is even and convex in the cross multiplier. Therefore as in LL6 use inertia and nullity correspondence at each of the first six eigenvalues and telescope. The first six sum is bounded by that of the transformed matrix at $u=1/17$.

On the support of column $C_F$, $L$ acts as $(2-h)C_F$ by the common-union negative clique. Outside its support a face omitting the cut vertex has no relevant neighbor. One containing it and touching this support comes from $F$ by deleting two vertices and adding the cut vertex and an outside vertex. It has at most two support neighbors. If both occur, their common-ridge positive triangle and the original negative triangle give cancellation. Thus $\|V_F\|^2\le h(14-h)^2+100-h$. The bottom diagonal increment is $d=h(31-h)/289$ and the resulting off-diagonal modulus is at most $1+1/17+18/289$. In the LI2 exterior calculation bound the variance of the diagonal increments by the mean squared deviation from $16/25$. Put $x=1+\binom{6-j}2/t$. It suffices to check
$$4x(x+j-1-d)\ge(d-16/25)^2+4(h(14-h)^2+100-h)/289+(t-1)(324/289)^2.$$
Averaging over the columns puts the LI2 radical bound at most $x$, excluding this case.

## OM3 Large principal block

Suppose $s\ge101$. Use the fixed-parameter LL1 inertia estimate with $p=19$, first block $DD^\top-14I$, cross block $U/\sqrt p$ and exterior $B+H/p$. The first block has the positive spectrum of $L$. LT4 bounds original maximum degree by $s/2+4$ and Inv2 bounds the first value by $s/2+8$. For the LL5 parameter $q$ use
$$x_1=s/2+8,\quad x_2=s+2q-g(q)-x_1,\quad x_3=\cdots=x_6=q,$$
since $2q-g\le1,x_2-q\ge s/2-18\ge32$. Arrange the projection weights $w_i$ of exterior directions $\eta_i$ in descending order. Summation by parts bounds the first contribution by $\sum(1-w_i)x_{7-i}$. For fixed directions and weights this is piecewise affine, so check only $q=j=1,\ldots,5$. Subtracting the sum of the $x_i$ leaves budget $t+\binom{6-j}2$.

Set the first four $\gamma_i$ to a positive $\gamma$ and add 32 to the last two. Let $z_i=\gamma/\gamma_i,Q=\sum w_i\eta_i\eta_i^\top,R=\sum z_i\eta_i\eta_i^\top,D_0=\operatorname{tr}R,\rho_F=R_{FF}$. Bound cross terms by $\gamma_i w_i(1-w_i)+\|U\eta_i\|^2/(p\gamma_i)$. Since $\gamma_i-x_{7-i}\le\gamma-j$, the remaining contribution is at most
$$a\operatorname{tr}Q-\sum\gamma_i w_i^2+\operatorname{tr}(WQ)+(\operatorname{tr}(KR)+\gamma\sum\delta_F Q_{FF})/(p\gamma),$$
where $a=\gamma+1-j+8/p$ and $W$ is the off-diagonal part of the exterior block. Weighted Cauchy gives $\sum Q_{FF}^2/\rho_F\le\sum w_i^2/z_i$, taking zero for terms with zero denominator.

## OM4 Noncomplete graph

If a largest clique has size $l\ge3$, by Sign it has a common intersection or a common union. An outside face touches at most two members or it could join the clique. Thus at least $(t-l)(l-2)\ge t-3$ pairs are nonadjacent. In the triangle-free case sum endpoint degree sums over the edges and use Cauchy to bound edges by $t^2/4$, also sufficient. Put $e=t(t-1)-2(t-3)$. In the pairing of $K$ with $R$ use OM1. The constant part off the diagonal is at most
$$\sqrt{(63e+t(t-1))(\sum z_i^2-D_0^2/t)}$$
by Frobenius Cauchy and the diagonal square lower bound. For the absolute deviations use $\sum_{G\ne F}R_{FG}^2\le\rho_F(1-\rho_F)$ rowwise, obtaining at most $\sum(\rho_F\delta_F^2+(t-1)(1-\rho_F))/2$. Complete squares in the remaining negative half-quadratic against the OM3 linear deviation, costing $\gamma\sum\gamma_iw_i^2/2$. Write $K_*$ for the radical above plus $64D_0+(t-1)(t-D_0)/2$. With $\beta=1-1/(2p)$, completing squares in $Q$ gives the upper bound
$$K_* /(p\gamma)+(ta^2+e(1+1/p)^2)/(4\beta\gamma).$$

## OM5 Complete graph

For a negative clique use $R\le I$ to obtain $\operatorname{tr}(KR)\le64t-\sum\rho_F\delta_F^2$. In a positive clique the coordinates of $U$ retaining a private vertex belong to one column only. There are at most $n-1+16-n$ other entries per column, relaxed to sixteen. Count the Gram diagonal for private rows exactly and use $R\le I$ for the remaining Gram matrix. Thus the constant above can be replaced by $64D_0+16(t-D_0)$. Denote the corresponding constant by $K_*$. Complete squares with the full negative quadratic, now taking $\beta=1-1/(4p)$. The off-diagonal part of $H$ has norm at most $t-1$. The ordered eigenvalues $\lambda_i$ of $B-I$ come from $\pm(J-I)$. Use Ky Fan for descending weights and then relax the ordering individually to obtain
$$K_* /(p\gamma)+\sum_i\max_{0\le w\le1}((a+\lambda_i+(t-1)/p)w-\beta\gamma_iw^2).$$

## OM6 Nine-face certificate

The program omit15.py checks five by gap and 306 cases by small. In big, for noncomplete graphs, positive cliques and negative cliques respectively use $4\gamma=(16,16,17,19,21),(18,18,20,21,22),(18,18,18,18,18)$. In each group run $t$ from six through eight, clipping the parabola vertex to the unit interval. Round the noncomplete radical upward on the $10^{-12}$ grid. Every least margin in logs/omit15.json is strictly positive. Thus at rank six through dimension fifteen each partially present vertex misses at least nine faces, and through dimension fourteen every omitted component also contains at least nine.
