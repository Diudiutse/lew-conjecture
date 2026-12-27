# Rank-five boundary cases

## FB1 Near pairs

Near contacts of a far face come from two omission groups and a single outside triple. Write the group counts $a,c$, each at most three. At least $ac-\min(a,c)$ between-group pairs have distinct labels. For sum above three the ordered possibilities are $(1,3),(2,2),(2,3),(3,3)$ with respective minima 2,2,4,6. Their union determines the triple and the groups determine both omissions, so each pair is unique. Thus $2(D-3z)_+\le\binom t2-b-h$. Deducting $x-3$ edges for a three-contact group in compatible is valid since these form a triangle and any other edge misses some triangle edge. The independent FL2 check only caps contacts available from a star.

Each same-group edge belongs to one ridge. A ridge containing $i\ge2$ near faces of that group is determined by its omitted point and center, admits at most one original clique face and no other group or far face. Its positive triangle profit is at most $\binom{i+[i<p]}3$ for cost $\binom i2$ with $i\le\min(q,p)$. The pack routine uses unbounded bottom-up knapsack. Profit per cost is at most $\min(p,q+1)/3$ for the screen filter. For $q=1$ necessarily $b=0$.

## FB2 Unbounded first degree

Put $x=E-\binom p2$ and $a=y+10$. For $4p\ge a$ use prefix lower bound $p$ and when $4S\ge a$ also $p+S$ where $S$ is the maximum residual positive clique. Without the second constraint set $S=0,k=4$ and otherwise $k=3$. Concavity of the prefix polygon gives weak majorization by the first five values over $p$, optionally $S$ and $k$ copies of $(a-S)/k$. All entries are nonnegative and total increases strictly. Thus both power sums strictly increase. Tail squares are below $W/k$ where
$$W=k(y+2x-S^2)-(a-S)^2.$$
The negative clique block is $2I-J$ so with $W$ based only on the first constraint require $4(j-2)^2<W$. The tail cube sum is at least minus tail squares to power $3/2$, namely $-(\sum_{\rm tail}\lambda^2)^{3/2}$. Eliminating $p^3-p-6\binom p2=6\binom p3$ gives
$$6k^2(B-\binom p3)>k^2(S^3-y-6x)+(a-S)^3-\sqrt{kW^3}.$$
The cost routine floors the radical before subtracting one from the threshold, only relaxing it.

## FB3 Outside size

At fixed $d$ take a subfamily-minimal counterexample. Both upper restrictions persist under passage to subfamilies. FL9 gives $p\ge8,q=g-p\le y-11$ and FL1 $\ell\ge17$. With an edgeless remainder $x=\ell\le2y$ gives $4(y+2x)\le20y<(y+10)^2$ contradicting the square budget. Throughout $11\le y\le19$ we have $4p\ge a$.

The boundary5.py check scans $y=11,\ldots,18$ and $0\le x\le\binom y2+2y$ increasingly. A negative clique includes at most two first-clique faces, so cap $j$ at the smaller of $y+2$ and the FB2 bound. Every other ridge includes at most one original clique face. Use placeholder $p=y+2$ keeping $q=y-11$. The FL2 groups charge at equality with the placeholder cannot trigger. Actual $S$ never exceeds actual $p$ so FB2 is unaffected. For at most 27 faces with $y\ge19$ only $(27,8)$ remains. First use FL6 trial per negative clique size.

For each cut count first list all $S$ satisfying FL2. The screen routine enumerates near count, far edges, near-far edges and between-group edges. Remaining edges lie within groups. Filter by FB1 and FL2–4. The label routine imposes at least a given pair count, so it and goal are nondecreasing with demand, allowing early termination. Use the same $S$ to bound every positive ridge involving far faces since none have first-clique extensions. The original final test required some $S$ to pass the moment comparison. This independent check requires a single $S$ to pass both moment and deletion checks. The nine records of logs/boundary5.json leave no cases.
