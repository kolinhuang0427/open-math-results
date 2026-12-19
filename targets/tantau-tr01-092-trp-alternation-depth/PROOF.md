# Proof: Quantifier Alternation Depth 3 ($\Pi_3$) Is Strictly Optimal for Tournament Reachability (`TRP`)

## Theorem

Let $\tau = (E^2, s^0, t^0)$ be the order-free graph vocabulary from Till Tantau, *A Note on the Complexity of the Reachability Problem for Tournaments*, ECCC `TR01-092` (October 1, 2001). Here a (reflexive) *tournament* is a finite structure $G = (V, E)$ with $(x, x) \in E$ for all $x \in V$ and, for all distinct $x, y \in V$, $(x, y) \in E \iff (y, x) \notin E$; the language $\mathrm{TRP}$ consists of all triples $(G, s, t)$ such that $G$ is a finite tournament and $t$ is reachable from $s$ in $G$.

1. **(Upper bound, `TR01-092` §2, p. 6.)** $\mathrm{TRP}$ is definable over all finite $\tau$-structures by a first-order sentence in prenex $\Pi_3$ normal form ($\forall^* \exists^* \forall^*$).
2. **(Lower bound — new result.)** $\mathrm{TRP}$ is **not** definable—even restricted to finite tournaments—by any first-order sentence in prenex $\Sigma_3$ normal form ($\exists^* \forall^* \exists^*$).

In particular, $\mathrm{TRP}$ is not definable in $\Sigma_1$, $\Pi_1$, $\Sigma_2$, $\Pi_2$, $\mathcal{B}(\Sigma_2)$ (Boolean combinations of $\Sigma_2$ and $\Pi_2$ sentences, hence also not by any non-prenex formula of quantifier alternation depth $\le 2$), or $\Sigma_3$. Therefore quantifier alternation depth $3$—and specifically the $\Pi_3$ alternation pattern $\forall \exists \forall$—is strictly optimal for $\mathrm{TRP}$ over the order-free vocabulary $\tau$.

> **Remark on self-loops.** Exactly the same proof holds for *irreflexive* tournaments ($(x, x) \notin E$ for all $x \in V$), since every partial isomorphism constructed below preserves equality and hence maps self-loops to self-loops (or non-loops to non-loops) identically.

> **Status note.** Written proof, pending independent verification, Gate 2 novelty check, and blind Gate 3 audit (not peer-reviewed, not Lean-checked).

---

## 1. Upper Bound: Prenex $\Pi_3$ Form of Tantau's Formula

From `TR01-092`, Section 2 (p. 6), define:
$$\begin{aligned}
T(x_0, y_0) &\equiv E(x_0, x_0) \land \big(x_0 = y_0 \lor (E(x_0, y_0) \leftrightarrow \neg E(y_0, x_0))\big), \\
A(v, x, z_1) &\equiv \neg E(v, z_1) \lor \neg E(z_1, x), \\
B(v, y, z_2) &\equiv E(v, z_2) \land E(z_2, y), \\
C(v, z_3) &\equiv \neg E(v, z_3) \lor \neg E(z_3, s), \\
D(v, z_4) &\equiv E(v, z_4) \land E(z_4, t).
\end{aligned}$$
Tantau's formula (`TR01-092`, p. 6) is
$$\phi_{\mathrm{TRP}}(s, t) \equiv (\forall x_0, y_0)\,T(x_0, y_0) \;\land\; (\forall v)(\exists x, y)\Big[\big((\forall z_1)\,A(v, x, z_1) \land (\exists z_2)\,B(v, y, z_2) \land \neg E(x, y)\big) \lor (\forall z_3)\,C(v, z_3) \lor (\exists z_4)\,D(v, z_4)\Big].$$
Since every finite $\tau$-structure has a nonempty universe ($s, t \in V$), and $x_0, y_0, v, x, y, z_1, z_2, z_3, z_4$ are pairwise distinct variables with each $z_i$ appearing only in its own subformula in positive polarity (with $z_2, z_4$ existential and $z_1, z_3$ universal), pulling $\exists z_2, z_4$ outward before $\forall z_1, z_3$ and merging $\forall x_0, y_0$ with $\forall v$ yields the logically equivalent prenex $\Pi_3$ sentence:
$$\phi_{\mathrm{TRP}}^{\Pi_3}(s, t) \equiv (\forall x_0, y_0, v)(\exists x, y, z_2, z_4)(\forall z_1, z_3)\Big[T(x_0, y_0) \land \big((A(v, x, z_1) \land B(v, y, z_2) \land \neg E(x, y)) \lor C(v, z_3) \lor D(v, z_4)\big)\Big].$$
Thus $\mathrm{TRP} \in \Pi_3$ over all finite $\tau$-structures. (Checked exhaustively against BFS reachability on all $2^{\binom{n}{2}}$ reflexive tournaments for $n \le 5$ and on non-tournaments in `verify.py` Part 1.)

---

## 2. Layered $3$-Layer $m$-Existentially Closed Tournaments

**Definition 1 (Layered tournament $H(N, s_{\mathrm{layer}})$).** For integers $N \ge 2$ and $s_{\mathrm{layer}} \ge 1$, a *layered reflexive tournament* $H$ with $N$ layers of size $s_{\mathrm{layer}}$ has vertex set $V(H) = \{1, \dots, N\} \times \{1, \dots, s_{\mathrm{layer}}\}$, partitioned into layers $B_i = \{i\} \times \{1, \dots, s_{\mathrm{layer}}\}$ for $i \in [N]$, such that:
1. $H$ is a reflexive tournament: $(u, u) \in E(H)$ for all $u \in V(H)$, and for distinct $u, v \in V(H)$ exactly one of $(u, v), (v, u)$ lies in $E(H)$.
2. *(Backward long edges.)* Whenever $u \in B_i$ and $v \in B_j$ with $j \ge i + 2$, we have $(v, u) \in E(H)$ (and hence $(u, v) \notin E(H)$).

We write $\mathrm{layer}_H(u) = i$ for $u \in B_i$. For each $i \in [N]$, define the $3$-layer neighborhood
$$W_i(H) := \bigcup_{\substack{1 \le j \le N \\ |j - i| \le 1}} B_j.$$
Note $|W_i(H)| \le 3 s_{\mathrm{layer}}$. We say $H$ is **$3$-layer $m$-existentially closed** ($3$-layer $m$-e.c.) if for every $i \in [N]$ and every pair of disjoint subsets $U, W \subseteq W_i(H)$ with $|U| + |W| \le m$, there exists a vertex $v \in B_i \setminus (U \cup W)$ such that $(u, v) \in E(H)$ for all $u \in U$ and $(v, w) \in E(H)$ for all $w \in W$.

**Lemma 1 (Existence).** For all integers $N \ge 2$ and $m \ge 1$, setting $A := 2^m$, $B := \lfloor \log_2 N \rfloor + 1 + 6m + 10$, and $s_{\mathrm{layer}} := A^2 B$, there exists a $3$-layer $m$-e.c. layered reflexive tournament $H$ with $N$ layers of size $s_{\mathrm{layer}}$.

*Proof.* Construct $H$ randomly by orienting each unordered pair $\{u, v\}$ of distinct vertices with $|\mathrm{layer}_H(u) - \mathrm{layer}_H(v)| \le 1$ independently and uniformly at random (keeping all self-loops and directing all pairs with $|\mathrm{layer}_H(u) - \mathrm{layer}_H(v)| \ge 2$ from the higher layer to the lower layer).

Note first that $s_{\mathrm{layer}} \ge 2^2 \cdot 18 = 72 > m$, so $|W_i(H)| \ge 2 s_{\mathrm{layer}} > m$ for every $i \in [N]$. Any disjoint $U, W \subseteq W_i(H)$ with $|U| + |W| < m$ can therefore be extended (by adding vertices of $W_i(H) \setminus (U \cup W)$ to $U$) to a pair with $|U| + |W| = m$; any witness $v \in B_i \setminus (U' \cup W')$ for the extended pair also witnesses $(U, W)$.

Fix $i \in [N]$, a subset $S \subseteq W_i(H)$ of size $m$, and a partition $S = U \sqcup W$. For each $v \in B_i \setminus S$, the $m$ unordered pairs $\{\{v, u\} : u \in S\}$ are distinct and satisfy $|\mathrm{layer}_H(v) - \mathrm{layer}_H(u)| \le 1$, so $v$ satisfies $U \to v \to W$ with probability $2^{-m} = A^{-1}$. Moreover, for distinct $v, v' \in B_i \setminus S$, the sets $\{\{v, u\} : u \in S\}$ and $\{\{v', u'\} : u' \in S\}$ are disjoint (since $v, v' \notin S$). Hence these $|B_i \setminus S| \ge s_{\mathrm{layer}} - m$ events are mutually independent, so the probability that no witness exists for $(i, U, W)$ is at most $((A - 1)/A)^{s_{\mathrm{layer}} - m}$.

By a union bound over all $i \in [N]$, all $S \in \binom{W_i(H)}{m}$ (at most $\binom{3s_{\mathrm{layer}}}{m} \le (3s_{\mathrm{layer}})^m$ choices), and all $2^m = A$ partitions of $S$:
$$\Pr[H \text{ fails}] \le N \cdot (3s_{\mathrm{layer}})^m \cdot A \cdot \left(\frac{A - 1}{A}\right)^{s_{\mathrm{layer}} - m}.$$
By Bernoulli's inequality (binomial theorem), $\left(\frac{A}{A - 1}\right)^A = \left(1 + \frac{1}{A - 1}\right)^A \ge 1 + \frac{A}{A - 1} > 2$, so $\left(\frac{A - 1}{A}\right)^A < \frac{1}{2}$. Letting $e_0 := \lfloor (s_{\mathrm{layer}} - m)/A \rfloor$, we obtain $((A - 1)/A)^{s_{\mathrm{layer}} - m} \le ((A - 1)/A)^{A e_0} < 2^{-e_0}$. Thus it suffices to show
$$e_0 \ge b_N + m \cdot b_{3s_{\mathrm{layer}}} + m + 1,$$
where $b_x := \lfloor \log_2 x \rfloor + 1$ denotes the binary bit-length of a positive integer $x$ (so $x < 2^{b_x}$).

Since $s_{\mathrm{layer}} = A^2 B$ and $1 \le m < 2^m = A$, we have $e_0 = AB - \lceil m/A \rceil = AB - 1 = 2^m B - 1$. On the other hand, $b_N = B - 6m - 10$, and $3 s_{\mathrm{layer}} = 3 \cdot 2^{2m} B < 2^{2m + 2 + b_B}$, so $b_{3s_{\mathrm{layer}}} \le 2m + 2 + b_B$. Since $N \ge 2$ and $m \ge 1$, we have $B \ge 2 + 6 + 10 = 18$. Note $b_B \le B/2$ for all $B \ge 16$ (indeed $B < 2^{B/2}$ for $B = 16$ since $16 < 256$, and incrementing $B$ by $1$ adds $1$ to the left and multiplies the right by $\sqrt{2}$, adding at least $2^8(\sqrt{2}-1) > 100 > 1$; equivalently $2^{B-2} \ge B^2$ for all $B \ge 8$ since $2^6 = 64 = 8^2$ and $(B+1)^2/B^2 \le 81/64 < 2$). Therefore:
$$\begin{aligned}
b_N + m \cdot b_{3s_{\mathrm{layer}}} + m + 1
&\le (B - 6m - 10) + m(2m + 2 + B/2) + m + 1 \\
&= (1 + m/2)B + 2m^2 - 3m - 9.
\end{aligned}$$
We verify $2^m B - 1 \ge (1 + m/2)B + 2m^2 - 3m - 9$, i.e., $(2^m - 1 - m/2)B \ge 2m^2 - 3m - 8$:
- For $m = 1$: LHS $= 0.5 B > 0 > -9 =$ RHS.
- For $m = 2$: LHS $= 2B > 0 > -6 =$ RHS.
- For $m \ge 3$: by induction $2^m \ge 2m + 2$ (base $m=3$: $8 \ge 8$; step: $2^{m+1} \ge 4m + 4 > 2(m+1)+2$), so $2^m - 1 - m/2 \ge \frac{3}{2}m + 1 > m$. Since $B \ge 6m + 10 > 2m$, we get $(2^m - 1 - m/2)B > 2m^2 > 2m^2 - 3m - 8$.

Hence $\Pr[H \text{ fails}] < 1$, so a $3$-layer $m$-e.c. layered reflexive tournament $H$ exists. $\square$

*(Lemma 1's exact integer inequality is checked without floats in `verify.py` Part 2.)*

**Lemma 2 (Reachability pair).** Let $H$ be a $3$-layer $m$-e.c. layered reflexive tournament with $N \ge 2$ layers and $m \ge 2$. Define two finite reflexive tournaments with distinguished vertices:
- $(G_1, s_1, t_1)$: take $G_1 := H$, pick any $s_1 \in B_1$ and any $t_1 \in B_N$.
- $(G_2, s_2, t_2)$: take two disjoint copies $L$ and $R$ of $H$ (with layers $L_1, \dots, L_N$ and $R_1, \dots, R_N$), add all edges $(v, u)$ with $v \in R$ and $u \in L$ (and no edges from $L$ to $R$), and let $s_2 \in L_1$ and $t_2 \in R_N$.

Then $(G_1, s_1, t_1) \in \mathrm{TRP}$ and $(G_2, s_2, t_2) \notin \mathrm{TRP}$.

*Proof.* Both $G_1$ and $G_2$ are finite reflexive tournaments by construction. In $G_1$, starting at $w_1 := s_1 \in B_1$, for each $i = 1, \dots, N - 1$ apply $3$-layer $m$-e.c. at layer $i + 1$ with $U = \{w_i\} \subseteq W_{i+1}(H)$ and $W = \emptyset$ ($|U|+|W| = 1 \le m$) to obtain $w_{i+1} \in B_{i+1}$ with $(w_i, w_{i+1}) \in E(G_1)$. For $w_N, t_1 \in B_N$: if $w_N = t_1$ or $(w_N, t_1) \in E(G_1)$, we have reached $t_1$; otherwise apply $3$-layer $m$-e.c. at layer $N$ with $U = \{w_N\}, W = \{t_1\}$ ($|U|+|W| = 2 \le m$) to obtain $u \in B_N$ with $w_N \to u \to t_1$. Thus $t_1$ is reachable from $s_1$ in $G_1$.

In $G_2$, every edge incident to a vertex in $L$ either stays in $L$ or enters $L$ from $R$. Thus no directed path starting at $s_2 \in L$ can leave $L$, so $t_2 \in R$ is not reachable from $s_2$. $\square$

---

## 3. Run-Embedding Lemma

**Lemma 3 (Interval Run Embedding).** Let $q \ge 1$, let $a_1, b_1, a_2, b_2 \in \mathbb{Z}$ satisfy $b_1 - a_1 = 2q + 3$ and $b_2 - a_2 \ge 2q + 3$, and let $S \subseteq \{a_1 + 1, \dots, b_1 - 1\}$ satisfy $|S| \le q$. Then there exists a strictly increasing map $\rho : \{a_1\} \cup S \cup \{b_1\} \to \{a_2, \dots, b_2\}$ with $\rho(a_1) = a_2$ and $\rho(b_1) = b_2$ such that for all $u, v \in \{a_1\} \cup S \cup \{b_1\}$ with $u < v$:
$$v - u = 1 \iff \rho(v) - \rho(u) = 1.$$

*Proof.* If $S = \emptyset$, set $\rho(a_1) = a_2$, $\rho(b_1) = b_2$; both differences are $\ge 2q + 3 \ge 5 > 1$.

Otherwise, partition $S$ into maximal contiguous integer intervals (runs) $R_1 < R_2 < \dots < R_r$, where consecutive elements inside each $R_h$ differ by $1$ and $\min(R_{h+1}) - \max(R_h) \ge 2$. Note $1 \le r \le |S| \le q$ and $\sum_{h=1}^r |R_h| = |S| \le q$. Call $R_1$ *left-anchored* if $a_1 + 1 \in R_1$, and call $R_r$ *right-anchored* if $b_1 - 1 \in R_r$.

- **Case 1: $R_r$ is not right-anchored.** Set $\mathrm{cur} := a_2 + 1$ if $R_1$ is left-anchored, or $\mathrm{cur} := a_2 + 2$ otherwise. For $h = 1, \dots, r$ in order, map the elements of $R_h$ consecutively to $\mathrm{cur}, \mathrm{cur}+1, \dots, \mathrm{cur}+|R_h|-1$, and update $\mathrm{cur} \leftarrow \mathrm{cur} + |R_h| + 1$. After placing $R_r$, the largest placed value is at most
  $$(a_2 + 2) + \sum_{h=1}^r |R_h| + (r - 1) - 1 = a_2 + |S| + r \le a_2 + 2q \le b_2 - 3 \le b_2 - 2.$$
  Thus $\rho(\max R_r)$ stays at distance $\ge 2$ from $b_2$, matching $b_1 - \max(R_r) \ge 2$.

- **Case 2: $R_r$ is right-anchored and $r = 1$.** Map $R_1$ consecutively to $b_2 - |R_1|, \dots, b_2 - 1$. Since $|R_1| \le q < 2q + 2 = b_1 - a_1 - 1$, $R_1$ cannot be left-anchored (so $\min(R_1) - a_1 \ge 2$). Moreover, $\rho(\min R_1) = b_2 - |R_1| \ge b_2 - q \ge a_2 + q + 3 \ge a_2 + 4 > a_2 + 2$, matching $\min(R_1) - a_1 \ge 2$.

- **Case 3: $R_r$ is right-anchored and $r \ge 2$.** Place $R_1, \dots, R_{r-1}$ from the left exactly as in Case 1 (starting at $a_2 + 1$ if $R_1$ is left-anchored, else $a_2 + 2$, leaving one empty integer between consecutive runs), and place $R_r$ consecutively to $b_2 - |R_r|, \dots, b_2 - 1$. Before placing $R_r$, the updated cursor satisfies
  $$\mathrm{cur} \le (a_2 + 2) + \sum_{h=1}^{r-1} |R_h| + (r - 1) = a_2 + |S| - |R_r| + r + 1.$$
  Comparing with $\rho(\min R_r) = b_2 - |R_r|$:
  $$\rho(\min R_r) - \mathrm{cur} \ge (b_2 - a_2) - (|S| + r + 1) \ge (2q + 3) - (2q + 1) = 2 \ge 0.$$
  Since $\mathrm{cur} = \rho(\max R_{r-1}) + 2$, this gives $\rho(\min R_r) - \rho(\max R_{r-1}) \ge 2$, matching $\min(R_r) - \max(R_{r-1}) \ge 2$.

In all three cases, $\rho$ is strictly increasing, preserves differences of $1$ inside each run and at both anchored endpoints, and keeps all non-adjacent gaps at distance $\ge 2$. $\square$

*(Exhaustively verified for all subsets $S$ with $|S| \le q$ and $q \le 5$ in `verify.py` Part 3a.)*

---

## 4. Proof That $\mathrm{TRP} \notin \Sigma_3$

Suppose for contradiction that some first-order formula $\varphi(s, t)$ in prenex $\Sigma_3$ normal form over $\tau = (E^2, s^0, t^0)$ defines $\mathrm{TRP}$ on finite tournaments:
$$\varphi(s, t) \equiv (\exists x_1 \dots x_k)(\forall y_1 \dots y_\ell)(\exists z_1 \dots z_q)\,\psi(\vec{x}, \vec{y}, \vec{z}, s, t),$$
where $\psi$ is quantifier-free. Since every structure is nonempty, by adding dummy quantifiers if necessary we may assume $k, \ell, q \ge 1$.

Set:
$$G_{\mathrm{req}} := \ell(2q + 3) + q + 3, \qquad N := (k + 1) G_{\mathrm{req}} + 1, \qquad m := k + \ell + q + 1.$$
By Lemma 1, there exists a finite $3$-layer $m$-e.c. layered reflexive tournament $H$ with $N$ layers of size $s_{\mathrm{layer}}(N, m)$. Let $(G_1, s_1, t_1) \in \mathrm{TRP}$ and $(G_2, s_2, t_2) \notin \mathrm{TRP}$ be the finite reflexive tournaments from Lemma 2 (so $G_1 = H$, and $G_2 = L \sqcup R$ with $L, R \cong H$ and all edges $R \to L$).

Since $G_1 \models \varphi(s_1, t_1)$ and $G_2 \not\models \varphi(s_2, t_2)$, we play the corresponding 3-block Ehrenfeucht–Fraïssé game:

1. **Block 1 ($\exists \vec{x}$ in $G_1$).** Choose $\vec{x} = (x_1, \dots, x_k) \in V(G_1)^k$ witnessing $G_1 \models (\forall \vec{y})(\exists \vec{z})\,\psi(\vec{x}, \vec{y}, \vec{z}, s_1, t_1)$.
   Consider the sorted distinct layer indices $1 = \gamma_0 < \gamma_1 < \dots < \gamma_d = N$ occurring in $\{s_1, t_1, x_1, \dots, x_k\}$. Since $d \le k + 1$ and $\sum_{i=0}^{d-1} (\gamma_{i+1} - \gamma_i) = N - 1 = (k + 1) G_{\mathrm{req}}$, by the pigeonhole principle there exists $i_0$ such that setting $a := \gamma_{i_0}$ and $b := \gamma_{i_0+1}$, we have $b - a \ge G_{\mathrm{req}}$ and no vertex of $\{s_1, t_1, x_1, \dots, x_k\}$ lies in layers $\{a+1, \dots, b-1\}$.

   Define a partial bijection $\pi_1$ from $P_1 := \{s_1, t_1, x_1, \dots, x_k\}$ into $V(G_2)$ using the canonical copies $\iota_L : H \xrightarrow{\sim} L$ and $\iota_R : H \xrightarrow{\sim} R$:
   - If $\mathrm{layer}_{G_1}(u) \le a$, set $\pi_1(u) := \iota_L(u) \in L_{\mathrm{layer}_{G_1}(u)}$ (in particular, $\pi_1(s_1) = s_2 \in L_1$).
   - If $\mathrm{layer}_{G_1}(u) \ge b$, set $\pi_1(u) := \iota_R(u) \in R_{\mathrm{layer}_{G_1}(u)}$ (in particular, $\pi_1(t_1) = t_2 \in R_N$).

   Put $\vec{x}' := (\pi_1(x_1), \dots, \pi_1(x_k)) \in V(G_2)^k$. Because $b - a \ge G_{\mathrm{req}} \ge 2$, every edge in $G_1$ between $B_{1..a}$ and $B_{b..N}$ points from $B_{b..N}$ to $B_{1..a}$, matching $R \to L$ in $G_2$. Together with the isomorphisms $\iota_L$ and $\iota_R$, $\pi_1$ is a partial isomorphism preserving $s_1 \mapsto s_2$ and $t_1 \mapsto t_2$.

2. **Block 2 ($\forall \vec{y}'$ in $G_2$).** Since $G_2 \not\models (\forall \vec{y}')(\exists \vec{z}')\,\psi(\vec{x}', \vec{y}', \vec{z}', s_2, t_2)$, choose $\vec{y}' = (y'_1, \dots, y'_\ell) \in V(G_2)^\ell$ such that $G_2 \models (\forall \vec{z}')\,\neg\psi(\vec{x}', \vec{y}', \vec{z}', s_2, t_2)$.

   We extend $\pi_1^{-1}$ to a partial isomorphism $\sigma_2$ from $Q_2 := \pi_1(P_1) \cup \{y'_1, \dots, y'_\ell\} \subseteq V(G_2)$ into $V(G_1)$ (and write $\pi_2 := \sigma_2^{-1}$, $\vec{y} := (\sigma_2(y'_1), \dots, \sigma_2(y'_\ell))$).

   Let $u_1 < \dots < u_r$ be the distinct layers in $\{a+1, \dots, N\}$ containing vertices of $\{y'_1, \dots, y'_\ell\} \cap L$, and let $v_1 < \dots < v_s$ be the distinct layers in $\{1, \dots, b-1\}$ containing vertices of $\{y'_1, \dots, y'_\ell\} \cap R$. Note $r + s \le \ell$. Put $u_0 := a$ and $v_{s+1} := b$. Define layer targets $\tilde{u}_0, \dots, \tilde{u}_r$ and $\tilde{v}_1, \dots, \tilde{v}_{s+1}$ in $\{a, \dots, b\}$ recursively by:
   - $\tilde{u}_0 := a$, and for $0 \le i < r$: $\tilde{u}_{i+1} := \tilde{u}_i + \min(u_{i+1} - u_i,\, 2q + 3)$;
   - $\tilde{v}_{s+1} := b$, and for $1 \le j \le s$: $\tilde{v}_j := \tilde{v}_{j+1} - \min(v_{j+1} - v_j,\, 2q + 3)$.

   Put $p_{\max} := \tilde{u}_r$ and $p_{\min} := \tilde{v}_1$. Since $\tilde{u}_r - a \le r(2q + 3)$ and $b - \tilde{v}_1 \le s(2q + 3)$ with $r + s \le \ell$, we have:
   $$p_{\min} - p_{\max} = (b - a) - (\tilde{u}_r - a) - (b - \tilde{v}_1) \ge G_{\mathrm{req}} - \ell(2q + 3) = q + 3.$$

   Define the layer map $\tilde{\lambda}$ on $Q_2$ by:
   - $\tilde{\lambda}(w') := \mathrm{layer}_{G_2}(w')$ if $w' \in L_{1..a} \cup R_{b..N}$;
   - $\tilde{\lambda}(w') := \tilde{u}_i$ if $w' \in L_{u_i}$ ($1 \le i \le r$);
   - $\tilde{\lambda}(w') := \tilde{v}_j$ if $w' \in R_{v_j}$ ($1 \le j \le s$).

   *Exact adjacency invariant (I1):* Observe that for any two vertices $w'_1, w'_2 \in Q_2$:
   - If both lie in $L$ (resp. both in $R$): $\mathrm{layer}_{G_2}(w'_1) < \mathrm{layer}_{G_2}(w'_2) \iff \tilde{\lambda}(w'_1) < \tilde{\lambda}(w'_2)$, and $|\mathrm{layer}_{G_2}(w'_1) - \mathrm{layer}_{G_2}(w'_2)| = 1 \iff |\tilde{\lambda}(w'_1) - \tilde{\lambda}(w'_2)| = 1$ (because $\min(\Delta, 2q+3) = 1 \iff \Delta = 1$ for positive integers $\Delta$, and at the boundary $u_0 = a, \tilde{u}_0 = a$ resp. $v_{s+1} = b, \tilde{v}_{s+1} = b$).
   - If $w'_1 \in L$ and $w'_2 \in R$: $\tilde{\lambda}(w'_2) - \tilde{\lambda}(w'_1) \ge p_{\min} - p_{\max} \ge q + 3 \ge 4 \ge 2$.

   Now define $\sigma_2$ on $Q_2$ as follows:
   - On $Q_2 \cap (L_{1..a} \cup R_{b..N})$, set $\sigma_2$ to coincide with $\iota_L^{-1}$ on $L_{1..a}$ and $\iota_R^{-1}$ on $R_{b..N}$. (This extends $\pi_1^{-1}$ and is an exact partial isomorphism on this subset, matching the layer map $\tilde{\lambda}$.)
   - Place the remaining distinct vertices of $Q_2 \cap (L_{a+1..N} \cup R_{1..b-1})$ one by one in arbitrary order. When placing $w'$ into layer $i := \tilde{\lambda}(w')$ of $G_1$, let $U$ (resp. $W$) be the set of already-placed vertices $u \in W_i(G_1)$ whose preimage $u' \in Q_2$ satisfies $(u', w') \in E(G_2)$ (resp. $(w', u') \in E(G_2)$). Since $|Q_2| \le 2 + k + \ell$ and at most one of $s_1 \in B_1, t_1 \in B_N$ lies in $W_i(G_1)$ (as $N \ge 4$), we have $|U| + |W| \le k + \ell < m$. By $3$-layer $m$-e.c. of $G_1 = H$, pick a fresh vertex $w \in B_i \setminus (U \cup W)$ with $U \to w \to W$, and set $\sigma_2(w') := w$. Since every already-placed vertex in $B_i$ lies in $U \cup W$, $w$ is distinct from all previously placed vertices; edges to already-placed vertices in $W_i(G_1)$ match by choice of $w$, and edges to already-placed vertices outside $W_i(G_1)$ match automatically by invariant (I1) (both structures force the edge from higher layer to lower layer, or from $R$ to $L$ in $G_2$).

   Thus $\sigma_2$ (and its inverse $\pi_2 : P_2 := \sigma_2(Q_2) \to Q_2$) is a partial isomorphism satisfying $\mathrm{layer}_{G_1}(\sigma_2(w')) = \tilde{\lambda}(w')$ for all $w' \in Q_2$.

3. **Block 3 ($\exists \vec{z}$ in $G_1$).** Since $G_1 \models (\exists \vec{z})\,\psi(\vec{x}, \vec{y}, \vec{z}, s_1, t_1)$, choose $\vec{z} = (z_1, \dots, z_q) \in V(G_1)^q$ witnessing $G_1 \models \psi(\vec{x}, \vec{y}, \vec{z}, s_1, t_1)$.

   Set $P_3 := P_2 \cup \{z_1, \dots, z_q\}$. Since $p_{\min} - p_{\max} \ge q + 3$, there are at least $q + 2$ layers strictly between $p_{\max}$ and $p_{\min}$. As $|\{z_1, \dots, z_q\}| \le q < q + 2$, by the pigeonhole principle there exists an index $c$ with $p_{\max} < c < p_{\min}$ such that **no** vertex of $\{z_1, \dots, z_q\}$ lies in $B_c$. (Nor does any vertex of $P_2$, since $\mathrm{layer}_{G_1}(P_2) \subseteq [1, p_{\max}] \cup [p_{\min}, N]$.)

   For each $0 \le i < r$, define $\rho_i^L : \{\tilde{u}_i\} \cup (\mathrm{layer}_{G_1}(P_3) \cap (\tilde{u}_i, \tilde{u}_{i+1})) \cup \{\tilde{u}_{i+1}\} \to \{u_i, \dots, u_{i+1}\}$ as follows:
   - If $u_{i+1} - u_i \le 2q + 2$, then $\tilde{u}_{i+1} - \tilde{u}_i = u_{i+1} - u_i$; set $\rho_i^L(t) := u_i + (t - \tilde{u}_i)$.
   - If $u_{i+1} - u_i \ge 2q + 3$, then $\tilde{u}_{i+1} - \tilde{u}_i = 2q + 3$, and the interior set $S_i^L := \mathrm{layer}_{G_1}(P_3) \cap (\tilde{u}_i, \tilde{u}_{i+1}) \subseteq \mathrm{layer}_{G_1}(\{z_1, \dots, z_q\})$ has size $\le q$; let $\rho_i^L$ be the map given by Lemma 3.

   Symmetrically, for each $1 \le j \le s$, define $\rho_j^R : \{\tilde{v}_j\} \cup (\mathrm{layer}_{G_1}(P_3) \cap (\tilde{v}_j, \tilde{v}_{j+1})) \cup \{\tilde{v}_{j+1}\} \to \{v_j, \dots, v_{j+1}\}$ by exact translation if $v_{j+1} - v_j \le 2q + 2$, or by Lemma 3 if $v_{j+1} - v_j \ge 2q + 3$.

   Define the boundary absorption targets:
   $$\mathrm{target}_L := \min(u_r + 1,\, N) \in [1, N], \qquad \mathrm{target}_R := \max(v_1 - 1,\, 1) \in [1, N].$$
   Assign every vertex $w \in P_3$ a side-and-layer target $\lambda(w) = (\mathrm{side}(w), \ell(w)) \in \{L, R\} \times [1, N]$ by:
   - If $w \in P_2$: $\lambda(w) := (\mathrm{side}_{G_2}(\pi_2(w)), \mathrm{layer}_{G_2}(\pi_2(w)))$ (which agrees with the formulas below on $w$'s layer).
   - If $w \in P_3 \setminus P_2$ with layer $t := \mathrm{layer}_{G_1}(w)$:
     - $t \le a \implies (L, t)$;
     - $t = \tilde{u}_i$ ($1 \le i \le r$) $\implies (L, u_i)$;
     - $\tilde{u}_i < t < \tilde{u}_{i+1}$ ($0 \le i < r$) $\implies (L, \rho_i^L(t))$;
     - $p_{\max} < t < c \implies (L, \mathrm{target}_L)$;
     - $c < t < p_{\min} \implies (R, \mathrm{target}_R)$;
     - $\tilde{v}_j < t < \tilde{v}_{j+1}$ ($1 \le j \le s$) $\implies (R, \rho_j^R(t))$;
     - $t = \tilde{v}_j$ ($1 \le j \le s$) $\implies (R, v_j)$;
     - $t \ge b \implies (R, t)$.

   *(Note that the cases partition $[1, N] \setminus \{c\}$, and agree with $\pi_2$ on $P_2$ since $\mathrm{layer}_{G_1}(\sigma_2(w')) = \tilde{\lambda}(w')$.)*

   **Claim (Forced-direction invariant (I1')).** *For every pair $w_1, w_2 \in P_3$:*
   1. *If $\mathrm{side}(w_1) = L$ and $\mathrm{side}(w_2) = R$, then $\mathrm{layer}_{G_1}(w_2) - \mathrm{layer}_{G_1}(w_1) \ge 2$.*
   2. *If $\mathrm{side}(w_1) = \mathrm{side}(w_2)$ and $\ell(w_2) - \ell(w_1) \ge 2$, then $\mathrm{layer}_{G_1}(w_2) - \mathrm{layer}_{G_1}(w_1) \ge 2$.*

   *Proof of Claim.*
   1. $\mathrm{side}(w_1) = L \implies \mathrm{layer}_{G_1}(w_1) \le c - 1$, and $\mathrm{side}(w_2) = R \implies \mathrm{layer}_{G_1}(w_2) \ge c + 1$, so the difference is $\ge 2$.
   2. By symmetry between $L$ and $R$, assume $\mathrm{side}(w_1) = \mathrm{side}(w_2) = L$, and write $t_1 = \mathrm{layer}_{G_1}(w_1)$, $t_2 = \mathrm{layer}_{G_1}(w_2)$. Note that $\ell$ is weakly increasing in $t$ on $[1, c-1]$ (since $a < u_1 < \dots < u_r \le \mathrm{target}_L$, and each $\rho_i^L$ maps $(\tilde{u}_i, \tilde{u}_{i+1})$ strictly monotonically into $(u_i, u_{i+1})$). Hence $\ell(w_2) - \ell(w_1) \ge 2$ implies $t_1 < t_2$. Suppose for contradiction that $t_2 = t_1 + 1$:
      - If $t_1, t_2 \le a$: $\ell(w_2) - \ell(w_1) = t_2 - t_1 = 1$, contradiction.
      - If $t_1, t_2 \in [\tilde{u}_i, \tilde{u}_{i+1}]$ for some $0 \le i < r$: by exact adjacency preservation of $\rho_i^L$ (both for translation and Lemma 3), $t_2 - t_1 = 1 \implies \ell(w_2) - \ell(w_1) = 1$, contradiction.
      - If $t_1, t_2 \in (p_{\max}, c)$: $\ell(w_1) = \ell(w_2) = \mathrm{target}_L$, difference $0$, contradiction.
      - Only remaining possibility: $t_1 = p_{\max} = \tilde{u}_r$ and $t_2 = p_{\max} + 1 < c$. Then $\ell(w_1) = u_r$ and $\ell(w_2) = \mathrm{target}_L = \min(u_r + 1, N)$, so $\ell(w_2) - \ell(w_1) \in \{0, 1\}$, contradiction!
      (Note: $t_1$ cannot be $\tilde{u}_i$ with $t_2 = \tilde{u}_i + 1$ crossing an interval boundary without both lying in $[\tilde{u}_i, \tilde{u}_{i+1}]$, because $\tilde{u}_0 = a$ and $\tilde{u}_i < \tilde{u}_{i+1}$ for all $i < r$.)
      The $R$-side is completely symmetric (using $\mathrm{target}_R = \max(v_1 - 1, 1)$ at $t_1 = p_{\min} - 1, t_2 = p_{\min}$). $\square$

   Finally, extend $\pi_2$ to a partial bijection $\pi_3 : P_3 \to V(G_2)$ by placing the distinct vertices of $P_3 \setminus P_2$ one by one in arbitrary order. When placing $w \in P_3 \setminus P_2$ into layer $j := \ell(w)$ of side $S := \mathrm{side}(w)$ (which is a copy of $H$), let $U$ (resp. $W$) be the set of already-placed vertices $u' \in W_j(S)$ whose preimage $u \in P_3$ satisfies $(u, w) \in E(G_1)$ (resp. $(w, u) \in E(G_1)$). Since $|P_3| \le 2 + k + \ell + q$ and $s_2 \in L, t_2 \in R$ lie on opposite sides (so at most one lies in $W_j(S)$), we have $|U| + |W| \le k + \ell + q < m$. By $3$-layer $m$-e.c. of $S \cong H$, choose a fresh vertex $w' \in S_j \setminus (U \cup W)$ satisfying $U \to w' \to W$, and set $\pi_3(w) := w'$.

   Because every already-placed vertex in $S_j$ lies in $U \cup W$, $w'$ is distinct from all previously placed vertices. Every edge between $w'$ and an already-placed vertex $u'$ matches the edge between $w$ and $u$:
   - if $u' \in W_j(S)$, by the choice of $w'$;
   - if $u' \notin W_j(S)$ (either opposite side or same side with $|\ell(w) - \ell(u)| \ge 2$), by the Claim above (the forced edge direction in $G_2$ agrees with the forced edge direction in $G_1$!).

   Put $\vec{z}' := (\pi_3(z_1), \dots, \pi_3(z_q)) \in V(G_2)^q$. Then $\pi_3$ is a partial isomorphism from $(G_1, s_1, t_1, \vec{x}, \vec{y}, \vec{z})$ to $(G_2, s_2, t_2, \vec{x}', \vec{y}', \vec{z}')$. Since $\psi$ is quantifier-free and $G_1 \models \psi(\vec{x}, \vec{y}, \vec{z}, s_1, t_1)$, it follows that $G_2 \models \psi(\vec{x}', \vec{y}', \vec{z}', s_2, t_2)$, contradicting the choice of $\vec{y}'$. $\square$

---

## 5. Immediate Consequences

Since $\Sigma_1 \cup \Pi_1 \cup \Sigma_2 \cup \Pi_2 \subseteq \mathcal{B}(\Sigma_2) \subseteq \Sigma_3$ (write any Boolean combination of $\Sigma_2$ and $\Pi_2$ sentences in DNF, merge each conjunction of $\Sigma_2$ and $\Pi_2$ sentences into a single $\Sigma_3$ sentence by renaming bound variables and pulling $\exists^* \forall^* \exists^*$ outward, and pull the disjunction into $\Sigma_3$), Theorem 1 immediately implies:

1. $\mathrm{TRP} \notin \Sigma_3$,
2. $\mathrm{TRP} \notin \mathcal{B}(\Sigma_2)$ (so no non-prenex formula of quantifier alternation depth $\le 2$ defines $\mathrm{TRP}$, even on finite tournaments),
3. $\mathrm{TRP} \notin \Sigma_2 \cup \Pi_2 \cup \Sigma_1 \cup \Pi_1$,
4. $\mathrm{TRP} \in \Pi_3 \setminus \Sigma_3$, so Tantau's prenex $\Pi_3$ alternation depth (3 blocks, starting with $\forall$) is strictly optimal.

*(Note: this completely settles the order-free question posed in `ECCC TR01-092`, Conclusion, p. 9. It does not address the alternation depth of $\mathrm{TRP}$ when a linear order $<$ or $\mathrm{BIT}$ predicate is added to the vocabulary.)*
