# Proof: Extension of `th:MaxTM`, `th:red`, and Auxiliary Graphs to Color Demands (`arXiv:2611.34107v1` §7)

We resolve the open problem in Section 7 (*Conclusion*) of Cohen, Manoussakis, Pham, and Tuza (`arXiv:2611.34107v1`, `redaction-article.tex`, line 2104): extending Theorem 3.4 (`th:MaxTM`), Theorem 4.4 (`th:red`), and the auxiliary graphs $G'$ and $H$ to general vertex-color demands $k_\eta \ge 1$ ($\eta \in \Cols$).

Let $G^c = (V, E)$ be a simple vertex-colored graph with $n = |V|$, $m = |E|$, color set $\Cols$, coloring $c : V \to \Cols$, and integer demands $k_\eta \ge 1$ for every $\eta \in \Cols$. Write $\mu_M(\eta) := |V(M) \cap c^{-1}(\eta)|$ for the multiplicity of $\eta$ in a matching $M$. Following Section 7 (`L2104`), relative to $M$ and $\mathbf{k} = (k_\eta)_{\eta \in \Cols}$, a color $\eta$ is:
- **missing** if $\mu_M(\eta) < k_\eta$,
- **critical** if $\mu_M(\eta) = k_\eta$,
- **redundant** if $\mu_M(\eta) > k_\eta$.

Define the **$\mathbf{k}$-demand satisfaction** of $M$ by
$$\Phi_{\mathbf{k}}(M) := \sum_{\eta \in \Cols} \min\bigl(\mu_M(\eta),\, k_\eta\bigr), \qquad \text{and profile } \pi_{\mathbf{k}}(M) := \bigl(\min(\mu_M(\eta), k_\eta)\bigr)_{\eta \in \Cols}.$$
A matching $M$ is **$\mathbf{k}$-tropical** if $\mu_M(\eta) \ge k_\eta$ for all $\eta \in \Cols$ (equivalently $\Phi_{\mathbf{k}}(M) = \sum_{\eta \in \Cols} k_\eta$). When $k_\eta = 1$ for all $\eta$, $\Phi_{\mathbf{k}}(M) = |\colset{M}|$ and $\pi_{\mathbf{k}}(M)$ determines $\colset{M}$.

---

## 1. Failure of the Original Theorems and Auxiliary Graphs for $k_\eta \ge 2$

1. **Failure of critical-only relay chains (`th:MaxTM`):** Let $V = \{a_1, x, b_2, c_2, e_3, f_3\}$ with colors $c(a_1) = 1$, $c(b_2) = c(c_2) = 2$, $c(x) = c(e_3) = c(f_3) = 3$, demands $k_1 = 1, k_2 = 2, k_3 = 1$, and edges $E = \{a_1 x, x b_2, c_2 e_3, e_3 f_3\}$. The matching $M = \{x b_2, e_3 f_3\}$ is maximum ($|M| = 2$) with $\mu_M = (0, 1, 3)$ and $\Phi_{\mathbf{k}}(M) = 0 + 1 + 1 = 2$, while $N = \{a_1 x, c_2 e_3\}$ is a maximum matching with $\mu_N = (1, 1, 2)$ and $\Phi_{\mathbf{k}}(N) = 1 + 1 + 1 = 3 > 2$. Notice that **no color is critical** in $M$ ($\mu_M(\eta) \neq k_\eta$ for all $\eta \in \{1,2,3\}$). Hence no chain using only critical relays exists (a single path starting at $a_1$ cannot end at a redundant color in $M$ without crossing $b_2$, which has covered-yet-missing color $2$), whereas the $2$-path chain $(P_1, P_2) = (a_1 x b_2,\ c_2 e_3 f_3)$ uses the **missing-color relay** $\{b_2, c_2\}$ ($\mu_M(2) = 1 < 2 = k_2$) and gives $M \symdiff \mathcal{P} = N$.
2. **Failure of the original auxiliary graphs $G'$ and $H$:**
   - In $G'(G^c, M)$ (`L738`), critical vertices of color $\eta$ are contracted into a single vertex $v_\eta$. When $k_\eta \ge 2$, a critical color $\eta$ has $k_\eta \ge 2$ $M$-covered vertices, so contracting them leaves $k_\eta$ matched edges incident to $v_\eta$, which is no longer a matching.
   - In $H(G^c, M)$ (`def:relay-graph`, `L1262–1266`), sinks $b_\eta$ are attached whenever $\mu_M(\eta) = 2$ and $b^{(1)}, b^{(2)}$ whenever $\mu_M(\eta) \ge 3$. For $k_\eta = 2$ on a $4$-vertex path $u_1 - u_2 - v_1 - v_2$ with $c(u_1)=c(u_2)=\eta$ ($k_\eta=2$), $c(v_1)=c(v_2)=\eta'$ ($k_{\eta'}=1$), and $M = \{u_1 u_2, v_1 v_2\}$ ($\mu_M(\eta)=2=k_\eta$, $\mu_M(\eta')=2=k_{\eta'}+1$), $M$ is already minimum $\mathbf{k}$-tropical, yet the original $H$ attaches $b_\eta$ to $u_1, u_2$ and $b_{\eta'}$ to $v_1, v_2$, creating the invalid reduction $P = (u_1, u_2, v_1, v_2)$ (leaving $M \symdiff P = \{u_2 v_1\}$) that drops $\mu(\eta)$ to $1 < k_\eta$.

---

## 2. Extension of `th:MaxTM` and the Augmentation Graph $G'(G^c, M, \mathbf{k})$

**Definition 2.1 ($\mathbf{k}$-tropical augmentation).**
Let $M$ be a maximum matching of $G^c$. A **$\mathbf{k}$-tropical augmentation** of $M$ is an $M$-flippable chain $\mathcal{P} = (P_1, \dots, P_r)$ (each $P_i$ oriented from its $M$-free start $x_i$ to its $M$-covered end $x'_i$) such that:
1. the color $c(x_1)$ is **missing** in $M$ ($\mu_M(c(x_1)) < k_{c(x_1)}$);
2. every relay $\{x'_i, x_{i+1}\}$ ($1 \le i < r$) has a **non-redundant** color ($\mu_M(c(x'_i)) \le k_{c(x'_i)}$, i.e., either critical or missing);
3. the color $c(x'_r)$ is **redundant** in $M$ ($\mu_M(c(x'_r)) > k_{c(x'_r)}$).

**Lemma 2.2 (Flipping a $\mathbf{k}$-tropical augmentation).**
If $\mathcal{P}$ is a $\mathbf{k}$-tropical augmentation of a maximum matching $M$, then $N = M \symdiff \mathcal{P}$ is a maximum matching with $|N| = |M|$ and $\Phi_{\mathbf{k}}(N) = \Phi_{\mathbf{k}}(M) + 1$.

*Proof.*
By the counting lemma (`lem:counting`, `L347`), $N$ is a matching with $|N| = |M|$, and $\mu_N(\eta) = \mu_M(\eta)$ for every $\eta \notin \{c(x_1), c(x'_r)\}$. Because $c(x_1)$ is missing ($\mu_M < k$) and $c(x'_r)$ is redundant ($\mu_M > k$), these two colors are distinct, $\mu_N(c(x_1)) = \mu_M(c(x_1)) + 1 \le k_{c(x_1)}$, and $\mu_N(c(x'_r)) = \mu_M(c(x'_r)) - 1 \ge k_{c(x'_r)}$. Hence $\min(\mu_N(c(x_1)), k_{c(x_1)})$ increases by $1$ while $\min(\mu_N(\eta), k_\eta)$ is unchanged for all $\eta \neq c(x_1)$, giving $\Phi_{\mathbf{k}}(N) = \Phi_{\mathbf{k}}(M) + 1$. $\square$

**Lemma 2.3 (Choice of $N$ for $\mathbf{k}$-augmentations).**
Let $M$ be a maximum matching of $G^c$, and suppose some maximum matching has strictly larger $\mathbf{k}$-demand satisfaction than $M$. Among all maximum matchings maximizing $\Phi_{\mathbf{k}}$, choose $N$ with $|M \cap N|$ maximum, and let $G_{\symdiff} = (V, M \symdiff N)$. Then:
1. every nontrivial component of $G_{\symdiff}$ is a path with equally many edges in $M$ and $N$;
2. for every nontrivial path component $P$ of $G_{\symdiff}$, if its $M$-covered, $N$-free endpoint $y$ has a non-redundant color $\eta = c(y)$ in $M$ ($\mu_M(\eta) \le k_\eta$), then $\mu_N(\eta) \ge \mu_M(\eta)$.

*Proof.*
(1) Identical to `lem:choice-aug(1)` (`L554–563`): flipping a cycle increases $|M \cap N|$ while preserving $V(N)$ and hence $\Phi_{\mathbf{k}}(N)$, and both $M, N$ are maximum so paths have equal $M$- and $N$-counts.
(2) Let $P$ have endpoints $x$ ($N$-covered, $M$-free) and $y$ ($M$-covered, $N$-free), with $\eta = c(y)$ satisfying $\mu_M(\eta) \le k_\eta$. Suppose for contradiction that $\mu_N(\eta) < \mu_M(\eta) \le k_\eta$. Let $N' = N \symdiff E(P)$. By (1) and `lem:symdiff` (`L258`), $N'$ is a maximum matching with $|M \cap N'| > |M \cap N|$. Relative to $N$, $N'$ increases $\mu(\eta)$ by $1$ (to $\mu_N(\eta)+1 \le k_\eta$) if $c(x) \neq \eta$, or keeps $\mu(\eta)$ unchanged if $c(x) = \eta$ (in which case $\Phi_{\mathbf{k}}(N') = \Phi_{\mathbf{k}}(N)$). If $c(x) \neq \eta$, $\min(\mu(\eta), k_\eta)$ increases by $1$ while $\min(\mu(c(x)), k_{c(x)})$ decreases by at most $1$ and all other colors are unchanged, so $\Phi_{\mathbf{k}}(N') \ge \Phi_{\mathbf{k}}(N)$. By maximality of $\Phi_{\mathbf{k}}(N)$, we get $\Phi_{\mathbf{k}}(N') = \Phi_{\mathbf{k}}(N)$ with $|M \cap N'| > |M \cap N|$, contradicting the choice of $N$. $\square$

**Theorem 2.4 (Demand Augmentation Theorem — extension of `th:MaxTM`).**
Let $M$ be a maximum matching of $G^c$. Then $M$ admits a $\mathbf{k}$-tropical augmentation if and only if there exists a maximum matching $N$ of $G^c$ with $\Phi_{\mathbf{k}}(N) > \Phi_{\mathbf{k}}(M)$.

*Proof.*
($\Rightarrow$) Follows from Lemma 2.2.
($\Leftarrow$) Choose $N$ as in Lemma 2.3, and let $\mathcal{Q}$ be the set of nontrivial path components of $G_{\symdiff}$. By `lem:two-max` (`L381`), each $P \in \mathcal{Q}$ has an $N$-covered, $M$-free start and an $M$-covered, $N$-free end. Since $\Phi_{\mathbf{k}}(N) > \Phi_{\mathbf{k}}(M)$, there exists a color $\eta_0$ with $\min(\mu_N(\eta_0), k_{\eta_0}) > \min(\mu_M(\eta_0), k_{\eta_0})$, which implies $\mu_M(\eta_0) < k_{\eta_0}$ (so $\eta_0$ is missing in $M$) and $\mu_N(\eta_0) \ge \mu_M(\eta_0) + 1$. Thus there exists an $N$-covered, $M$-free vertex of color $\eta_0$, which is the start of some path $P_1 \in \mathcal{Q}$.

Call a sequence $(P_1, \dots, P_r)$ of distinct paths of $\mathcal{Q}$ beginning at $P_1$ *admissible* if, for each $1 \le i < r$, the end $x'_i$ of $P_i$ and the start $x_{i+1}$ of $P_{i+1}$ have the same color $\eta_i$, and $\mu_M(\eta_i) \le k_{\eta_i}$ (non-redundant in $M$). Choose an admissible sequence $\mathcal{P} = (P_1, \dots, P_r)$ with $r$ maximum, and let $\eta_r := c(x'_r)$.

We claim $\eta_r$ is redundant in $M$ ($\mu_M(\eta_r) > k_{\eta_r}$). Suppose instead that $\mu_M(\eta_r) \le k_{\eta_r}$. By Lemma 2.3(2), $\mu_N(\eta_r) \ge \mu_M(\eta_r)$. Let $a := |V(M) \cap V(N) \cap c^{-1}(\eta_r)|$ be the number of vertices of color $\eta_r$ covered by both $M$ and $N$, and let $q$ be the number of relays $\{x'_i, x_{i+1}\}$ ($1 \le i < r$) of color $\eta_r$. Every such relay uses one $(M\text{-covered}, N\text{-free})$ vertex $x'_i$ and one $(N\text{-covered}, M\text{-free})$ vertex $x_{i+1}$ of color $\eta_r$, and $x'_r$ is an $(M\text{-covered}, N\text{-free})$ vertex of color $\eta_r$ not belonging to any relay (since the paths in $\mathcal{P}$ are pairwise disjoint). Thus
$$q + 1 \le \mu_M(\eta_r) - a.$$
On the other hand, the total number of $(N\text{-covered}, M\text{-free})$ vertices of color $\eta_r$ is $\mu_N(\eta_r) - a$. Notice:
- If $\eta_r \neq \eta_0$, then $x_1$ does not have color $\eta_r$, so exactly $q$ of the $(N\text{-covered}, M\text{-free})$ vertices of color $\eta_r$ appear in $\mathcal{P}$ (as starts $x_{i+1}$). Since $\mu_N(\eta_r) - a \ge \mu_M(\eta_r) - a \ge q + 1 > q$, there exists an unused $(N\text{-covered}, M\text{-free})$ vertex $y$ of color $\eta_r$.
- If $\eta_r = \eta_0$, then $x_1$ also has color $\eta_0$, so $q + 1$ of the $(N\text{-covered}, M\text{-free})$ vertices of color $\eta_0$ appear as starts in $\mathcal{P}$. Since $\mu_N(\eta_0) \ge \mu_M(\eta_0) + 1$, we have $\mu_N(\eta_0) - a \ge \mu_M(\eta_0) - a + 1 \ge q + 2 > q + 1$, so again there exists an unused $(N\text{-covered}, M\text{-free})$ vertex $y$ of color $\eta_0$.

Because every $(N\text{-covered}, M\text{-free})$ vertex is the start of a path in $\mathcal{Q}$, $y$ starts a path $P \in \mathcal{Q} \setminus \{P_1, \dots, P_r\}$, and $(P_1, \dots, P_r, P)$ is a longer admissible sequence, contradicting the maximality of $r$. Hence $\eta_r$ is redundant, and $\mathcal{P}$ is a $\mathbf{k}$-tropical augmentation of $M$. $\square$

**Lemma 2.5 (Distinct relay colors for $\mathbf{k}$-augmentations).**
Every $\mathbf{k}$-tropical augmentation $\mathcal{P} = (P_1, \dots, P_r)$ of minimum order $r$ has pairwise distinct relay colors, none of which equals $c(x_1)$.

*Proof.*
If a relay $\{x'_i, x_{i+1}\}$ ($1 \le i < r$) had color $c(x_1)$, then $x_{i+1}$ would be $M$-free of missing color $c(x_1)$, so $(P_{i+1}, \dots, P_r)$ would be a $\mathbf{k}$-tropical augmentation of strictly smaller order. If two relays $\{x'_i, x_{i+1}\}$ and $\{x'_j, x_{j+1}\}$ ($i < j$) had the same color, then $\{x'_i, x_{j+1}\}$ would be a valid relay of that color, so $(P_1, \dots, P_i, P_{j+1}, \dots, P_r)$ would be a $\mathbf{k}$-tropical augmentation of strictly smaller order. $\square$

**Definition 2.6 (Demand augmentation graph $G'(G^c, M, \mathbf{k})$).**
Given a maximum matching $M$ of $G^c$ and demands $\mathbf{k}$, construct $G'$ and matching $M'$ from $G$ and $M$ as follows:
1. Add two $M'$-free vertices $a^*$ (source) and $z$ (sink).
2. For every $M$-free vertex $v$ of $G$, add a vertex $r_v$ and the matched edge $r_v v \in M'$. If $c(v)$ is missing in $M$ ($\mu_M(c(v)) < k_{c(v)}$), add the edge $a^* r_v \notin M'$.
3. For every non-redundant color $\eta$ occurring in $G$ ($\mu_M(\eta) \le k_\eta$), add two vertices $s_\eta, t_\eta$ joined by the matched edge $s_\eta t_\eta \in M'$; make $s_\eta$ adjacent to every $M$-covered vertex of color $\eta$ and $t_\eta$ adjacent to $r_v$ for every $M$-free vertex $v$ of color $\eta$.
4. Join $z$ to every $M$-covered vertex of redundant color ($\mu_M(\eta) > k_\eta$).

Then $G'$ has at most $4n + 2$ vertices and $O(m + n)$ edges, and the only $M'$-free vertices of $G'$ are $a^*$ and $z$.

**Proposition 2.7 (Correctness and complexity of $G'(G^c, M, \mathbf{k})$).**
A maximum matching $M$ admits a $\mathbf{k}$-tropical augmentation if and only if $G'(G^c, M, \mathbf{k})$ has an $M'$-augmenting path. Such an augmentation (when one exists) is recovered from any $M'$-augmenting path in $O(n+m)$ time, so iterating from a maximum matching computes a maximum matching maximizing $\Phi_{\mathbf{k}}$ (hence a $\mathbf{k}$-tropical maximum matching whenever one exists) in time $O\bigl(\sqrt{n}\,m + \min(n, \sum_{\eta \in \Cols} k_\eta)\,(m+n)\,\alpha(m+n, n)\bigr)$ in general, i.e., $O\bigl(\sqrt{n}\,m + \min(n, \sum_{\eta \in \Cols} k_\eta)\, m\,\alpha(m, n)\bigr)$ under the paper's `sec:complexity` (`L435`) no-isolated-vertices convention $n \le 2m$.

*Proof.*
($\Rightarrow$) Choose a minimum-order $\mathbf{k}$-tropical augmentation $\mathcal{P} = (P_1, \dots, P_r)$. By Lemma 2.5, all relay colors $\eta_1, \dots, \eta_{r-1}$ are pairwise distinct and distinct from $c(x_1)$. Replacing $x_1$ by $a^*, r_{x_1}, x_1$, each relay $\{x'_i, x_{i+1}\}$ by $x'_i, s_{\eta_i}, t_{\eta_i}, r_{x_{i+1}}, x_{i+1}$, and appending $x'_r z$ produces a simple $M'$-alternating path from $a^*$ to $z$.
($\Leftarrow$) Let $W$ be any $M'$-augmenting path in $G'$; since $a^*$ and $z$ are the unique $M'$-free vertices, $W$ runs from $a^*$ to $z$. The first edge $a^* r_{x_1} \notin M'$ must be followed by the unique $M'$-edge $r_{x_1} x_1 \in M'$ at $r_{x_1}$, so $x_1$ is $M$-free of missing color $c(x_1)$ and $W$ enters $G$ along a non-$M$ edge. By induction along $W$, whenever $W$ enters a maximal subpath $P_i$ in $G$ at an $M$-free vertex $x_i$ via the matched edge $r_{x_i} x_i \in M'$, it leaves $x_i$ along a non-$M$ edge of $G$ (since the only incident edge outside $E$ is $x_i r_{x_i} \in M'$), so $P_i$ is a nontrivial $M$-alternating path in $G$. If $P_i$ exited $G$ at an $M$-free vertex $v$ via $v r_v \in M'$, then $P_i$ would be an $M$-augmenting path in $G$, contradicting maximality of $M$ (Berge's theorem). Therefore $P_i$ must exit $G$ at an $M$-covered vertex $x'_i$ (via a non-$M'$ edge $x'_i s_\eta$ for a non-redundant color $\eta$, or $x'_i z$ for a redundant color). In the first case, $W$ is forced along $x'_i \to s_\eta \to t_\eta$ (via $s_\eta t_\eta \in M'$) $\to r_{x_{i+1}} \to x_{i+1}$ (via the unique $M'$-edge $r_{x_{i+1}} x_{i+1} \in M'$, as $a^*$ was already visited), sustaining the induction at the $M$-free vertex $x_{i+1}$ of non-redundant color $\eta$. In the second case, $W$ reaches $z$ and terminates with $x'_r := x'_i$ $M$-covered of redundant color. Hence the maximal subpaths of $W$ in $G$ form a $\mathbf{k}$-tropical augmentation. Each iteration increases $\Phi_{\mathbf{k}}(M) \le \min(n, \sum_\eta k_\eta)$ by at least $1$, taking $O\bigl((m+n)\,\alpha(m+n,n)\bigr)$ time per augmenting-path search (which simplifies to $O(\augtime) = O(m\,\alpha(m,n))$ when $n \le 2m$, per `sec:complexity` `L435` of `2611.34107v1`). $\square$

---

## 3. Extension of `th:red` and the Relay Graph $H(G^c, M, \mathbf{k})$

**Definition 3.1 ($\mathbf{k}$-tropical reduction).**
A **$\mathbf{k}$-tropical reduction** of a matching $M$ of $G^c$ is an $M$-flippable chain $\mathcal{P} = (P_1, \dots, P_r)$ (each $P_i$ oriented from its start $x_i$ to its end $x'_i$, with both chain terminals $x_1$ and $x'_r$ $M$-covered) such that:
1. $x_1$ and $x'_r$ are $M$-covered terminals of redundant colors ($\mu_M(c(x_1)) > k_{c(x_1)}$ and $\mu_M(c(x'_r)) > k_{c(x'_r)}$);
2. if $c(x_1) = c(x'_r)$, then $\mu_M(c(x_1)) \ge k_{c(x_1)} + 2$.
(Relays $\{x'_i, x_{i+1}\}$ may have any color.)

By `lem:counting`, flipping a $\mathbf{k}$-tropical reduction yields $N = M \symdiff \mathcal{P}$ with $|N| = |M| - 1$ and $\pi_{\mathbf{k}}(N) = \pi_{\mathbf{k}}(M)$ (in particular, if $M$ is $\mathbf{k}$-tropical, $N$ remains $\mathbf{k}$-tropical).

**Theorem 3.2 (Demand Reduction Theorem — extension of `th:red`).**
Let $M$ be a matching of $G^c$. Then $M$ admits a $\mathbf{k}$-tropical reduction if and only if there exists a matching $N$ of $G^c$ with $|N| < |M|$ and $\pi_{\mathbf{k}}(N) = \pi_{\mathbf{k}}(M)$ (i.e., $\min(\mu_N(\eta), k_\eta) = \min(\mu_M(\eta), k_\eta)$ for all $\eta \in \Cols$). In particular, a $\mathbf{k}$-tropical matching $M$ admits a $\mathbf{k}$-tropical reduction if and only if some $\mathbf{k}$-tropical matching has fewer edges than $M$.

*Proof.*
($\Rightarrow$) By `lem:counting` and Definition 3.1.
($\Leftarrow$) Among all matchings $N$ with $\pi_{\mathbf{k}}(N) = \pi_{\mathbf{k}}(M)$ and $|N| < |M|$, choose $N$ minimizing $|N|$ and then maximizing $|M \cap N|$. By the exact argument of `lem:choice-red` (`L960–994`, which depends only on $\pi_{\mathbf{k}}(N) = \pi_{\mathbf{k}}(M)$ being a preserved constraint), every nontrivial component of $G_{\symdiff} = (V, M \symdiff N)$ is a path, and no $N$-flippable chain $\mathcal{Q}'$ of path components of $G_{\symdiff}$ with $|N \symdiff \mathcal{Q}'| \le |N|$ satisfies $\pi_{\mathbf{k}}(N \symdiff \mathcal{Q}') = \pi_{\mathbf{k}}(M)$.

Let $\mathcal{Q}$ be the family of nontrivial path components of $G_{\symdiff}$. Since $|M| > |N|$, $\sum_{\eta \in \Cols} \mu_M(\eta) = 2|M| > 2|N| = \sum_{\eta \in \Cols} \mu_N(\eta)$, so there exists a color $\eta_0$ with $\mu_M(\eta_0) > \mu_N(\eta_0)$. Because $\min(\mu_N(\eta_0), k_{\eta_0}) = \min(\mu_M(\eta_0), k_{\eta_0})$, this forces $\mu_M(\eta_0) > \mu_N(\eta_0) \ge k_{\eta_0}$, so $\eta_0$ is redundant in $M$ and there is an $(M\text{-covered}, N\text{-free})$ vertex $x_1$ of color $\eta_0$. By `lem:symdiff`, $x_1$ is an endpoint of a path $P_1 \in \mathcal{Q}$ (oriented from $x_1$). Choose an $M$-flippable chain $\mathcal{P} = (P_1, \dots, P_r)$ of distinct paths of $\mathcal{Q}$ starting with $P_1$ of maximum order $r$, and set $\eta_r := c(x'_r)$.

*Step 1: $x'_r$ is $M$-covered.*
Suppose for contradiction that $x'_r$ is $N$-covered ($M$-free). Let $N' = N \symdiff \mathcal{P}$; as in `th:red` (`L1051–1061`), $|N'| = |N|$, $N'$ gains one vertex of color $\eta_0$ and loses one of $\eta_r$, and $\pi_{\mathbf{k}}(N') \neq \pi_{\mathbf{k}}(M) = \pi_{\mathbf{k}}(N)$. Since $\mu_N(\eta_0) \ge k_{\eta_0}$, gaining a vertex of color $\eta_0$ cannot change $\min(\mu(\eta_0), k_{\eta_0})$, so $\eta_r \neq \eta_0$ and losing a vertex of color $\eta_r$ must decrease $\min(\mu(\eta_r), k_{\eta_r})$, forcing $\mu_N(\eta_r) \le k_{\eta_r}$. Since $\pi_{\mathbf{k}}(M) = \pi_{\mathbf{k}}(N)$, it follows that $\mu_M(\eta_r) \ge \mu_N(\eta_r)$. Let $a := |V(M) \cap V(N) \cap c^{-1}(\eta_r)|$ and let $q$ be the number of relays of color $\eta_r$ in $\mathcal{P}$. Every relay of color $\eta_r$ consumes one $(M\text{-covered}, N\text{-free})$ and one $(N\text{-covered}, M\text{-free})$ vertex of color $\eta_r$. Since $x'_r$ is $(N\text{-covered}, M\text{-free})$ and not in any relay, and $x_1$ has color $\eta_0 \neq \eta_r$, we have
$$q + 1 \le \mu_N(\eta_r) - a \le \mu_M(\eta_r) - a,$$
so at most $q < \mu_M(\eta_r) - a$ of the $(M\text{-covered}, N\text{-free})$ vertices of color $\eta_r$ are used in $\mathcal{P}$. Any remaining one starts a path $P \in \mathcal{Q} \setminus \{P_1, \dots, P_r\}$, extending $\mathcal{P}$ and contradicting the maximality of $r$.

*Step 2: $\mathcal{P}$ is a $\mathbf{k}$-tropical reduction.*
By Step 1, $x_1$ and $x'_r$ are both $M$-covered ($N$-free), and $\eta_0$ is redundant in $M$. Suppose for contradiction that Definition 3.1 fails; then either (i) $\mu_M(\eta_r) \le k_{\eta_r}$, or (ii) $\eta_r = \eta_0$ and $\mu_M(\eta_0) = k_{\eta_0} + 1$. Set $a := |V(M) \cap V(N) \cap c^{-1}(\eta_r)|$ and let $q$ be the number of relays of color $\eta_r$ in $\mathcal{P}$:
- In case (i), $\pi_{\mathbf{k}}(N) = \pi_{\mathbf{k}}(M)$ implies $\mu_N(\eta_r) \ge \mu_M(\eta_r)$. Moreover $\eta_r \neq \eta_0$ (since $\mu_M(\eta_0) > k_{\eta_0}$), so $x'_r$ is an $(M\text{-covered}, N\text{-free})$ vertex of color $\eta_r$ outside all relays while $x_1$ is not of color $\eta_r$, giving $q + 1 \le \mu_M(\eta_r) - a \le \mu_N(\eta_r) - a$, so at most $q$ of the $(N\text{-covered}, M\text{-free})$ vertices of color $\eta_r$ appear in $\mathcal{P}$.
- In case (ii), $\mu_N(\eta_0) \ge k_{\eta_0} = \mu_M(\eta_0) - 1$, and both $x_1$ and $x'_r$ are distinct $(M\text{-covered}, N\text{-free})$ vertices of color $\eta_0$ outside all relays, giving $q + 2 \le \mu_M(\eta_0) - a \le \mu_N(\eta_0) - a + 1$, hence $q < \mu_N(\eta_0) - a$.

In both cases there is an unused $(N\text{-covered}, M\text{-free})$ vertex $y$ of color $\eta_r$, which starts a path $P \in \mathcal{Q} \setminus \{P_1, \dots, P_r\}$, forming a longer $M$-flippable chain $(P_1, \dots, P_r, P)$ and contradicting the maximality of $r$. $\square$

**Lemma 3.3 (Relay multiplicity bound for $\mathbf{k}$-tropical reductions).**
Let $\mathcal{P} = (P_1, \dots, P_r)$ be a minimum-order $\mathbf{k}$-tropical reduction of $M$. For each color $\eta \in \Cols$, write $C_\eta := V(M) \cap c^{-1}(\eta)$, $F_\eta := (V \setminus V(M)) \cap c^{-1}(\eta)$, and let $q_\eta$ be the number of relays $\{x'_i, x_{i+1}\}$ ($1 \le i < r$) of color $\eta$ in $\mathcal{P}$. Then
$$q_\eta \le c_\eta := \begin{cases} 0 & \text{if } \mu_M(\eta) \ge k_\eta + 2, \\ \min\bigl(1,\, |C_\eta|,\, |F_\eta|\bigr) & \text{if } \mu_M(\eta) = k_\eta + 1, \\ \min\bigl(2,\, |C_\eta|,\, |F_\eta|\bigr) & \text{if } \mu_M(\eta) \le k_\eta. \end{cases}$$
*(Remark: For $k_\eta \ge 2$, `lem:distinct-relays` of `2611.34107v1` no longer holds: a non-redundant color $\eta$ can appear in up to $2$ relays of opposite orientations in a minimum-order $\mathbf{k}$-tropical reduction, e.g., on the $8$-vertex graph with colors $(0,0,1,1,1,1,2,2)$, $\mathbf{k}=(1,2,1)$, edges $\{01,12,34,56,67\}$, and $M=\{01,34,67\}$, where reducing to $N=\{12,56\}$ requires two relays $\{2,3\}$ ($F_1 \to C_1$) and $\{4,5\}$ ($C_1 \to F_1$) of critical color $1$.)*

*Proof.*
First, no two relays of color $\eta$ in $\mathcal{P}$ can share the same orientation: if $\{x'_i, x_{i+1}\}$ and $\{x'_j, x_{j+1}\}$ ($1 \le i < j < r$) of color $\eta$ both had $x'_i, x'_j \in C_\eta$ and $x_{i+1}, x_{j+1} \in F_\eta$ (or both had $x'_i, x'_j \in F_\eta$ and $x_{i+1}, x_{j+1} \in C_\eta$), then $u = x'_i$ and $v = x_{j+1}$ would lie in opposite sets ($C_\eta$ vs $F_\eta$, with $u \neq v$ since $P_i, P_{j+1}$ are disjoint), making $\{u, v\}$ a valid relay of color $\eta$ and yielding the strictly shorter $\mathbf{k}$-tropical reduction $(P_1, \dots, P_i, P_{j+1}, \dots, P_r)$ with the same terminals $x_1, x'_r$, contradicting minimality of $r$. Thus at most one relay of color $\eta$ has orientation $C_\eta \to F_\eta$ and at most one has orientation $F_\eta \to C_\eta$, giving $q_\eta \le 2$. Since each relay of color $\eta$ uses one distinct vertex in $C_\eta$ and one distinct vertex in $F_\eta$, we also have $q_\eta \le \min(|C_\eta|, |F_\eta|)$, proving $q_\eta \le \min(2, |C_\eta|, |F_\eta|)$ in general (in particular for $\mu_M(\eta) \le k_\eta$).

- If $\mu_M(\eta) \ge k_\eta + 2$ and $q_\eta \ge 1$ via a relay $\{x'_i, x_{i+1}\}$ of color $\eta$, then either $x'_i \in C_\eta$ (so $(P_1, \dots, P_i)$ has $M$-covered redundant terminals $x_1, x'_i$ with $\mu_M(\eta) \ge k_\eta + 2$ even if $\eta = c(x_1)$, giving a valid $\mathbf{k}$-tropical reduction of order $i < r$) or $x_{i+1} \in C_\eta$ (symmetrically $(P_{i+1}, \dots, P_r)$ has order $r - i < r$), contradicting minimality of $r$. Thus $q_\eta = 0$.
- If $\mu_M(\eta) = k_\eta + 1$: if a $C_\eta \to F_\eta$ relay $\{x'_i, x_{i+1}\}$ occurs ($x'_i \in C_\eta$), then $(P_1, \dots, P_i)$ is a shorter chain with $M$-covered redundant terminals $x_1, x'_i$, which only avoids violating minimality of $r$ if $c(x_1) = \eta$ (so Definition 3.1(2) fails for $(P_1, \dots, P_i)$). Symmetrically, if an $F_\eta \to C_\eta$ relay $\{x'_j, x_{j+1}\}$ occurs ($x_{j+1} \in C_\eta$), then $(P_{j+1}, \dots, P_r)$ forces $c(x'_r) = \eta$. Both orientations cannot occur simultaneously because $c(x_1) = c(x'_r) = \eta$ with $\mu_M(\eta) = k_\eta + 1$ violates Definition 3.1(2) for $\mathcal{P}$. Since at most one relay can have the surviving orientation, $q_\eta \le \min(1, |C_\eta|, |F_\eta|)$. $\square$

**Definition 3.4 (Demand relay graph $H(G^c, M, \mathbf{k})$).**
Given a graph $G^c = (V, E)$, matching $M$, and demands $\mathbf{k}$, construct $H = H(G^c, M, \mathbf{k})$ and matching $M_H$ from $G$ and $M$ as follows:
1. For every $M$-free vertex $v$, add a vertex $r_v$ and the matched edge $r_v v \in M_H$.
2. For every color $\eta \in \Cols$, let $c_\eta \le 2$ be the bound of Lemma 3.3. Add $c_\eta$ disjoint gadget pairs $(s_{\eta, j}, t_{\eta, j})$ ($1 \le j \le c_\eta$) joined by matched edges $s_{\eta, j} t_{\eta, j} \in M_H$; for each $1 \le j \le c_\eta$, join $s_{\eta, j}$ to every $u \in C_\eta$ and join $t_{\eta, j}$ to $r_v$ for every $v \in F_\eta$.
3. Add sink vertices for redundant colors:
   - for every color $\eta$ with $\mu_M(\eta) = k_\eta + 1$, add a single $M_H$-free sink vertex $b_\eta$ adjacent to every $u \in C_\eta$;
   - add two $M_H$-free sink vertices $b^{(1)}, b^{(2)}$ adjacent to every $u \in C_\eta$ of every color $\eta$ with $\mu_M(\eta) \ge k_\eta + 2$.

Because $c_\eta \le 2$ for every color $\eta$ (and any unused color not occurring in $G$ has $c_\eta = 0$, $C_\eta = F_\eta = \emptyset$, and no sinks), the sums over $\eta$ below range over colors occurring in $G$ (at most $n$ colors), giving $|V(H)| \le 2n + 4n + n + 2 = O(n)$ (more tightly, $|V(H)| \le n + |F| + 2\sum_{\eta \in c(V)} c_\eta + n + 2$, and since each color with $c_\eta > 0$ has $|C_\eta| \ge 1$ and $|F_\eta| \ge 1$, $\sum_{\eta \in c(V)} c_\eta \le 2\min(|C|, |F|) \le n$, giving $|V(H)| \le 5n + 2$) and $|E(H)| \le m + n + 2\sum_{\eta \in c(V)} (|C_\eta| + |F_\eta| + 1) + 2n \le m + 7n = O(m + n)$ unconditionally.

**Proposition 3.5 (Correctness and complexity of $H(G^c, M, \mathbf{k})$).**
A matching $M$ admits a $\mathbf{k}$-tropical reduction if and only if $H(G^c, M, \mathbf{k})$ has an $M_H$-augmenting path. Such a reduction is recovered in $O(m + n)$ time, so iterating from the output $M^*$ of Proposition 2.7 computes a minimum-edge matching among all matchings sharing the profile $\pi_{\mathbf{k}}(M^*)$ of $M^*$ (in particular, a minimum-edge $\mathbf{k}$-tropical matching whenever one exists, since augmenting any $\mathbf{k}$-tropical matching to a maximum matching never uncovers covered vertices) in time $O\bigl(n \cdot (m+n)\,\alpha(m+n, n)\bigr)$ in general, i.e., $O(n \cdot m\,\alpha(m, n))$ under the paper's `sec:complexity` (`L435`) no-isolated-vertices convention $n \le 2m$.

*Proof.*
($\Rightarrow$) Let $\mathcal{P} = (P_1, \dots, P_r)$ be a minimum-order $\mathbf{k}$-tropical reduction of $M$. By Lemma 3.3, each color $\eta$ appears in $q_\eta \le c_\eta$ relays of $\mathcal{P}$. Assigning the $q_\eta$ relays of color $\eta$ to distinct gadget pairs $(s_{\eta, 1}, t_{\eta, 1}), \dots, (s_{\eta, q_\eta}, t_{\eta, q_\eta})$ (traversing $u \to s_{\eta, j} \to t_{\eta, j} \to r_v \to v$ if $u = x'_i \in C_\eta, v = x_{i+1} \in F_\eta$, or the reverse $v \to r_v \to t_{\eta, j} \to s_{\eta, j} \to u$ if $v = x'_i \in F_\eta, u = x_{i+1} \in C_\eta$), and connecting $x_1, x'_r$ to distinct sinks ($b_\eta$ if $\mu_M(\eta) = k_\eta + 1$; $b^{(1)}$ and $b^{(2)}$ if $\mu_M(\eta) \ge k_\eta + 2$) produces a simple $M_H$-augmenting path in $H$.
($\Leftarrow$) Let $W$ be any $M_H$-augmenting path in $H$. Every $M_H$-free vertex of $H$ is one of the sinks $b_\eta, b^{(1)}, b^{(2)}$, so $W$ connects two distinct sinks through $M$-covered terminals $x_1, x'_r$ of redundant colors; if $c(x_1) = c(x'_r)$, the two distinct sinks must be $b^{(1)}, b^{(2)}$, forcing $\mu_M(c(x_1)) \ge k_{c(x_1)} + 2$. Because $s_{\eta, j} t_{\eta, j} \in M_H$ and $r_v v \in M_H$ are matched edges, every internal gadget traversal along $W$ enters and exits $G$ exclusively as $u \in C_\eta \to s_{\eta,j} \to t_{\eta,j} \to r_v \to v \in F_\eta$ or its exact reverse $v \in F_\eta \to r_v \to t_{\eta,j} \to s_{\eta,j} \to u \in C_\eta$, forming a valid relay $\{u, v\}$ of color $\eta$ between vertex-disjoint $M$-alternating paths in $G$. Thus the maximal subpaths of $W$ in $G$ form a $\mathbf{k}$-tropical reduction $\mathcal{P}$ of $M$. Since $|M| \le n/2$, at most $n/2$ augmenting-path searches in $H$ occur. $\square$
