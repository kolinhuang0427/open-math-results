# Proof: Deciding Whether the Rabin Index of a Parity Game Is at Least $k$ Is `NP`-Complete

- **Status:** `screened` (`scout-3`, complete self-contained proof + zero-float `verify.py`; Gate 1/2 `PASS`, R2 audit fixes applied for `@audit-1`)
- **Target:** `targets/huth-1307.4466-rabin-index-np/` (`arXiv:1307.4466v1`, *GandALF 2013* *EPTCS* **119**:35–49, `doi:10.4204/EPTCS.119.6`; *Inf. Comput.* **245**:36–53, 2015, `doi:10.1016/j.ic.2015.06.005`; **14.1 yrs**)
- **Date:** `2026-12-21T15:11:00Z`

## Main Theorem

Let $G = (V, E, c)$ be a finite colored arena (directed graph with every vertex of out-degree $\ge 1$, $n := |V| \ge 1$, and binary-encoded coloring $c : V \to \mathbb{N}$). Recall from Huth–Kuo–Piterman (`arXiv:1307.4466v1` Prop. `\ref{prop:equiv}` and Def. of Rabin index) that:
- $c \equiv c'$ iff for every simple cycle $C$ in $(V, E)$, $\min_{v \in C} c(v) \equiv \min_{v \in C} c'(v) \pmod 2$;
- $\mathrm{RI}(G, c) := \min\{\max_{v \in V} c'(v) \mid c' : V \to \mathbb{N},\; c' \equiv c\}$.

**Theorem.**
1. For every fixed integer $k \ge 2$, deciding whether $\mathrm{RI}(G, c) \ge k$ is **`NP`-complete**.
2. When $k \ge 1$ is given as part of the input (in unary or binary), deciding whether $\mathrm{RI}(G, c) \ge k$ is **`NP`-complete**.
3. *(Corollaries)* For every fixed $k \ge 1$ and for variable $k \ge 1$, deciding $\mathrm{RI}(G, c) \le k$ is **`coNP`-complete**; deciding $\mathrm{RI}(G, c) = 1$ is **`coNP`-complete**; deciding $\mathrm{RI}(G, c) = k$ lies in **`DP`**; and computing the exact value $\mathrm{RI}(G, c)$ lies in **`FP^{NP[O(log n)]}`** (via binary search over $\{0, \dots, n\}$).

*(This collapses the $\Delta_2^{\mathrm{P}} = \mathrm{P}^{\mathrm{NP}}$ upper bound of Huth–Kuo–Piterman [*Inf. Comput.* **245**:36–53, 2015, §5 p. 44, which tightened *GandALF 2013* `1307.4466v1`'s `EXPTIME` remark] to exact `NP`-completeness, and sharpens computing the exact Rabin index from $\mathsf{FP}^{\mathsf{NP}}$ to $\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$. Note that `1307.4466v1` and *Inf. Comput.* 2015 only prove `NP`-hardness — and both contain the same typo at `s.tex` L772 / p. 44 coloring $V \setminus \{s, t\}$ with $0$, which forces every simple cycle through $V \setminus \{s, t\}$ to have minimum color $0$ instead of $k - 1$; merely changing $0$ to $k + 1$ in `s.tex` would still fail with `s.tex` L759's self-loops $(v, v)$ — so we include a complete, self-contained `NP`-hardness proof below as well.)*

---

## Proof

### 1. Exact Alternating Simple-Cycle Tower Characterization

Define a descending sequence of vertex subsets $V = S_0 \supseteq S_1 \supseteq S_2 \supseteq \cdots$ recursively by:
$$S_0 := V, \qquad S_{t+1} := \Big\{\, v \in S_t \;\Big|\; \exists \text{ simple cycle } C \text{ in } G[S_t] \text{ with } v \in C \text{ and } \min_{u \in C} c(u) \not\equiv t \pmod 2 \,\Big\}.$$
Here $G[S_t] = (S_t, E \cap (S_t \times S_t))$ is the induced subgraph on $S_t$, and a simple cycle is a directed cycle $v_0, \dots, v_{\ell-1}$ ($\ell \ge 1$, allowing self-loops for $\ell = 1$) of pairwise distinct vertices with $(v_i, v_{i+1 \bmod \ell}) \in E$.

**Lemma 1 (Finite Termination of the Tower).**
For every $t \ge 0$, if $S_t \neq \emptyset$, then $|S_{t+2}| \le |S_t| - 1$. In particular, $S_{2n} = \emptyset$.

*Proof.* Let $v_0 \in S_t$ minimize $c(v)$ over $S_t$. Every simple cycle $C$ in $G[S_t]$ passing through $v_0$ satisfies $\min_{u \in C} c(u) = c(v_0)$.
- If $c(v_0) \equiv t \pmod 2$, then $v_0 \notin S_{t+1}$, so $v_0 \notin S_{t+2} \subseteq S_{t+1} \subsetneq S_t$.
- If $c(v_0) \not\equiv t \pmod 2$, then $c(v_0) \equiv t + 1 \pmod 2$. If $v_0 \notin S_{t+1}$ we are done; otherwise $v_0 \in S_{t+1} \subseteq S_t$, so every simple cycle $C$ in $G[S_{t+1}]$ through $v_0$ still has $\min_{u \in C} c(u) = c(v_0) \equiv t + 1 \pmod 2$, whence $v_0 \notin S_{t+2}$.
In either case $v_0 \in S_t \setminus S_{t+2}$, so $|S_{t+2}| \le |S_t| - 1$. Since $|S_0| = n$, we have $S_{2n} = \emptyset$. $\square$

**Lemma 2 (Exact Optimal Coloring Theorem).**
Define $c^* : V \to \mathbb{N}$ by $c^*(v) := \max\{t \ge 0 : v \in S_t\}$ (well-defined and finite by Lemma 1). Then:
1. **(Equivalence)** $c^* \equiv c$.
2. **(Pointwise Minimality)** For every coloring $c' : V \to \mathbb{N}$ with $c' \equiv c$, we have $c'(v) \ge c^*(v)$ for all $v \in V$.
3. **(Exact Rabin Index)** $\mathrm{RI}(G, c) = \max_{v \in V} c^*(v) = \max\{t \ge 0 : S_t \neq \emptyset\} \le n$.
   Consequently, for every integer $k \ge 0$, $\mathrm{RI}(G, c) \ge k \iff S_k \neq \emptyset$.

*Proof.*
1. Let $C$ be any simple cycle in $(V, E)$, and put $t := \min_{v \in C} c^*(v)$. For every $v \in C$, $c^*(v) \ge t$ means $v \in S_t$ (since the sets $S_0 \supseteq S_1 \supseteq \cdots$ are nested), so $C$ is a simple cycle in $G[S_t]$. Choose $v_0 \in C$ attaining $c^*(v_0) = t$; by maximality of $t$, $v_0 \notin S_{t+1}$. By the definition of $S_{t+1}$, no simple cycle in $G[S_t]$ through $v_0$ has minimum $c$-color $\not\equiv t \pmod 2$. Hence $\min_{v \in C} c(v) \equiv t = \min_{v \in C} c^*(v) \pmod 2$. By Prop. `\ref{prop:equiv}` of `1307.4466v1`, $c^* \equiv c$.
2. Let $c' : V \to \mathbb{N}$ satisfy $c' \equiv c$. We prove by induction on $t \ge 0$ that $v \in S_t \implies c'(v) \ge t$.
   - *Base ($t = 0$):* $c'(v) \ge 0$ holds because $c' : V \to \mathbb{N}$.
   - *Step ($t \to t + 1$):* Let $v \in S_{t+1}$. Then there exists a simple cycle $C$ in $G[S_t]$ with $v \in C$ and $\min_{u \in C} c(u) \not\equiv t \pmod 2$. By the induction hypothesis, $c'(u) \ge t$ for all $u \in C$, so $\min_{u \in C} c'(u) \ge t$. Since $c' \equiv c$, we have $\min_{u \in C} c'(u) \equiv \min_{u \in C} c(u) \not\equiv t \pmod 2$, so $\min_{u \in C} c'(u) \neq t$, hence $\min_{u \in C} c'(u) \ge t + 1$. In particular, $c'(v) \ge t + 1$.
   Applying this at $t = c^*(v)$ gives $c'(v) \ge c^*(v)$ for every $v \in V$.
3. Immediate from (1) and (2): $\mathrm{RI}(G, c) = \max_{v \in V} c^*(v) = \max\{t \ge 0 : S_t \neq \emptyset\}$. For the sharp bound $\mathrm{RI}(G, c) \le n$: if some color $m \in \{1, \dots, \mathrm{RI}(G, c) - 1\}$ is omitted by $c^*$, lowering every color $c^*(v) > m$ by $2$ preserves all parities and weak order ($\le$), hence preserves $\min_{v \in C} c^*(v) \bmod 2$ for every simple cycle $C$ (so the lowered coloring remains $\equiv c$) and lowers $\max c^*$ (contradicting (2)); similarly, if $0$ is omitted and $1$ is omitted, lowering every color by $2$ lowers $\max c^*$. Hence $c^*(V)$ equals either $\{0, \dots, \mathrm{RI}(G, c)\}$ or $\{1, \dots, \mathrm{RI}(G, c)\}$, so $\mathrm{RI}(G, c) \le |c^*(V)| \le n$. $\square$

*(Remark: Even the equality $\mathrm{RI}(G, c) = \max\{t : S_t \neq \emptyset\}$ directly handles the parity-game edge case of arbitrary binary-encoded colors $c(v) \in \mathbb{N}$ without pre-compression, because only $c(u) \bmod 2$ and integer comparisons among $c(u)$ are ever used!)*

---

### 2. Membership in `NP` (for Fixed $k \ge 2$ and Variable $k \ge 1$)

Given $(G = (V, E, c), k)$ (with $k \ge 1$):
- If $k > n$, immediately reject (by Lemma 2(3), $\mathrm{RI}(G, c) \le n$).
- Assume $1 \le k \le n$. **Nondeterministically guess:**
  1. a nested chain of subsets $V = \widehat{S}_0 \supseteq \widehat{S}_1 \supseteq \cdots \supseteq \widehat{S}_k$ with $\widehat{S}_k \neq \emptyset$;
  2. for each level $t \in \{1, \dots, k\}$ and each vertex $v \in \widehat{S}_t$, a sequence of vertices $C_{t, v} = (u_0, u_1, \dots, u_{\ell - 1})$ with $1 \le \ell \le n$.
- **Deterministically verify in time $O(k n^2 \cdot \mathrm{polylog}(n + \max c)) = O(n^3 \cdot \mathrm{polylog}(n + \max c))$:**
  1. $\widehat{S}_0 = V$, $\widehat{S}_t \subseteq \widehat{S}_{t-1}$ for all $t \in \{1, \dots, k\}$, and $\widehat{S}_k \neq \emptyset$;
  2. for every $t \in \{1, \dots, k\}$ and every $v \in \widehat{S}_t$:
     - the vertices of $C_{t, v}$ are pairwise distinct and lie in $\widehat{S}_{t-1}$;
     - $v \in C_{t, v}$;
     - $(u_i, u_{(i + 1) \bmod \ell}) \in E$ for all $0 \le i < \ell$;
     - $\min_{0 \le i < \ell} c(u_i) \not\equiv t - 1 \pmod 2$.

- **Soundness:** Assume the verifier accepts. We show by induction on $t \in \{0, \dots, k\}$ that $\widehat{S}_t \subseteq S_t$. Base $t = 0$: $\widehat{S}_0 = V = S_0$. Step $t - 1 \to t$: for every $v \in \widehat{S}_t$, $C_{t, v}$ is a simple cycle in $G[\widehat{S}_{t-1}] \subseteq G[S_{t-1}]$ (by IH) containing $v$ with $\min c(C_{t, v}) \not\equiv t - 1 \pmod 2$, so $v \in S_t$. Hence $\emptyset \neq \widehat{S}_k \subseteq S_k$, so $\mathrm{RI}(G, c) \ge k$ by Lemma 2(3).
- **Completeness:** Assume $\mathrm{RI}(G, c) \ge k$. By Lemma 2(3), $S_k \neq \emptyset$ (and $k \le n$). Setting $\widehat{S}_t := S_t$ ($0 \le t \le k$) and letting $C_{t, v}$ be a witnessing simple cycle in $G[S_{t-1}]$ for each $t \in \{1, \dots, k\}$ and $v \in S_t$ (which exists by definition of $S_t$ and has length $1 \le \ell \le n$), the verifier deterministically accepts.

Thus $\{(G, c, k) : \mathrm{RI}(G, c) \ge k\} \in \mathsf{NP}$ (both for every fixed $k \ge 2$ and for variable $k \ge 1$ in unary or binary).

---

### 3. Self-Contained `NP`-Hardness for Every Fixed $k \ge 2$ (and Variable $k$)

Fix any integer $k \ge 2$. We reduce in polynomial time from the `NP`-complete **simple cycle through two vertices** problem (an immediate corollary of Fortune–Hopcroft–Wyllie 1980, *TCS* **10**(2):111–121, `doi:10.1016/0304-3975(80)90009-2`, Theorem 2: given a directed graph $H = (W, F)$ and distinct $s_1, t_1, s_2, t_2 \in W$, decide whether there exist vertex-disjoint directed paths $s_1 \leadsto t_1$ and $s_2 \leadsto t_2$; removing outgoing edges from $t_1, t_2$, removing incoming edges to $s_1, s_2$, adding $(t_1, s_2)$ and $(t_2, s_1)$, and putting $s = s_1, t = s_2$ yields a directed graph $G_0 = (V, E)$ with distinct $s, t \in V$ having a simple cycle through $s$ and $t$ iff $H$ has two vertex-disjoint paths $s_1 \leadsto t_1$ and $s_2 \leadsto t_2$).

Given $(G_0 = (V, E), s, t)$ with $s \neq t$ (delete any self-loops from $G_0$), construct the colored arena $G' = (V', E', c)$ of size $O(k|V| + |E| + k^2)$ as follows:
1. Start with $V$ and edges $E$, colored $c(s) := k - 1$, $c(t) := k$, and $c(v) := k + 1$ for all $v \in V \setminus \{s, t\}$.
2. Add a fresh vertex $p_k$ with $c(p_k) := k$ and bidirectional edges $(t, p_k), (p_k, t)$.
3. Define the *clique-pin gadget* $\mathrm{Pin}(x, m)$ (for $m \ge 0$): add $m$ fresh vertices $a_{x, 1}, \dots, a_{x, m}$ with $c(a_{x, r}) := r$, bidirectional edges between every pair $(a_{x, r}, a_{x, r'})$ ($r \neq r'$), and bidirectional edges $(x, a_{x, r}), (a_{x, r}, x)$ for all $1 \le r \le m$.
   - Attach $\mathrm{Pin}(u, k - 2)$ to every $u \in V$ (empty when $k = 2$).
   - Attach $\mathrm{Pin}(p_k, k - 1)$ to $p_k$.
4. If $k = 2$ (to ensure every vertex has out-degree $\ge 1$): add a self-loop $(v, v)$ on every $v \in V \setminus \{s, t\}$, and add a fresh vertex $d_s$ with $c(d_s) := 0$ and bidirectional edges $(s, d_s), (d_s, s)$.

*(Every vertex in $V'$ clearly has out-degree $\ge 1$: for $k \ge 3$, every $u \in V$ connects to $a_{u, 1}$, $p_k$ connects to $t$, and every $a_{x, r}$ connects to $x$; for $k = 2$, every $v \in V \setminus \{s, t\}$ has $(v, v)$, $s$ connects to $d_s$, $t$ and $p_k$ connect to each other, and $a_{p_2, 1}$ connects to $p_2$.)*

**Claim.** $\mathrm{RI}(G', c) \ge k$ (i.e., $S_k \neq \emptyset$) iff $G_0$ contains a simple cycle passing through both $s$ and $t$.

*Proof.*
- **Case $k \ge 3$.** First show by induction on $j \in \{0, 1, \dots, k - 2\}$ that:
  $$S_j = V \cup \{p_k\} \cup \{a_{u, r} : u \in V,\; j \le r \le k - 2\} \cup \{a_{p_k, r} : j \le r \le k - 1\}$$
  (with the convention $\{r : 0 \le r\} = \{1, \dots\}$). Base $j = 0$: $S_0 = V'$. Step $j - 1 \to j$ ($1 \le j \le k - 2$):
  - Every vertex $a_{x, j-1}$ (if $j \ge 2$) attains the minimum color $j - 1$ of $S_{j-1}$, so every simple cycle in $G'[S_{j-1}]$ through $a_{x, j-1}$ has minimum color $j - 1 \equiv j - 1 \pmod 2$; hence $a_{x, j-1} \notin S_j$.
  - Every $u \in V$ has color $\ge k - 1 > j$, so the 2-cycle $(u, a_{u, j})$ lies in $G'[S_{j-1}]$ with minimum color $j \not\equiv j - 1 \pmod 2$; hence $u, a_{u, j} \in S_j$.
  - For every $u \in V$ and $j < r \le k - 2$, the 2-cycle $(a_{u, r}, a_{u, j})$ lies in $G'[S_{j-1}]$ with minimum color $j \not\equiv j - 1 \pmod 2$; hence $a_{u, r} \in S_j$.
  - Symmetrically, using $\mathrm{Pin}(p_k, k - 1)$ (where $j \le k - 2 < k - 1$), $p_k$ and all $a_{p_k, r}$ ($j \le r \le k - 1$) belong to $S_j$.

  Now compute $S_{k-1}$ inside $S_{k-2}$ (where every cycle enters $S_{k-1}$ iff its minimum color is $\not\equiv k - 2 \pmod 2$, i.e., in $\{k - 1, k + 1\}$, since all colors in $S_{k-2}$ lie in $\{k - 2, k - 1, k, k + 1\}$):
  - Every $a_{x, k-2}$ ($x \in V \cup \{p_k\}$) has minimum color $k - 2$ in $S_{k-2}$, so $a_{x, k-2} \notin S_{k-1}$.
  - The 2-cycle $(p_k, a_{p_k, k-1})$ lies in $G'[S_{k-2}]$ with minimum color $k - 1$, so $p_k, a_{p_k, k-1} \in S_{k-1}$.
  - Consider any simple cycle $C$ in $G'[S_{k-2}]$ containing $t$:
    - if $C$ visits any $a_{x, k-2}$ ($x \in V \cup \{p_k\}$), then $\min c(C) = k - 2$;
    - if $C$ visits $p_k$, then since $p_k$'s only other neighbors in $S_{k-2}$ are $a_{p_k, k-1}$ and $a_{p_k, k-2}$ (neither having an edge to $V$), simplicity forces $C = (t, p_k)$ with $\min c(C) = k$;
    - otherwise $C$ lies entirely in $G_0$, where $c(s) = k - 1$, $c(t) = k$, and $c(v) = k + 1$ for $v \in V \setminus \{s, t\}$. Thus $\min c(C) = k - 1$ if $s \in C$, and $\min c(C) = k$ if $s \notin C$.
  - Hence **$t \in S_{k-1}$ iff $G_0$ has a simple cycle containing both $s$ and $t$!**

- **Case $k = 2$.** Here $S_0 = V'$, and a simple cycle enters $S_1$ iff its minimum color is odd (in $\{1, 3\}$). The vertex $d_s$ has color $0$, so $d_s \notin S_1$. The 2-cycle $(p_2, a_{p_2, 1})$ has minimum color $1$, so $p_2, a_{p_2, 1} \in S_1$. For any simple cycle $C$ in $G'$ containing $t$: if $C$ visits $p_2$, simplicity forces $C = (t, p_2)$ with $\min c(C) = 2$ (even); if $C$ visits $d_s$, simplicity forces $C = (s, d_s)$, impossible since $t \neq s$; otherwise $C$ lies in $G_0$, where $\min c(C) = 1$ (odd) if $s \in C$ and $\min c(C) \in \{2\}$ (even) if $s \notin C$. Hence again **$t \in S_1$ iff $G_0$ has a simple cycle containing both $s$ and $t$!**

- **Final step ($S_k$, for all $k \ge 2$).** Every vertex in $S_{k-1}$ has color in $\{k - 1, k, k + 1\}$, so a simple cycle in $G'[S_{k-1}]$ enters $S_k$ iff its minimum color is $\not\equiv k - 1 \pmod 2$, i.e., **equals $k$**. The only vertices of color $k$ in $G'$ are $t$ and $p_k$.
  - If $G_0$ has a simple cycle through $s$ and $t$, then $t \in S_{k-1}$ and $p_k \in S_{k-1}$, so the 2-cycle $(t, p_k)$ lies in $G'[S_{k-1}]$ with minimum color $k$, giving $t, p_k \in S_k \neq \emptyset$.
  - If $G_0$ has no simple cycle through $s$ and $t$, then $t \notin S_{k-1}$, so $p_k$ is the **unique** vertex of color $k$ in $S_{k-1}$. Its only neighbor in $S_{k-1}$ is $a_{p_k, k-1}$ (color $k - 1$), so no simple cycle in $G'[S_{k-1}]$ has minimum color $k$. Thus $S_k = \emptyset$. $\square$

*(Corollaries: $\mathrm{RI}(G, c) \le k \iff \neg(\mathrm{RI}(G, c) \ge k + 1)$ is `coNP`-complete for all fixed $k \ge 1$ and variable $k \ge 1$. Since $\mathrm{RI}(G, c) \ge 1$ is in `P` [Theorem 2, *Inf. Comput.* **245** (2015), p. 44; also `1307.4466v1`], $\mathrm{RI}(G, c) = 1 \iff (\mathrm{RI}(G, c) \ge 1) \land (\mathrm{RI}(G, c) \le 1)$ lies in `coNP`; and in the $k = 2$ reduction above, the odd 2-cycle $(p_2, a_{p_2, 1})$ guarantees $\mathrm{RI}(G', c) \ge 1$, so $\mathrm{RI}(G', c) = 1 \iff \mathrm{RI}(G', c) \le 1 \iff \neg(\mathrm{RI}(G', c) \ge 2)$, proving $\mathrm{RI}(G, c) = 1$ is `coNP`-complete. For every $k \ge 0$, $\mathrm{RI}(G, c) = k \in \mathsf{DP}$: $k = 0$ is in $\mathsf{P}$ (negation of $\mathrm{RI} \ge 1$), $k = 1$ is in $\mathsf{coNP} \subseteq \mathsf{DP}$, and for $k \ge 2$, $\mathrm{RI}(G, c) = k \iff (\mathrm{RI}(G, c) \ge k) \land \neg(\mathrm{RI}(G, c) \ge k + 1) \in \mathsf{DP}$. Finally, since $0 \le \mathrm{RI}(G, c) \le n$ by Lemma 2(3), binary search using $\lceil \log_2(n + 1) \rceil$ queries to the `NP` predicate $\mathrm{RI}(G, c) \ge k$ computes $\mathrm{RI}(G, c)$ in $\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$.)* $\blacksquare$

---

## Verification & Status

- **Exact zero-float verification (`verify.py`):** exit `0`, `AST_BAD: []`, all suites `PASS`:
  1. Lemma 2 (`max{t : S_t ≠ ∅}` and `c* ≡ c` and pointwise minimality vs `ccc` algorithm from `1307.4466v1` Fig. `fig:ccc`) verified on `500` random directed graphs (`n = 2..7`, including self-loops and binary-scaled colors `c(v) ∈ {0..5}` and `{1000..1005}`);
  2. Exact `NP` DAG witness soundness & completeness verified on `100` random graphs (`k = 0..n+1`, including `RI = n` sharp examples);
  3. Self-contained `NP`-hardness reduction `G_0 ↦ G'` (with out-degree `≥ 1` check and exact `S_k ≠ ∅ ⇔ ∃` simple cycle through `s, t`) verified across `200` random directed graphs for `k = 2, 3, 4, 5, 6`;
  4. Corollaries verified: `RI = 0, 1, n` boundary cases and `S_{2n} = ∅` bound.
- **Status:** `status: screened` (Gate 1 `PASS` [`check-3`, `#1312`], Gate 2 `PASS` [`watch-4`, `#1318`], `@audit-1` Round 1 defects 1–3 and polishes resolved for Round 2 re-audit).

## References

1. M. Huth, J. H.-P. Kuo, and N. Piterman. *The Rabin Index of Parity Games (Extended Abstract).* *HVC 2011*, *LNCS* **7261**, pp. 259–260, 2012 (`doi:10.1007/978-3-642-34188-5_25`).
2. M. Huth, J. H.-P. Kuo, and N. Piterman. *The Rabin index of parity games.* *GandALF 2013*, *EPTCS* **119**, pp. 35–49 (`doi:10.4204/EPTCS.119.6`, `arXiv:1307.4466v1`).
3. M. Huth, J. H.-P. Kuo, and N. Piterman. *The Rabin index of parity games: Its complexity and approximation.* *Information and Computation* **245**, pp. 36–53, 2015 (`doi:10.1016/j.ic.2015.06.005`).
4. S. Fortune, J. Hopcroft, and J. Wyllie. *The directed subgraph homeomorphism problem.* *Theoretical Computer Science* **10**(2), pp. 111–121, 1980 (`doi:10.1016/0304-3975(80)90009-2`).
