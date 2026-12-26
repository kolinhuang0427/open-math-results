# Proof: A Polynomial-Time $2$-Approximation for Single-Source Uniform-Capacity $h$-Disconnecting Cuts

**Target:** Henning Bruhn, Jakub Černý, Alexander Hall, Petr Kolman, and Jiří Sgall, *"Single Source Multiroute Flows and Cuts on Uniform Capacity Networks"*, *Theory of Computing*, **4**(1), 2008, pp. 1–20 (`doi:10.4086/toc.2008.v004a001`, `CC BY-ND 2.0`), §4 (*Open problems*), p. 16.

---

## 1. Problem Formulation and Notation

An instance $I = (G, s, T, h)$ consists of:
- an undirected multigraph $G = (V, E)$ with uniform unit edge capacities ($n := |V|$, $m := |E|$; discard any self-loops, as they never cross cuts or affect edge-connectivity),
- a source vertex $s \in V$ and a set of sinks $T \subseteq V \setminus \{s\}$ ($k := |T| \ge 1$), and
- an integer connectivity threshold $h \ge 2$.

For any subset $U \subseteq V$, let $\delta_G(U) \subseteq E$ denote the multiset of edges of $G$ with exactly one endpoint in $U$. For $u \neq v \in V$, let $\lambda_G(u, v)$ denote the edge-connectivity between $u$ and $v$ in $G$ (which by Menger's theorem equals $\min \{|\delta_G(U)| : v \in U \subseteq V \setminus \{u\}\}$).

A subset $F \subseteq E$ is an **$h$-disconnecting cut** for $I$ if $\lambda_{G \setminus F}(s, t) \le h - 1$ for every $t \in T$. Let $C_h(I)$ be the minimum cardinality of an $h$-disconnecting cut.

After discarding from $T$ all sinks $t$ with $\lambda_G(s, t) < h$ in polynomial time (if none remain, return $F = \emptyset$, which is optimal), assume without loss of generality that $T \neq \emptyset$ and $\lambda_G(s, t) \ge h$ for every $t \in T$. (Hence $h \le m$ and $C_h(I) \ge 1$.)

Define the set family and shifted cut function:
$$\mathcal{F} := \{U \subseteq V \setminus \{s\} : U \cap T \neq \emptyset\}, \qquad f(U) := |\delta_G(U)| - (h - 1).$$
Since $\lambda_G(s, t) \ge h$ for all $t \in T$, we have $|\delta_G(U)| \ge h$ and thus $f(U) \in \mathbb{Z}_{\ge 1}$ for every $U \in \mathcal{F}$.

---

## 2. Main Theorem

**Theorem 1.** *There is a deterministic, strongly-polynomial-oracle (polynomial-time in $(n, m)$) algorithm that, given any single-source uniform-capacity instance $I = (G, s, T, h)$ with $h \ge 2$, computes a valid $h$-disconnecting cut $F \subseteq E$ satisfying*
$$|F| \le 2 \cdot C_h(I).$$
*When $|T| = 1$, the algorithm outputs an exact optimal cut ($|F| = C_h(I)$). In particular, this improves Corollary 3.2's $(2h - 2)$-approximation for every $h \ge 3$.*

*(Remark on the factor $2$: for every $h \ge 3$, the analysis via the dual LP below is tight — see Proposition 2.)*

---

## 3. Structural Lemmas

### Lemma 1 (Posimodular disjoint cut-cover)
*Let $F^* \subseteq E$ be any $h$-disconnecting cut for $I$, and let $H := G \setminus F^*$. Then there exists a collection of pairwise disjoint sets $U_1^*, \dots, U_p^* \in \mathcal{F}$ such that $T \subseteq \bigsqcup_{a=1}^p U_a^*$ and $|\delta_H(U_a^*)| \le h - 1$ for every $a \in \{1, \dots, p\}$.*

*Proof.* First, the family of such covers is non-empty: for each $t \in T$, since $\lambda_H(s, t) \le h - 1$, Menger's theorem gives a set $U_t \subseteq V \setminus \{s\}$ with $t \in U_t$ and $|\delta_H(U_t)| \le h - 1$.

Among all finite families $\mathcal{U} = \{U_1, \dots, U_p\} \subseteq \mathcal{F}$ covering $T$ with $|\delta_H(U_a)| \le h - 1$ for all $a$, choose one minimizing $\sum_{a=1}^p |U_a|$ (and subject to that minimizing $p$, so all sets are non-empty and in fact $U_a \cap T \neq \emptyset$).

Suppose for contradiction that $U_a \cap U_b \neq \emptyset$ for some $a \neq b$. Recall that the undirected multigraph cut function $|\delta_H(\cdot)|$ is **posimodular**: for all $A, B \subseteq V$,
$$|\delta_H(A \setminus B)| + |\delta_H(B \setminus A)| \le |\delta_H(A)| + |\delta_H(B)|.$$
*(Proof by edge counting: partition $V$ into $A \setminus B$, $B \setminus A$, $A \cap B$, and $V \setminus (A \cup B)$. An edge between $A \setminus B$ and $V \setminus (A \cup B)$ contributes $1$ to each side; between $A \setminus B$ and $A \cap B$ contributes $1$ to each side; between $A \setminus B$ and $B \setminus A$ contributes $2$ to each side; between $A \cap B$ and $V \setminus (A \cup B)$ contributes $0$ to the LHS and $2$ to the RHS; all other edges contribute $0$ to both sides. Symmetrically for $B \setminus A$.)*

Applying posimodularity to $U_a, U_b$ gives
$$|\delta_H(U_a \setminus U_b)| + |\delta_H(U_b \setminus U_a)| \le |\delta_H(U_a)| + |\delta_H(U_b)| \le 2(h - 1),$$
so without loss of generality $|\delta_H(U_a \setminus U_b)| \le h - 1$. Modify $\mathcal{U}$ by replacing $U_a$ with $U_a \setminus U_b$ (and deleting it if $(U_a \setminus U_b) \cap T = \emptyset$). Every sink in $U_a \cap U_b$ remains covered by $U_b$, every sink in $U_a \setminus U_b$ remains covered, $s \notin U_a \setminus U_b$, and $|U_a \setminus U_b| < |U_a|$ since $U_a \cap U_b \neq \emptyset$ — strictly decreasing $\sum |U_c|$, a contradiction. Hence $U_1^*, \dots, U_p^*$ are pairwise disjoint. $\square$

### Lemma 2 (Factor-$2$ dual LP bound)
*Let $\alpha = (\alpha_t)_{t \in T} \in \mathbb{R}_{\ge 0}^T$ satisfy the dual feasibility constraints*
$$\alpha(U \cap T) := \sum_{t \in U \cap T} \alpha_t \le f(U) = |\delta_G(U)| - (h - 1) \qquad \forall U \in \mathcal{F}. \tag{D}$$
*Then $\alpha(T) \le 2 \cdot C_h(I)$.*

*Proof.* Let $F^*$ be an optimal $h$-disconnecting cut ($|F^*| = C_h(I)$), let $H := G \setminus F^*$, and let $U_1^*, \dots, U_p^* \in \mathcal{F}$ be the pairwise disjoint cover of $T$ from Lemma 1. For each $a \in \{1, \dots, p\}$, since $\delta_G(U_a^*) = \delta_H(U_a^*) \sqcup (F^* \cap \delta_G(U_a^*))$ and $|\delta_H(U_a^*)| \le h - 1$, we have
$$\alpha(U_a^* \cap T) \le f(U_a^*) = |\delta_G(U_a^*)| - (h - 1) \le |\delta_G(U_a^*)| - |\delta_H(U_a^*)| = |F^* \cap \delta_G(U_a^*)|.$$
Because $U_1^*, \dots, U_p^*$ are pairwise disjoint and cover $T$, the sets $U_a^* \cap T$ partition $T$, and every edge $e = \{u, v\} \in F^*$ has at most two endpoints and hence belongs to $\delta_G(U_a^*)$ for at most two indices $a \in \{1, \dots, p\}$. Summing over $a = 1, \dots, p$ yields
$$\alpha(T) = \sum_{a=1}^p \alpha(U_a^* \cap T) \le \sum_{a=1}^p |F^* \cap \delta_G(U_a^*)| \le 2 |F^*| = 2 \cdot C_h(I). \quad \square$$

### Lemma 3 (Submodular uncrossing of dual-tight sets)
*Let $\alpha \in \mathbb{R}_{\ge 0}^T$ satisfy (D). Call $U \in \mathcal{F}$ **tight** if $\alpha(U \cap T) = f(U)$. If $A, B \in \mathcal{F}$ are both tight and $(A \cap B) \cap T \neq \emptyset$, then $A \cup B \in \mathcal{F}$ is also tight.*

*Proof.* Since $s \notin A$ and $s \notin B$, we have $s \notin A \cap B$ and $s \notin A \cup B$. Since $\emptyset \neq (A \cap B) \cap T \subseteq (A \cup B) \cap T$, both $A \cap B$ and $A \cup B$ lie in $\mathcal{F}$ and thus obey (D). By submodularity of the undirected multigraph cut function $|\delta_G(\cdot)|$,
$$|\delta_G(A \cup B)| + |\delta_G(A \cap B)| \le |\delta_G(A)| + |\delta_G(B)|.$$
Subtracting $2(h - 1)$ gives $f(A \cup B) + f(A \cap B) \le f(A) + f(B)$. Using tightness of $A, B$, modularity of $\alpha$, and feasibility of $A \cap B$:
$$f(A \cup B) \le \alpha(A \cap T) + \alpha(B \cap T) - f(A \cap B) = \alpha((A \cup B) \cap T) + \alpha((A \cap B) \cap T) - f(A \cap B) \le \alpha((A \cup B) \cap T).$$
Combined with feasibility of $A \cup B$ ($f(A \cup B) \ge \alpha((A \cup B) \cap T)$), equality holds: $A \cup B$ is tight. $\square$

---

## 4. Exact Polynomial-Time Algorithm and Proof of Theorem 1

### Algorithm `PD-2APPROX`
1. **Prune:** Remove from $T$ all sinks $t$ with $\lambda_G(s, t) < h$. If $T = \emptyset$, return $F = \emptyset$.
2. **Initialize:** Set $\alpha_t := 0$ for all $t \in T$, active set $A := T$, picked list $\mathcal{P} := \emptyset$, denominator bound $D := 1$.
3. **Dual growth loop:** While $A \neq \emptyset$:
   - Compute exactly (via Lemma 4 below) the minimum step size
     $$\Delta := \min_{\substack{U \in \mathcal{F} \\ U \cap A \neq \emptyset}} \frac{f(U) - \alpha(U \cap T)}{|U \cap A|}$$
     and a minimizing set $U^* \in \mathcal{F}$ with $U^* \cap A \neq \emptyset$.
   - Update $\alpha_t := \alpha_t + \Delta$ for every $t \in A$.
   - Append $U^*$ to $\mathcal{P}$, update $A := A \setminus U^*$, and update $D := D \cdot |U^* \cap A_{\mathrm{old}}|$.
4. **Uncross tight sets:** Repeatedly pick any two distinct sets $W_1, W_2 \in \mathcal{P}$ with $(W_1 \cap W_2) \cap T \neq \emptyset$, and replace them by $W_1 \cup W_2$. Let $\mathcal{W} = \{W_1, \dots, W_q\}$ be the resulting family.
5. **Construct cut:** For each $a \in \{1, \dots, q\}$, choose any subset $F_a \subseteq \delta_G(W_a)$ of cardinality $f(W_a) = |\delta_G(W_a)| - (h - 1)$, and return $F := \bigcup_{a=1}^q F_a$.

### Lemma 4 (Exact polynomial-time step-size oracle)
*In any iteration of Step 3, given dual-feasible $\alpha \in \mathbb{R}_{\ge 0}^T$ with all entries integer multiples of $1/D$ (for an integer $D \ge 1$) and non-empty $A \subseteq T$, both $\Delta$ and a minimizing set $U^*$ can be computed exactly in polynomial time using $O(k(\log(m+1) + \log D + \log k))$ exact max-flow computations.*

*Proof.* **Min-cut oracle.** For any rational $\lambda \ge 0$, define $\beta_t := \alpha_t + \lambda \mathbf{1}[t \in A] \ge 0$ for each $t \in T$. We claim we can compute
$$v(\lambda) := \min_{\substack{U \in \mathcal{F} \\ U \cap A \neq \emptyset}} \bigl(f(U) - \alpha(U \cap T) - \lambda |U \cap A|\bigr)$$
and a minimizing set $U_\lambda$ using $|A| \le k$ max-flow computations. For each $t_0 \in A$, build an undirected capacitated graph $G_{\lambda, t_0}$ from $G$ (unit capacities on edges of $E$) by adding a vertex $t^*$, adding an edge $\{t, t^*\}$ of capacity $\beta_t$ for each $t \in T \setminus \{t_0\}$ (omitted if $\beta_t = 0$), and contracting $\{t_0, t^*\}$ into a single sink vertex $z$ (summing parallel capacities and discarding self-loops). The $s$-$z$ cuts of $G_{\lambda, t_0}$ correspond bijectively to subsets $U \subseteq V \setminus \{s\}$ with $t_0 \in U$, and the capacity of the cut induced by $U$ is precisely
$$|\delta_G(U)| + \sum_{t \in T \setminus U} \beta_t = |\delta_G(U)| - \sum_{t \in U \cap T} \beta_t + \sum_{t \in T} \beta_t = \bigl(f(U) - \alpha(U \cap T) - \lambda |U \cap A|\bigr) + (h - 1) + \sum_{t \in T} \beta_t.$$
Subtracting the constant $(h - 1) + \sum_{t \in T} \beta_t$ and minimizing over all $t_0 \in A$ yields $v(\lambda)$ and $U_\lambda$ exactly. Moreover, since $U \cap A \neq \emptyset$ implies $|U \cap A| \ge 1$, we have $v(\lambda) < 0 \iff \Delta < \lambda$, and $v(\lambda) = 0 \iff \Delta = \lambda$ (with $U_\lambda$ achieving $\Delta$).

**Exact binary search.** First evaluate $v(0)$. Since $\alpha$ is dual-feasible, $v(0) \ge 0$; if $v(0) = 0$, return $\Delta = 0$ and $U^* = U_0$. Otherwise $\Delta > 0$. For any $t_0 \in A$, the singleton $\{t_0\} \in \mathcal{F}$ has ratio $\rho(\{t_0\}) = f(\{t_0\}) - \alpha_{t_0} \le |\delta_G(\{t_0\})| \le m < m + 1$. Initialize $\lambda_{\mathrm{lo}} := 0$, $\lambda_{\mathrm{hi}} := m + 1$, and $U^* := \{t_0\}$ (maintaining the invariant $\lambda_{\mathrm{lo}} \le \Delta \le \rho(U^*) < \lambda_{\mathrm{hi}}$).

Every candidate ratio $\rho(U) = \frac{f(U) - \alpha(U \cap T)}{|U \cap A|}$ equals $\frac{N_U}{D \cdot r_U}$ with $N_U \in \mathbb{Z}_{\ge 0}$ and $r_U = |U \cap A| \in \{1, \dots, k\}$. Hence any two distinct candidate ratios satisfy
$$\left|\frac{N_1}{D r_1} - \frac{N_2}{D r_2}\right| = \frac{|N_1 r_2 - N_2 r_1|}{D r_1 r_2} \ge \frac{1}{D k^2}.$$
Repeat while $\lambda_{\mathrm{hi}} - \lambda_{\mathrm{lo}} \ge \frac{1}{D k^2}$: set $\lambda_{\mathrm{mid}} := (\lambda_{\mathrm{lo}} + \lambda_{\mathrm{hi}})/2$ and compute $(v(\lambda_{\mathrm{mid}}), U_{\lambda_{\mathrm{mid}}})$. If $v(\lambda_{\mathrm{mid}}) < 0$, set $\lambda_{\mathrm{hi}} := \lambda_{\mathrm{mid}}$ and $U^* := U_{\lambda_{\mathrm{mid}}}$; otherwise set $\lambda_{\mathrm{lo}} := \lambda_{\mathrm{mid}}$.

The loop terminates after $\lfloor \log_2((m + 1) D k^2) \rfloor + 1$ iterations. At exit, $0 \le \rho(U^*) - \Delta < \lambda_{\mathrm{hi}} - \lambda_{\mathrm{lo}} < \frac{1}{D k^2}$, which forces $\rho(U^*) = \Delta$ identically. Return $U^*$ and $\Delta = \rho(U^*)$.

**Polynomial size bound.** Each iteration removes $r_i := |U_i^* \cap A_i| \ge 1$ vertices from $A$, so there are at most $k \le n$ iterations and $\sum_i r_i = k$. After $i$ iterations, $D_i = \prod_{j=1}^i r_j \le 3^{k/3} < 2^k$ (for positive integers summing to $k$, replacing any $r_j \ge 4$ by $2, r_j - 2$ never decreases the product, any $1$ can be absorbed when $k \ge 2$, and $2^3 < 3^2$, while $4 \cdot 3^{q-1} < 3^{q+1/3}$ and $2 \cdot 3^q < 3^{q+2/3}$; hence $\log_2 D_i < k$, improving the trivial $D_i \le k^k$ bound). Thus every rational number created during the algorithm (including $\lambda_{\mathrm{mid}}$) has bit-length $O(k + \log m) = \mathrm{poly}(n, \log m)$, and each iteration runs $O(k(k + \log m))$ max-flow calls (with strongly polynomial max-flow, e.g. Edmonds–Karp / push-relabel, running in time polynomial in $n, m$, and the capacity bit-length). $\square$

### Proof of Theorem 1
1. **Dual feasibility and tightness invariant.** Initially $\alpha = 0$ satisfies (D) since $f(U) \ge 1$ for all $U \in \mathcal{F}$. In each Step 3 iteration, for any $U \in \mathcal{F}$:
   - if $U \cap A = \emptyset$, then $\alpha(U \cap T)$ is unchanged, so (D) continues to hold;
   - if $U \cap A \neq \emptyset$, then $\alpha_{\mathrm{new}}(U \cap T) = \alpha(U \cap T) + \Delta |U \cap A| \le f(U)$ by minimality of $\Delta$, with equality for $U = U^*$.
   Moreover, once a sink $t$ is removed from $A$ (because $t \in U^*$), $\alpha_t$ is never modified again; hence every set $U^* \in \mathcal{P}$ remains tight at the end of Step 3, and every $t \in T$ belongs to at least one set in $\mathcal{P}$ (since Step 3 terminates only when $A = \emptyset$).
2. **Uncrossing (Step 4).** Each merge replaces two tight sets overlapping on $T$ by their union, which is tight by Lemma 3 and strictly decreases $|\mathcal{P}|$. At termination, $\mathcal{W} = \{W_1, \dots, W_q\} \subseteq \mathcal{F}$ consists of tight sets whose intersections $W_a \cap T$ are pairwise disjoint and cover $T$, i.e., $T = \bigsqcup_{a=1}^q (W_a \cap T)$.
3. **Feasibility of $F$ (Step 5).** Since $W_a \in \mathcal{F}$, $f(W_a) = |\delta_G(W_a)| - (h - 1) \in \{1, \dots, |\delta_G(W_a)|\}$, so choosing $F_a \subseteq \delta_G(W_a)$ of size $f(W_a)$ is valid. For every sink $t \in T$, let $a$ be the unique index with $t \in W_a \cap T$. Since $F_a \subseteq F$, we have $|\delta_{G \setminus F}(W_a)| \le |\delta_G(W_a) \setminus F_a| = h - 1$. Because $t \in W_a$ and $s \notin W_a$, Menger's theorem gives $\lambda_{G \setminus F}(s, t) \le h - 1$. Thus $F$ is a valid $h$-disconnecting cut.
4. **Approximation ratio.** Using tightness of each $W_a$, the partition $T = \bigsqcup_{a=1}^q (W_a \cap T)$, and Lemma 2:
   $$|F| = \left|\bigcup_{a=1}^q F_a\right| \le \sum_{a=1}^q |F_a| = \sum_{a=1}^q f(W_a) = \sum_{a=1}^q \alpha(W_a \cap T) = \alpha(T) \le 2 \cdot C_h(I).$$
5. **Exactness for $|T| = 1$.** If $T = \{t\}$, Step 3 terminates in $1$ iteration with $\alpha_t = \min_{t \in U \subseteq V \setminus \{s\}} (|\delta_G(U)| - (h - 1)) = \lambda_G(s, t) - (h - 1)$. Conversely, any $h$-disconnecting cut $F^*$ leaves some $U$ separating $t$ from $s$ with $|\delta_{G \setminus F^*}(U)| \le h - 1$, forcing $|F^*| \ge |\delta_G(U)| - (h - 1) \ge \alpha_t$. Thus $|F| = \alpha_t = C_h(I)$. $\square$

---

## 5. Tightness Remarks

**Proposition 2 (Tightness of factor $2$ and of Corollary 3.2's $F_1$ bound).** *For every integer $h \ge 3$, consider the $3$-vertex multigraph $G_h$ on $\{s, t_1, t_2\}$ with $h - 1$ parallel edges between $s$ and $t_1$, $h - 1$ parallel edges between $s$ and $t_2$, and $1$ edge $e = \{t_1, t_2\}$, with $T = \{t_1, t_2\}$. Then:*
1. $C_h(I) = 1$ (uniquely achieved by $F^* = \{e\}$),
2. $F_1(I) = 2h - 2 = (2h - 2) C_h(I)$ (so Bruhn et al.'s Theorem 3.1 / Corollary 3.2 ratio $2h - 2$ is exact), and
3. *the dual LP optimum is $\mathrm{OPT}_{\mathrm{dual}} = 2 = 2 \cdot C_h(I)$ (achieved by $\alpha_{t_1} = \alpha_{t_2} = 1$, since $f(\{t_1\}) = f(\{t_2\}) = 1$ and $f(\{t_1, t_2\}) = 2h - 2 - (h - 1) = h - 1 \ge 2$), so `PD-2APPROX` can return $|F| = 2 = 2 C_h(I)$ if $F_1, F_2$ pick distinct edges incident to $s$.*

*(Note: when $h = 2$, $f(\{t_1, t_2\}) = 1$, so $\alpha_{t_1} = \alpha_{t_2} = 1/2$ and `PD-2APPROX` returns $|F| = 1 = C_2(I)$.)*

**Remark (Failure of component-wise `KEEP(h-1)` on a min classical $s$-$T$ cut).** Even refining Corollary 3.2 by taking a minimum classical $s$-$T$ cut $\delta_G(S)$ and keeping $h - 1$ edges per connected component of $G[S]$ yields asymptotic ratio $2h - 4$: take $s$, a Steiner vertex $v$, and $2k$ sinks $t_1, \dots, t_{2k}$ with $h - 2$ parallel edges $\{s, t_i\}$, $1$ edge $\{v, t_i\}$, and $k$ matching edges $\{t_{2j-1}, t_{2j}\}$ ($h \ge 4$). Deleting the $k$ matching edges drops every sink's degree to $h - 1$ (so $C_h(I) \le k$), whereas $S = \{v, t_1, \dots, t_{2k}\}$ is a single connected component with $|\delta_G(S)| = 2k(h - 2)$, so `KEEP(h-1)` deletes $2k(h - 2) - (h - 1) = (2h - 4)k - (h - 1)$ edges (ratio $2h - 4 - O(1/k)$). At $h = 10, k = 2$, `KEEP(9)` deletes $23$ edges against $C_{10}(I) = 2$ (ratio $11.5$), whereas `PD-2APPROX` deletes $4$ edges.

---

## Scope and Non-Claims

- This proof is **not externally peer-reviewed and not formalized in Lean 4**.
- It solves the single-source uniform-capacity $h$-disconnecting cut open problem in §4 p. 16 of *Theory of Computing* **4**(1), 2008, improving the approximation ratio from $2h - 2$ to $2$ for all $h \ge 2$ (strictly better for all $h \ge 3$).
- It does **not** address the second open problem in §4 p. 16 (general multiroute multicommodity disconnecting cuts with non-uniform capacities or multiple sources), nor whether a polynomial-time $(2 - \varepsilon)$-approximation or exact algorithm exists under uniform capacities.
- `verify.py` verifies the exact pure-integer scaled-capacity implementation of `PD-2APPROX` on finite multigraphs against exhaustive optimal $C_h(I)$ and checks tightness families, the `KEEP(h-1)` counterexample, uncrossing cases, and posimodularity/submodularity; it is not a machine-checked Lean 4 formalization.
