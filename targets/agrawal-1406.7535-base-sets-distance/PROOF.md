# Disproof of the Base-Sets Distance Conjecture of Agrawal, Gurjar, Korwar, and Saxena

## 1. Exact Problem Statement and Verbatim Source

**Primary source:** Manindra Agrawal, Rohit Gurjar, Arpita Korwar, and Nitin Saxena, *"Hitting-sets for ROABP and Sum of Set-Multilinear circuits,"* `arXiv:1406.7535v1` (`tools/.arxiv_cache/eprint/1406.7535/deltaDistanceSICOMP.tex`, published in *SIAM Journal on Computing*, 44(3):669–697, 2015, `DOI:10.1137/140975103`), Section 4 (*Sum of constantly many set-multilinear circuits*).

We recall the definitions verbatim from `deltaDistanceSICOMP.tex`:

- **Distance of a partition sequence** (Definition `def:distance`, lines 1324–1329): Let $\mathcal{P}_1, \mathcal{P}_2, \dots, \mathcal{P}_k \in \mathrm{Part}([n])$ be $k$ partitions of $[n]$. Then $\mathrm{d}(\mathcal{P}_1, \mathcal{P}_2, \dots, \mathcal{P}_k) \le \Delta$ if for every $i \in \{2, 3, \dots, k\}$ and every color (part) $Y_1 \in \mathcal{P}_i$, there exist colors $Y_2, \dots, Y_{\Delta'} \in \mathcal{P}_i$ with $\Delta' \le \Delta$ such that $Y_1 \cup Y_2 \cup \dots \cup Y_{\Delta'}$ equals a union of some colors in $\mathcal{P}_j$ for all $j \in [i-1]$. The distance $\mathrm{d}(\mathcal{P}_1, \dots, \mathcal{P}_k)$ is the minimum such positive integer $\Delta$.
- **Restriction to a base set** (lines 1676–1687): For a partition $\mathcal{P} \in \mathrm{Part}([n])$ and a nonempty subset $B \subseteq [n]$, the restricted partition is $\mathcal{P}|_B := \{X \cap B : X \in \mathcal{P},\ X \cap B \neq \emptyset\} \in \mathrm{Part}(B)$, and
  $$d_B(\mathcal{P}_1, \dots, \mathcal{P}_c) := \mathrm{d}(\mathcal{P}_1|_B, \dots, \mathcal{P}_c|_B).$$
- **$m$-base-sets-$\Delta$-distance** (lines 1347–1350, 1587–1597, 1689–1743): A set of $c$ partitions $\{\mathcal{P}_1, \dots, \mathcal{P}_c\} \subseteq \mathrm{Part}([n])$ has *$m$-base-sets-$\Delta$-distance* if there exists a partition of $[n]$ into $m$ nonempty base sets $B_1 \sqcup B_2 \sqcup \dots \sqcup B_m = [n]$ such that for every $t \in [m]$, there exists a permutation $\pi_t \in S_c$ satisfying
  $$d_{B_t}(\mathcal{P}_{\pi_t(1)}, \mathcal{P}_{\pi_t(2)}, \dots, \mathcal{P}_{\pi_t(c)}) \le \Delta.$$

For $c = 2$, Lemma `lem:twoPartitions` (lines 1689–1697) achieves $m < 2\sqrt{n}$ with $\Delta = 1$ (hence $m\Delta = O(\sqrt{n})$), which is shown tight ($m\Delta = \Omega(\sqrt{n})$) in lines 1891–1934. For general $c$, Lemma `lem:cPartitions` (lines 1733–1743) achieves $m < 2^{c-1} n^{1 - 1/2^{c-1}}$ with $\Delta = 1$. Immediately following the $c = 2$ tightness proof, the authors state (lines 1935–1936):

> *"It is not clear if Lemma~\ref{lem:cPartitions} is tight. We conjecture that for any set of partitions, $m \Delta = O(\sqrt{n})$ can be achieved."*

---

## 2. Main Result

We **disprove** this conjecture unconditionally for every constant number of partitions $c \ge 3$ (and a fortiori without any restriction on $c$). Even for $c = 3$, the optimal product $m\Delta$ can be forced arbitrarily close to $n^{2/3}$, and for any fixed $c \ge 3$, arbitrarily close to $n^{1 - 1/c}$.

**Theorem 1 (Disproof of the Base-Sets Distance Conjecture).**
*Let $c \ge 3$ be any fixed integer and let $\varepsilon \in (0, 1 - 1/c)$. There exists a positive integer $n_0 = n_0(c, \varepsilon)$ such that for every integer $n \ge n_0$, there exists a family of $c$ pairwise distinct partitions $\{\mathcal{P}_1, \dots, \mathcal{P}_c\} \subseteq \mathrm{Part}([n])$ for which every $m$-base-sets-$\Delta$-distance decomposition (indeed, every cover of $[n]$ by $m$ subsets of distance at most $\Delta$) satisfies*
$$m \Delta \ge n^{1 - \frac{1}{c} - \varepsilon}.$$

*In particular, taking $c = 3$ and any $\varepsilon \in (0, 1/6)$ yields families of $3$ partitions of $[n]$ forcing $\min(m\Delta) \ge n^{2/3 - \varepsilon} = \omega(\sqrt{n})$, refuting the conjecture $m\Delta = O(\sqrt{n})$ of `arXiv:1406.7535v1` (lines 1935–1936).*

As a concrete two-scale special case for $c = 3$ (combining a single $3$-dimensional grid with a single random $3$-partite $3$-uniform hypergraph), our proof also gives an explicit lower bound $\min(m\Delta) = \Omega\!\left(n^{5/9}/\sqrt{\log_2 n}\right)$ with only $r = 2$ components (Corollary 1 in Section 5).

*(Remark on heterogeneous distances, Section 6.)* In contrast to the uniform parameter $\Delta = \max_{t \in [m]} \Delta_t$ required by the paper's definition of $m$-base-sets-$\Delta$-distance, we also show that for $c = 3$, if each base set $B_t$ is allowed its own distance $\Delta_t$, then every triple of partitions admits a decomposition with $\sum_{t=1}^m \Delta_t \le 9\sqrt{n}$. Thus the obstruction at $c = 3$ arises specifically from coupling multiple incompatible block-size scales under a single uniform distance bound $\Delta$.

---

## 3. Preliminary Lemmas

### Lemma 1 (Monotonicity under Restriction)
*Let $\mathcal{P}_1, \dots, \mathcal{P}_c \in \mathrm{Part}([n])$ and let $\emptyset \neq S \subseteq B \subseteq [n]$. Then*
$$d_S(\mathcal{P}_1, \dots, \mathcal{P}_c) \le d_B(\mathcal{P}_1, \dots, \mathcal{P}_c).$$

**Proof.** Let $\Delta := d_B(\mathcal{P}_1, \dots, \mathcal{P}_c)$. Fix any $i \in \{2, \dots, c\}$ and any color $Y'_1 \in \mathcal{P}_i|_S$. Since $Y'_1 \neq \emptyset$, there is a unique color $Y_1 \in \mathcal{P}_i|_B$ with $Y'_1 = Y_1 \cap S$. By Definition `def:distance` applied to $(\mathcal{P}_1|_B, \dots, \mathcal{P}_c|_B)$, there exist colors $Y_2, \dots, Y_{\Delta'} \in \mathcal{P}_i|_B$ with $\Delta' \le \Delta$ such that
$$U := \bigcup_{a=1}^{\Delta'} Y_a$$
equals a union of some subset $\mathcal{A}_j \subseteq \mathcal{P}_j|_B$ for every $j \in [i-1]$: $U = \bigcup_{X \in \mathcal{A}_j} X$.

Intersecting both identities with $S$ gives
$$U \cap S = \bigcup_{a=1}^{\Delta'} (Y_a \cap S) = \bigcup_{X \in \mathcal{A}_j} (X \cap S) \qquad (\forall j \in [i-1]).$$
Discarding empty intersections and any duplicates on both sides, the distinct nonempty sets among $Y_1 \cap S, \dots, Y_{\Delta'} \cap S$ are distinct colors of $\mathcal{P}_i|_S$ containing $Y'_1 = Y_1 \cap S$, and their count is $\Delta'' \le \Delta' \le \Delta$. For each $j \in [i-1]$, the nonempty sets among $\{X \cap S : X \in \mathcal{A}_j\}$ are colors of $\mathcal{P}_j|_S$ whose union equals $U \cap S$. Hence $d_S(\mathcal{P}_1, \dots, \mathcal{P}_c) \le \Delta$. $\square$

---

### Lemma 2 (Grid Base-Set Bound)
*Let $c \ge 2$ and $L \ge 1$ be integers, and let $V_1 := [L]^c$ be equipped with its $c$ coordinate partitions*
$$\mathcal{P}_j^{(1)} := \big\{ \{x \in [L]^c : x_j = a\} : a \in [L] \big\} \qquad (j \in [c]).$$
*Then for every nonempty subset $S \subseteq [L]^c$ and every permutation $\pi \in S_c$ with $d_S(\mathcal{P}_{\pi(1)}^{(1)}, \dots, \mathcal{P}_{\pi(c)}^{(1)}) \le \Delta$,*
$$|S| \le L \Delta^{c-1}.$$

**Proof.** By symmetry of coordinates, assume without loss of generality that $\pi = \mathrm{id}$, so $d_S(\mathcal{P}_1^{(1)}, \dots, \mathcal{P}_c^{(1)}) \le \Delta$. For each $a \in [L]$, set $S_a := \{x \in S : x_1 = a\}$. We claim $|S_a| \le \Delta^{c-1}$ for every $a \in [L]$.

If $S_a = \emptyset$, the claim is trivial. Otherwise, fix an element $v = (a, v_2, \dots, v_c) \in S_a$, and note that $S_a$ is the unique color of $\mathcal{P}_1^{(1)}|_S$ containing $v$. For each $j \in \{2, \dots, c\}$, let $Y_1 := \{x \in S : x_j = v_j\} \in \mathcal{P}_j^{(1)}|_S$. By Definition `def:distance`, there exist colors $Y_2, \dots, Y_{\Delta'} \in \mathcal{P}_j^{(1)}|_S$ ($\Delta' \le \Delta$) such that $W_j := Y_1 \cup \dots \cup Y_{\Delta'}$ is a union of colors in $\mathcal{P}_r^{(1)}|_S$ for all $r \in [j-1]$. In particular (taking $r = 1$), $W_j$ is a union of colors in $\mathcal{P}_1^{(1)}|_S$. Because $v \in Y_1 \subseteq W_j$ and $S_a \in \mathcal{P}_1^{(1)}|_S$ contains $v$, it follows that $S_a \subseteq W_j$.

Each color $Y_t \in \mathcal{P}_j^{(1)}|_S$ consists of elements sharing a single $j$-th coordinate, so the $j$-th coordinates of elements in $S_a \subseteq W_j$ take at most $\Delta' \le \Delta$ distinct values. Since this holds for every $j \in \{2, \dots, c\}$, while the first coordinate of every element of $S_a$ is fixed to $a$, there are at most $\Delta^{c-1}$ possible $c$-tuples in $S_a$. Summing over $a \in [L]$ gives $|S| = \sum_{a=1}^L |S_a| \le L \Delta^{c-1}$. $\square$

---

### Lemma 3 (Random $c$-Partite $c$-Uniform Hypergraph Base-Set Bound)
*Let $c \ge 2$, $N \ge 9$, and $K \ge c + 2$ be integers such that $K^c \ge N$. There exists a subset $E \subseteq [K]^c$ such that, equipping $E$ with the $c$ coordinate partitions*
$$\mathcal{P}_j := \big\{ \{e \in E : e_j = u\} : u \in [K] \big\} \setminus \{\emptyset\} \qquad (j \in [c]),$$
*both of the following properties hold:*
1. *(Size)* $\frac{1}{2} N \le |E| \le \frac{3}{2} N$;
2. *(Uniform base-set cap)* *For every integer $\Delta \in \{1, 2, \dots, K\}$, every permutation $\pi \in S_c$, and every nonempty subset $S \subseteq E$ satisfying $d_S(\mathcal{P}_{\pi(1)}, \dots, \mathcal{P}_{\pi(c)}) \le \Delta$,*
   $$|S| < 6 \cdot \frac{N \Delta^{c-1}}{K^{c-1}} + 3(c-1) K \log_2(K+1).$$

**Proof.** Set $p := N / K^c \in (0, 1]$, and form a random subset $E \subseteq [K]^c$ by including each $c$-tuple $e \in [K]^c$ independently with probability $p$.

**Step 1: Deterministic template covering.**
Fix an integer $\Delta \in \{1, \dots, K\}$ and a permutation $\pi \in S_c$. For ease of notation, write the argument for $\pi = \mathrm{id}$ (the general permutation is obtained by permuting coordinates by $\pi$). Let $S \subseteq E$ be any nonempty subset with $d_S(\mathcal{P}_1, \dots, \mathcal{P}_c) \le \Delta$.

For each $j \in \{2, \dots, c\}$, define the bipartite graph $G_j(S)$ on the disjoint union $U_1 \sqcup U_j$ of two copies of $[K]$, with edge set
$$E(G_j(S)) := \big\{ (u_1, u_j) \in U_1 \times U_j : \exists e \in S \text{ with } e_1 = u_1 \text{ and } e_j = u_j \big\}.$$
We claim that every connected component $C$ of $G_j(S)$ satisfies $|V(C) \cap U_j| \le \Delta$.
If $C$ has no edges, then $|V(C) \cap U_j| \le 1 \le \Delta$. Otherwise, choose an edge $(u_1^{(0)}, u_j^{(0)}) \in E(C)$ witnessed by some $e^{(0)} \in S$. The color $Y_1 := \{e \in S : e_j = u_j^{(0)}\} \in \mathcal{P}_j|_S$ is nonempty, so by Definition `def:distance` there exist $u_j^{(1)} = u_j^{(0)}, u_j^{(2)}, \dots, u_j^{(\Delta')} \in [K]$ ($\Delta' \le \Delta$) such that
$$W := \bigcup_{t=1}^{\Delta'} \{e \in S : e_j = u_j^{(t)}\}$$
equals a union of colors in $\mathcal{P}_r|_S$ for every $r \in [j-1]$, and in particular is a union of colors in $\mathcal{P}_1|_S$. Put
$$A := \{u_1 \in U_1 : \exists e \in W \text{ with } e_1 = u_1\}, \qquad B := \{u_j^{(1)}, \dots, u_j^{(\Delta')}\} \subseteq U_j.$$
No edge $(u_1, u_j)$ of $G_j(S)$ can cross between $A \cup B$ and its complement: let $e \in S$ witness $(u_1, u_j)$.
- If $u_1 \in A$, then some $e' \in W$ has $e'_1 = u_1 = e_1$, so $e$ and $e'$ lie in the same color of $\mathcal{P}_1|_S$; since $W$ is a union of colors of $\mathcal{P}_1|_S$, we have $e \in W$, and thus $u_j = e_j \in B$.
- If $u_j \in B$, then $e \in W$ by definition of $W$, so $u_1 = e_1 \in A$.

Hence $A \cup B$ is a union of connected components of $G_j(S)$. Since $u_j^{(0)} \in V(C) \cap B$, it follows that $V(C) \subseteq A \cup B$, and therefore $|V(C) \cap U_j| \le |B| \le \Delta' \le \Delta$, proving the claim.

Now let $C_1, \dots, C_r$ be all connected components of $G_j(S)$ containing at least one edge. Since each $C_\ell$ meets $U_j$ in at least one vertex and the sets $V(C_\ell) \cap U_j$ are pairwise disjoint subsets of $[K]$, we have $r \le K$. Define functions $f_j, g_j : [K] \to \{0, 1, \dots, K\}$ by
$$f_j(u_1) := \begin{cases} \ell & \text{if } u_1 \in V(C_\ell) \text{ for some } \ell \in [r], \\ 0 & \text{otherwise}, \end{cases} \qquad g_j(u_j) := \begin{cases} \ell & \text{if } u_j \in V(C_\ell) \text{ for some } \ell \in [r], \\ 0 & \text{otherwise}. \end{cases}$$
Then:
1. For every $\ell \in [K]$, $|g_j^{-1}(\ell)| \le \Delta$ (being $|V(C_\ell) \cap U_j| \le \Delta$ for $\ell \le r$, and $0$ for $\ell > r$).
2. For every $e = (e_1, \dots, e_c) \in S$, the pair $(e_1, e_j)$ is an edge of $G_j(S)$, so $e_1$ and $e_j$ belong to the same non-empty component $C_\ell$ ($\ell \ge 1$), giving $f_j(e_1) = g_j(e_j) \ge 1$.

Applying this construction for all $j \in \{2, \dots, c\}$ (and reintroducing the permutation $\pi \in S_c$), we see that $S$ is contained in $E \cap F$, where $F$ is a deterministic template set of the form
$$F = F_\pi(f_2, \dots, f_c; g_2, \dots, g_c) := \Big\{ e \in [K]^c : \forall j \in \{2, \dots, c\},\ f_j(e_{\pi(1)}) = g_j(e_{\pi(j)}) \ge 1 \Big\}$$
with $|g_j^{-1}(\ell)| \le \Delta$ for all $j \in \{2, \dots, c\}$ and $\ell \in [K]$. For every such template $F$, fixing $u = e_{\pi(1)} \in [K]$ restricts each remaining coordinate $e_{\pi(j)}$ ($j \in \{2, \dots, c\}$) to the set $g_j^{-1}(f_j(u))$ of size at most $\Delta$ (or to $\emptyset$ if $f_j(u) = 0$), so
$$|F| \le \sum_{u \in [K]} \Delta^{c-1} = K \Delta^{c-1}.$$
Moreover, for each fixed $\pi \in S_c$ and $\Delta \in [K]$, the number of tuples of functions $(f_2, \dots, f_c; g_2, \dots, g_c)$ from $[K]$ to $\{0, 1, \dots, K\}$ is $(K+1)^{2(c-1)K}$.

**Step 2: Elementary factorial inequality and union bound.**
First observe that for every integer $M \ge 1$,
$$M! > \left(\frac{M}{3}\right)^M.$$
Indeed, $1! = 1 > 1/3$, and by induction on $M$, since $\binom{M}{k} M^{-k} = \frac{1}{k!} \prod_{t=0}^{k-1}(1 - t/M) \le \frac{1}{k!} \le \frac{1}{2^{k-1}}$ for all $k \ge 1$, we have $(1 + 1/M)^M = 1 + \sum_{k=1}^M \binom{M}{k} M^{-k} \le 1 + \sum_{k=1}^M 2^{-(k-1)} < 3$, so
$$\left(\frac{M+1}{3}\right)^{M+1} = \frac{M+1}{3} \left(1 + \frac{1}{M}\right)^M \left(\frac{M}{3}\right)^M < (M+1) \cdot M! = (M+1)!.$$
Consequently, for any integers $A \ge 0$ and $M \ge 1$, $\binom{A}{M} \le \frac{A^M}{M!} \le \left(\frac{3A}{M}\right)^M$ (trivially if $A < M$).

For each $\Delta \in \{1, \dots, K\}$, define the integer
$$M(\Delta) := \left\lceil 6 \cdot \frac{N \Delta^{c-1}}{K^{c-1}} + 3(c-1) K \log_2(K+1) \right\rceil.$$
For any valid template $F$ (with $|F| \le K \Delta^{c-1}$), if $|E \cap F| \ge M(\Delta)$, then $E$ contains at least one $M(\Delta)$-element subset of $F$. By a union bound over all $\binom{|F|}{M(\Delta)}$ subsets of size $M(\Delta)$, using $K \Delta^{c-1} p = N \Delta^{c-1} / K^{c-1}$ and $M(\Delta) \ge 6 N \Delta^{c-1} / K^{c-1}$,
$$\Pr\big[|E \cap F| \ge M(\Delta)\big] \le \binom{|F|}{M(\Delta)} p^{M(\Delta)} \le \left(\frac{3 |F| p}{M(\Delta)}\right)^{M(\Delta)} \le \left(\frac{3 N \Delta^{c-1}}{K^{c-1} M(\Delta)}\right)^{M(\Delta)} \le 2^{-M(\Delta)}.$$
Since $M(\Delta) \ge 3(c-1) K \log_2(K+1)$, we have $2^{-M(\Delta)} \le (K+1)^{-3(c-1)K}$.

Let $\mathcal{E}_{\mathrm{bad}}$ be the event that there exist $\Delta \in [K]$, $\pi \in S_c$, and a valid template $F$ for $(\Delta, \pi)$ with $|E \cap F| \ge M(\Delta)$. By the union bound over all $K$ values of $\Delta$, $c!$ permutations $\pi$, and at most $(K+1)^{2(c-1)K}$ templates per $(\Delta, \pi)$,
$$\Pr[\mathcal{E}_{\mathrm{bad}}] \le c! \cdot K \cdot (K+1)^{2(c-1)K} \cdot (K+1)^{-3(c-1)K} = c! \cdot K \cdot (K+1)^{-(c-1)K}.$$
Since $c \ge 2$ and $K \ge c + 2$, we have $(c-1)K \ge K$, $(K+1)^2 > 2K$, and $(K+1)^{K-2} \ge (K+1)^c > c^c \ge c!$, so $(K+1)^{(c-1)K} \ge (K+1)^2 (K+1)^{K-2} > 2 K \cdot c!$, whence
$$\Pr[\mathcal{E}_{\mathrm{bad}}] < \frac{1}{2}.$$

**Step 3: Size concentration via Chebyshev's inequality.**
The cardinality $|E|$ is distributed as $\mathrm{Binomial}(K^c, p)$ with mean $\mu = K^c p = N$ and variance $\mathrm{Var}(|E|) = K^c p(1-p) \le N$. By Chebyshev's inequality and $N \ge 9$,
$$\Pr\left[\big||E| - N\big| \ge \frac{N}{2}\right] \le \frac{\mathrm{Var}(|E|)}{(N/2)^2} \le \frac{4}{N} \le \frac{4}{9} < \frac{1}{2}.$$

Therefore,
$$\Pr\left[\mathcal{E}_{\mathrm{bad}} \ \cup \ \left\{\big||E| - N\big| \ge \frac{N}{2}\right\}\right] < \frac{1}{2} + \frac{1}{2} = 1,$$
so there exists a deterministic subset $E \subseteq [K]^c$ satisfying $\frac{1}{2} N \le |E| \le \frac{3}{2} N$ and $|E \cap F| < M(\Delta)$ for every $\Delta \in [K]$, $\pi \in S_c$, and valid template $F$. By Step 1, every nonempty $S \subseteq E$ with $d_S(\mathcal{P}_{\pi(1)}, \dots, \mathcal{P}_{\pi(c)}) \le \Delta$ satisfies $|S| \le |E \cap F| \le M(\Delta) - 1$. Since $|S|$ is an integer and $M(\Delta) = \lceil X \rceil$ implies $M(\Delta) - 1 < X$ for every real $X > 0$, we conclude
$$|S| < 6 \cdot \frac{N \Delta^{c-1}}{K^{c-1}} + 3(c-1) K \log_2(K+1). \quad \square$$

---

## 4. Proof of Theorem 1 (Multi-Scale Construction)

Fix an integer $c \ge 3$ and any $\varepsilon \in (0, 1 - 1/c)$. Set
$$\eta := \frac{\varepsilon}{2} > 0, \qquad \gamma' := 1 - \frac{1}{c} - \eta = 1 - \frac{1}{c} - \frac{\varepsilon}{2} > 0.$$

### Step 1: The Exponent Ladder
Define finite sequences of positive real numbers (rational when $\varepsilon \in \mathbb{Q}$) $\beta_1, \dots, \beta_r$ and $\delta_1, \dots, \delta_r$ inductively as follows:
- Start with $\beta_1 := \frac{1}{c}$ and
  $$\delta_1 := \frac{1 - \frac{1}{c} - \gamma'}{c - 2} = \frac{\eta}{c - 2} > 0.$$
- While $\delta_i < \gamma'$, define
  $$\beta_{i+1} := 1 + \delta_i - \gamma', \qquad \delta_{i+1} := \frac{(c - 1)\beta_{i+1} - \gamma'}{c - 2}.$$

We verify the four exact algebraic properties of this ladder:
1. **Strict growth and finite termination:** For every $i \ge 1$ with $\delta_i < \gamma'$,
   $$(c - 2)\delta_{i+1} = (c - 1)(1 + \delta_i - \gamma') - \gamma' = (c - 1)\delta_i + (c - 1) - c\gamma' = (c - 1)\delta_i + c\eta,$$
   where we used $(c-1) - c\gamma' = c(1 - 1/c - \gamma') = c\eta$. Hence
   $$\delta_{i+1} - \delta_i = \frac{\delta_i + c\eta}{c - 2} > \frac{c\eta}{c - 2} > \eta.$$
   (In closed form, $\delta_{i+1} + c\eta = \frac{c-1}{c-2}(\delta_i + c\eta)$, giving $\delta_i = \left(\frac{(c-1)^{i+1}}{(c-2)^i} - c\right)\eta$ for all $i \ge 1$.) Thus the procedure terminates at a finite integer $r = r(c, \varepsilon) \ge 1$ with $\delta_{r-1} < \gamma' \le \delta_r$ (or $r = 1$ if $\delta_1 \ge \gamma'$).
2. **Valid hypergraph density ($\frac{1}{c} < \beta_i < 1$ for all $2 \le i \le r$):** Since $\delta_{i-1} > 0$ and $\gamma' < 1 - \frac{1}{c}$, we have $\beta_i = 1 + \delta_{i-1} - \gamma' > 1 - (1 - 1/c) = \frac{1}{c}$. Since $\delta_{i-1} < \gamma'$, we have $\beta_i = 1 + (\delta_{i-1} - \gamma') < 1$.
3. **Range containment ($\min(\delta_i, \gamma') \le \beta_i$ for all $2 \le i \le r$):** Rearranging $(c-2)\delta_i = (c-1)\beta_i - \gamma'$ yields
   $$(c - 2)(\beta_i - \delta_i) = \gamma' - \beta_i.$$
   - If $\beta_i \le \gamma'$, then $\beta_i - \delta_i \ge 0$, so $\min(\delta_i, \gamma') = \delta_i \le \beta_i$.
   - If $\beta_i > \gamma'$, then $\beta_i - \delta_i < 0$, so $\delta_i > \beta_i > \gamma'$, and hence $\min(\delta_i, \gamma') = \gamma' < \beta_i$.
4. **Exact exponent identities:** For every $i \in \{2, \dots, r\}$,
   $$(c - 1)\beta_i - (c - 2)\delta_i = \gamma' \qquad \text{and} \qquad 1 + \delta_{i-1} - \beta_i = \gamma'.$$

### Step 2: Construction of the $c$ Partitions on $[n]$
Let $n$ be any integer satisfying
$$n \ge \max\Big(6r,\ 2r \cdot \max\big(9,\ (c + 2)^c\big)\Big),$$
and set $N_0 := \lfloor n / (2r) \rfloor$. Since $n \ge 6r$, we have $\frac{n}{2r} - \frac{n}{3r} = \frac{n}{6r} \ge 1$, so
$$\frac{n}{3r} \le N_0 \le \frac{n}{2r}, \qquad \text{and} \qquad N_0 \ge \max\big(9,\ (c+2)^c\big).$$

Construct pairwise disjoint sets $V_1, V_2, \dots, V_r$ equipped with $c$ partitions each:
- **Scale $1$:** Let $L := \lfloor N_0^{1/c} \rfloor$. Since $N_0 \ge (c+2)^c$, we have $L \ge c + 2 \ge 5$, so $L > N_0^{1/c} - 1 \ge \frac{1}{2} N_0^{1/c}$ and $|V_1| = L^c \le N_0$. Put $V_1 := [L]^c$ with coordinate partitions $\mathcal{P}_1^{(1)}, \dots, \mathcal{P}_c^{(1)}$ as in Lemma 2.
- **Scales $i \in \{2, \dots, r\}$:** Set $K_i := \lceil N_0^{\beta_i} \rceil$. Since $\beta_i > 1/c$, we have $K_i \ge N_0^{\beta_i} > N_0^{1/c} \ge c + 2$ and $K_i^c > N_0$. Applying Lemma 3 with parameters $(c, N_0, K_i)$ yields a deterministic set $V_i := E_i \subseteq [K_i]^c$ equipped with coordinate partitions $\mathcal{P}_1^{(i)}, \dots, \mathcal{P}_c^{(i)}$ satisfying:
  - $\frac{1}{2} N_0 \le |V_i| \le \frac{3}{2} N_0$;
  - for all $\Delta \in \{1, \dots, K_i\}$, all $\pi \in S_c$, and all nonempty $S \subseteq V_i$ with $d_S(\mathcal{P}_{\pi(1)}^{(i)}, \dots, \mathcal{P}_{\pi(c)}^{(i)}) \le \Delta$,
    $$|S| < 6 \cdot \frac{N_0 \Delta^{c-1}}{K_i^{c-1}} + 3(c-1) K_i \log_2(K_i + 1).$$

Observe that the combined cardinality $n' := \sum_{i=1}^r |V_i|$ satisfies
$$n' \le N_0 + (r - 1) \cdot \frac{3}{2} N_0 < \frac{3r}{2} N_0 \le \frac{3r}{2} \cdot \frac{n}{2r} = \frac{3}{4} n < n.$$
Let $D$ be a disjoint set of $n - n' \ge 1$ dummy elements, and identify $[n] = V_1 \sqcup V_2 \sqcup \dots \sqcup V_r \sqcup D$. For each $j \in [c]$, define the global partition $\mathcal{P}_j \in \mathrm{Part}([n])$ as the disjoint union of the component partitions together with singletons on $D$:
$$\mathcal{P}_j := \mathcal{P}_j^{(1)} \sqcup \mathcal{P}_j^{(2)} \sqcup \dots \sqcup \mathcal{P}_j^{(r)} \sqcup \big\{ \{d\} : d \in D \big\}.$$
Because $L \ge 5 \ge 2$, the coordinate partitions $\mathcal{P}_1^{(1)}, \dots, \mathcal{P}_c^{(1)}$ on $V_1 = [L]^c$ are pairwise distinct, and therefore $\mathcal{P}_1, \dots, \mathcal{P}_c$ are $c$ pairwise distinct partitions of $[n]$. Moreover, for every $i \in [r]$ and $j \in [c]$, $\mathcal{P}_j|_{V_i} = \mathcal{P}_j^{(i)}$.

### Step 3: Universal Lower Bound on $m\Delta$
Let $B_1, \dots, B_m \subseteq [n]$ be any collection of $m \ge 1$ subsets covering $[n]$ (in particular, any partition into $m$ base sets) such that for each $t \in [m]$ there exists $\pi_t \in S_c$ with $d_{B_t}(\mathcal{P}_{\pi_t(1)}, \dots, \mathcal{P}_{\pi_t(c)}) \le \Delta$. By Lemma 1, for every $i \in [r]$ and every $t \in [m]$ with $B_t \cap V_i \neq \emptyset$,
$$d_{B_t \cap V_i}(\mathcal{P}_{\pi_t(1)}^{(i)}, \dots, \mathcal{P}_{\pi_t(c)}^{(i)}) \le \Delta.$$

We analyze every positive integer $\Delta \ge 1$ across three exhaustive regimes:

- **Regime 1: $1 \le \Delta \le N_0^{\delta_1}$.**
  By Lemma 2, $|B_t \cap V_1| \le L \Delta^{c-1}$ for every $t \in [m]$ (trivially if $B_t \cap V_1 = \emptyset$). Summing over $t \in [m]$ yields $L^c = |V_1| \le \sum_{t=1}^m |B_t \cap V_1| \le m L \Delta^{c-1}$, so $m \ge L^{c-1} / \Delta^{c-1}$. Using $L \ge \frac{1}{2} N_0^{1/c}$ and $(c-2)\delta_1 = 1 - \frac{1}{c} - \gamma'$,
  $$m \Delta \ge \frac{L^{c-1}}{\Delta^{c-2}} \ge \frac{2^{-(c-1)} N_0^{1 - 1/c}}{N_0^{(c-2)\delta_1}} = 2^{-(c-1)} N_0^{\gamma'}.$$

- **Regime 2: $N_0^{\delta_{i-1}} \le \Delta \le \min(N_0^{\delta_i}, N_0^{\gamma'})$ for some $i \in \{2, \dots, r\}$.**
  By Property 3 of Step 1, $\min(\delta_i, \gamma') \le \beta_i$, so $\Delta \le N_0^{\beta_i} \le K_i$, and hence $\Delta \in \{1, \dots, K_i\}$. Moreover, since $N_0^{\beta_i} \ge 1$ and $N_0 \ge 9$, we have $N_0^{\beta_i} \le K_i \le 2 N_0^{\beta_i}$ and $K_i + 1 \le 3 N_0^{\beta_i} < 3 N_0 < N_0^2$, so $\log_2(K_i + 1) < 2 \log_2 N_0$.

  Applying Lemma 3 to $S = B_t \cap V_i$ (and noting the bound is trivial if $B_t \cap V_i = \emptyset$), every $t \in [m]$ satisfies
  $$|B_t \cap V_i| < 6 \cdot \frac{N_0 \Delta^{c-1}}{K_i^{c-1}} + 3(c-1) K_i \log_2(K_i + 1) \le 6 \cdot \frac{N_0 \Delta^{c-1}}{N_0^{(c-1)\beta_i}} + 12(c-1) N_0^{\beta_i} \log_2 N_0.$$
  Dividing by $\Delta$ and using $\Delta \le N_0^{\delta_i}$, $\Delta \ge N_0^{\delta_{i-1}}$, and Property 4 of Step 1 ($(c-1)\beta_i - (c-2)\delta_i = \gamma'$ and $\beta_i - \delta_{i-1} = 1 - \gamma'$),
  $$\frac{|B_t \cap V_i|}{\Delta} < 6 \cdot \frac{N_0 \cdot N_0^{(c-2)\delta_i}}{N_0^{(c-1)\beta_i}} + 12(c-1) \frac{N_0^{\beta_i} \log_2 N_0}{N_0^{\delta_{i-1}}} = \big(6 + 12(c-1)\log_2 N_0\big) N_0^{1 - \gamma'}.$$
  Because $N_0 \ge 9$, $\log_2 N_0 > 3$, so $6 + 12(c-1)\log_2 N_0 < (12c - 10)\log_2 N_0 < 12c \log_2 N_0$. Summing over $t \in [m]$ and using $|V_i| \ge \frac{1}{2} N_0$ gives
  $$\frac{1}{2} N_0 \le |V_i| \le \sum_{t=1}^m |B_t \cap V_i| < m \Delta \cdot 12c \cdot N_0^{1 - \gamma'} \log_2 N_0,$$
  and therefore
  $$m \Delta > \frac{N_0^{\gamma'}}{24c \log_2 N_0}.$$

- **Regime 3: $\Delta > N_0^{\gamma'}$.**
  Since $m \ge 1$, trivially $m \Delta > N_0^{\gamma'}$.

Because $\delta_r \ge \gamma'$, the intervals $[1, N_0^{\delta_1}]$, $[N_0^{\delta_{i-1}}, \min(N_0^{\delta_i}, N_0^{\gamma'})]$ ($2 \le i \le r$), and $(N_0^{\gamma'}, \infty)$ cover all positive integers $\Delta \ge 1$. Combining all three regimes and using $\frac{n}{3r} \le N_0 < n$ yields the explicit non-asymptotic lower bound
$$m \Delta \ge \min\!\left(2^{-(c-1)},\ \frac{1}{24c \log_2 n}\right) \left(\frac{n}{3r}\right)^{1 - \frac{1}{c} - \frac{\varepsilon}{2}}.$$
Finally, writing $\gamma' = (1 - \frac{1}{c} - \varepsilon) + \frac{\varepsilon}{2}$, we have
$$\min\!\left(2^{-(c-1)},\ \frac{1}{24c \log_2 n}\right) (3r)^{-(1 - \frac{1}{c} - \frac{\varepsilon}{2})} \cdot n^{\frac{\varepsilon}{2}} \xrightarrow[n \to \infty]{} \infty,$$
so there exists $n_0 = n_0(c, \varepsilon)$ such that for every integer $n \ge n_0$,
$$m \Delta \ge n^{1 - \frac{1}{c} - \varepsilon}. \quad \square$$

---

## 5. Two-Scale Concrete Corollary for $c = 3$

To highlight the mechanism in its simplest form, taking just $r = 2$ components for $c = 3$ already breaks the $O(\sqrt{n})$ barrier polynomially with exponent $5/9$:

**Corollary 1 (Two-Scale $c = 3$ Lower Bound).**
*For every integer $n \ge 500$, there exist $3$ pairwise distinct partitions of $[n]$ such that every $m$-base-sets-$\Delta$-distance decomposition satisfies*
$$m \Delta \ge \frac{1}{135} \cdot \frac{n^{5/9}}{\sqrt{\log_2 n}}.$$

**Proof.** Set $N_0 := \lfloor n / 4 \rfloor \ge 125 = 5^3$, $L := \lfloor N_0^{1/3} \rfloor \ge 5$ (so $L > N_0^{1/3} - 1 \ge \frac{1}{2} N_0^{1/3}$), and $K := \lceil N_0^{5/9} \rceil$. Since $125^5 = 30{,}517{,}578{,}125 > 20{,}661{,}046{,}784 = 14^9$, we have $K \ge 15 > 5 = c + 2$, $K^3 \ge N_0^{5/3} > N_0$, $K \le 2 N_0^{5/9}$, and $K + 1 \le 3 N_0^{5/9} < 3 N_0 < N_0^2$, so $\log_2(K+1) < 2\log_2 N_0$. Take $V_1 = [L]^3$ (Lemma 2), $V_2 = E \subseteq [K]^3$ from Lemma 3 with $(c=3, N_0, K)$, and pad with $n - (|V_1| + |V_2|) \ge n - \frac{5}{2} N_0 \ge \frac{3}{8} n$ dummy singletons.

Set the crossover threshold $\Delta_* := N_0^{1/9} \sqrt{\log_2 N_0}$. Writing $k := \lfloor \log_2 N_0 \rfloor \ge 6$ (as $N_0 \ge 125 > 2^6$), we have $(k+1)^9 < 2^{8k}$ (true at $k = 6$, since $7^9 = 40{,}353{,}607 < 2^{48}$, and preserved by induction since $((k+2)/(k+1))^9 \le (8/7)^9 < 4 < 2^8$). Hence $\log_2 N_0 < k + 1 < 2^{8k/9} \le N_0^{8/9}$, so $\Delta_* < N_0^{5/9} \le K$.
- If $1 \le \Delta \le \Delta_*$: Lemma 2 on $V_1$ gives
  $$m \Delta \ge \frac{L^2}{\Delta} \ge \frac{\frac{1}{4} N_0^{2/3}}{N_0^{1/9} \sqrt{\log_2 N_0}} = \frac{1}{4} \cdot \frac{N_0^{5/9}}{\sqrt{\log_2 N_0}}.$$
- If $\Delta_* < \Delta \le K$: Lemma 3 on $V_2$ gives for every $t \in [m]$,
  $$\frac{|B_t \cap V_2|}{\Delta} < 6 \frac{N_0 \Delta}{K^2} + \frac{6 K \log_2(K+1)}{\Delta} \le 6 \frac{N_0}{K} + \frac{24 N_0^{5/9} \log_2 N_0}{N_0^{1/9}\sqrt{\log_2 N_0}} \le (6 + 24\sqrt{\log_2 N_0}) N_0^{4/9} < 27 N_0^{4/9}\sqrt{\log_2 N_0},$$
  since $N_0 \ge 125 > 2^4$ implies $\sqrt{\log_2 N_0} > 2$ and thus $6 < 3\sqrt{\log_2 N_0}$. Summing over $t \in [m]$ and using $|V_2| \ge \frac{1}{2} N_0$ gives
  $$m \Delta > \frac{N_0^{5/9}}{54 \sqrt{\log_2 N_0}}.$$
- If $\Delta > K$: trivially $m \Delta > K \ge N_0^{5/9}$.

In all cases, $m \Delta \ge \frac{1}{54} \frac{N_0^{5/9}}{\sqrt{\log_2 N_0}}$. For $n \ge 500$, $5 N_0 > 5(\frac{n}{4} - 1) = \frac{5}{4} n - 5 > n$, so $N_0 > n / 5$, while $N_0 < n$. Moreover, $5^5 = 3{,}125 < 1{,}953{,}125 / 512 = (5/2)^9$, so $5^{5/9} < 5/2$ and $54 \cdot 5^{5/9} < 135$. Therefore
$$m \Delta \ge \frac{1}{135} \cdot \frac{n^{5/9}}{\sqrt{\log_2 n}}. \quad \square$$

---

## 6. Remark: Why Uniform $\Delta$ Is Essential (Heterogeneous Upper Bound at $c = 3$)

It is natural to ask why the conjecture $m\Delta = O(\sqrt{n})$ fails already at $c = 3$ despite $c = 2$ satisfying $m\Delta = O(\sqrt{n})$. The obstruction is strictly tied to the paper's uniform distance parameter $\Delta = \max_{t \in [m]} \Delta_t$ (Definition at lines 1587–1597 and Theorem `thm:baseSetsHS` at lines 1654–1660). If one relaxes the model to allow each base set $B_t$ its own distance $\Delta_t := \min_{\pi \in S_3} d_{B_t}(\mathcal{P}_{\pi(1)}, \mathcal{P}_{\pi(2)}, \mathcal{P}_{\pi(3)})$ and measures the heterogeneous sum $\sum_{t=1}^m \Delta_t$ (which still yields a $(nk)^{O((\sum_t \Delta_t)\log n)}$-time hitting set by the hybrid product $\prod_{t=1}^m |\mathcal{H}_t|$ in Lemma `lem:baseSets`), then $c = 3$ *does* satisfy an $O(\sqrt{n})$ bound:

**Proposition 1 (Heterogeneous Distance Bound for $c = 3$).**
*For any three partitions $\mathcal{P}_1, \mathcal{P}_2, \mathcal{P}_3 \in \mathrm{Part}([n])$, there exists a partition $[n] = B_1 \sqcup \dots \sqcup B_m$ such that*
$$\sum_{t=1}^m \min_{\pi \in S_3} d_{B_t}(\mathcal{P}_{\pi(1)}, \mathcal{P}_{\pi(2)}, \mathcal{P}_{\pi(3)}) \le 9\sqrt{n}.$$

**Proof.** Call a color $X \in \mathcal{P}_j$ *heavy* if $|X| \ge \sqrt{n}$, and *light* if $|X| < \sqrt{n}$. Each $\mathcal{P}_j$ has at most $\lfloor \sqrt{n} \rfloor$ heavy colors. Define three disjoint sets:
- $A_1 := \{x \in [n] : \mathrm{color}_2(x) \text{ and } \mathrm{color}_3(x) \text{ are heavy}\}$,
- $A_2 := \{x \in [n] \setminus A_1 : \mathrm{color}_1(x) \text{ and } \mathrm{color}_3(x) \text{ are heavy}\}$,
- $A_3 := \{x \in [n] \setminus (A_1 \cup A_2) : \mathrm{color}_1(x) \text{ and } \mathrm{color}_2(x) \text{ are heavy}\}$.

For $A_1$ (if nonempty), both $\mathcal{P}_2|_{A_1}$ and $\mathcal{P}_3|_{A_1}$ have at most $\lfloor \sqrt{n} \rfloor$ colors, so taking the entire set $A_1$ as a single base set in the order $(\mathcal{P}_1, \mathcal{P}_2, \mathcal{P}_3)$ satisfies Definition `def:distance` with $\Delta_1 \le \lfloor \sqrt{n} \rfloor$ (since for $i \in \{2, 3\}$, the union of all colors of $\mathcal{P}_i|_{A_1}$ equals $A_1$, which is a union of all colors in $\mathcal{P}_j|_{A_1}$ for $j < i$). Symmetrically, $A_2$ under $(\mathcal{P}_2, \mathcal{P}_1, \mathcal{P}_3)$ and $A_3$ under $(\mathcal{P}_3, \mathcal{P}_1, \mathcal{P}_2)$ each form a single base set of distance at most $\lfloor \sqrt{n} \rfloor$.

Every remaining element $x \in R := [n] \setminus (A_1 \cup A_2 \cup A_3)$ belongs to a light color in at least two of $\mathcal{P}_1, \mathcal{P}_2, \mathcal{P}_3$. Partition $R = R_{12} \sqcup R_{13} \sqcup R_{23}$ so that on $R_{ab}$ ($1 \le a < b \le 3$), every element belongs to a light color (size $\le \lceil \sqrt{n} \rceil - 1$) in both $\mathcal{P}_a$ and $\mathcal{P}_b$. Whenever $R_{ab} \neq \emptyset$ (which forces $n \ge 2$), the conflict graph on $R_{ab}$ connecting distinct $u, v \in R_{ab}$ whenever $\mathrm{color}_a(u) = \mathrm{color}_a(v)$ or $\mathrm{color}_b(u) = \mathrm{color}_b(v)$ has maximum degree at most $2(\lceil \sqrt{n} \rceil - 2)$. By greedy coloring, $R_{ab}$ partitions into at most $2\lceil \sqrt{n} \rceil - 3 < 2\sqrt{n} - 1 < 2\sqrt{n}$ independent sets $I$. On each independent set $I$, both $\mathcal{P}_a|_I$ and $\mathcal{P}_b|_I$ are discrete (all-singleton) partitions, so letting $\{c\} = \{1, 2, 3\} \setminus \{a, b\}$, we have $\mathcal{P}_a|_I = \mathcal{P}_b|_I \preceq \mathcal{P}_c|_I$, giving $d_I(\mathcal{P}_a, \mathcal{P}_b, \mathcal{P}_c) = 1$.

Summing distances over the at most $3$ heavy base sets and at most $3 \cdot 2\sqrt{n}$ light base sets gives $\sum_{t=1}^m \Delta_t \le 3\sqrt{n} + 6\sqrt{n} = 9\sqrt{n}$. $\square$

This contrast explains why single-scale counterexamples could never refute the conjecture at $c = 3$, and why combining incompatible scales (where one component forces large $m$ at small $\Delta$ while another forces large $m$ up to much larger $\Delta$) is both necessary and sufficient to refute the uniform $m\Delta = O(\sqrt{n})$ conjecture.
