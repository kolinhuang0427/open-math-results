# Proof: Strict Inclusion of Set-Based Unfoldings in $\mathrm{FO}(\mathrm{Reg})$-Decidable Graphs

## 1. Question and Definitions

In *First-Order Logic with Reachability Predicates on Infinite Systems* (*FSTTCS 2010*, *LIPIcs* **8**:493–504, `doi:10.4230/LIPIcs.FSTTCS.2010.493`), Section 6, p. 503 (PDF p. 11), Stefan Schulz writes:

> "From graphs with decidable MSO theory we can generate members of the family of graphs having decidable $\mathrm{FO}(\mathrm{Reg})$ theories by set-based unfolding. Although not proven, we suppose that this family contains more graphs than obtainable in this way. And if so, how can this family be characterized?"

Recall Definition 3 (p. 498): for a graph structure $G = (V, (P_\gamma)_{\gamma \in \Gamma}, (E_\sigma)_{\sigma \in \Sigma})$ and a set of initial traces $I \subseteq V \times \wp_{\mathrm{fin}}(V)$ such that $v \in V_0$ for every $(v, V_0) \in I$, the **set-based unfolding** $\mathrm{SetUnf}_I(G) = (V', (P'_\gamma)_{\gamma \in \Gamma}, (E'_\sigma)_{\sigma \in \Sigma})$ is defined by:
1. $V' \subseteq V \times \wp_{\mathrm{fin}}(V)$ is the smallest set containing $I$ such that whenever $(v, V_0) \in V'$ and $(v, v') \in E_\sigma$ for some $\sigma \in \Sigma$, we have $(v', V_0 \cup \{v'\}) \in V'$. *(Remark: Definition 3(1) in the VoR PDF contains the harmless typographical slip `$(v, V_0 \cup \{v'\}) \in V'$`; the preceding paragraph and item (3) uniquely specify `$(v', V_0 \cup \{v'\}) \in V'$`.)*
2. $(v, V_0) \in P'_\gamma \iff v \in P_\gamma$.
3. $((v, V_0), (v', V'_0)) \in E'_\sigma \iff (v, v') \in E_\sigma$ and $V'_0 = V_0 \cup \{v'\}$.

Corollary 6 (p. 499) applies this to singleton initial traces $\mathrm{SetUnf}_{v_0}(G) := \mathrm{SetUnf}_{\{(v_0, \{v_0\})\}}(G)$. Write $E' := \bigcup_{\sigma \in \Sigma} E'_\sigma$ for the underlying unlabeled directed edge relation of $\mathrm{SetUnf}_I(G)$, and write $u \to^* w$ if there is a finite directed path (possibly of length $0$) from $u$ to $w$ in $(V', E')$.

We prove **YES** to Schulz's strict-inclusion conjecture — in fact, even for **arbitrary** graphs $G$ (not restricted to decidable MSO theory) and **arbitrary** (possibly infinite) initial trace sets $I$, not only $\mathrm{SetUnf}_{v_0}(G)$:
- No infinite strongly connected graph (in particular, $\mathbb{N}^2$ and $\mathbb{Z}^n$ for every $n \ge 1$),
- No graph containing an infinite backward directed path of distinct vertices (in particular, $(\mathbb{Z}, S)$),
- No graph containing a subgraph isomorphic to the acyclic directed grid $\mathbb{N}^2_+ = (\mathbb{N}^2, S_1, S_2)$ (even disregarding edge labels and predicates),
- And for singleton initial traces $\mathrm{SetUnf}_{v_0}(G)$, not even any finite directed cycle $C_m$ with $m \ge 2$,

is isomorphic to $\mathrm{SetUnf}_I(G)$ for any $G$ and $I$. Since $\mathbb{N}^2$, $\mathbb{Z}^n$, $(\mathbb{Z}, S)$, $\mathbb{N}^2_+$, and $C_m$ all have decidable $\mathrm{FO}(\mathrm{Reg})$ theories, the strict inclusion follows unconditionally.

---

## 2. Structural Obstructions for $\mathrm{SetUnf}_I(G)$

### Lemma 2.1 (Monotone Trace-Set Invariant and Finite Ancestor Cone)
*Let $H = \mathrm{SetUnf}_I(G)$ for any graph structure $G = (V, (P_\gamma), (E_\sigma))$ and any set of initial traces $I \subseteq V \times \wp_{\mathrm{fin}}(V)$ with $v \in V_0$ for all $(v, V_0) \in I$. Then:*
1. *(Well-formedness)* For every $(v, V_0) \in V'$, the set $V_0$ is finite and $v \in V_0$.
2. *(Monotonicity)* Whenever $(v, V_0) \to^* (w, W_0)$ in $(V', E')$, we have $V_0 \subseteq W_0$.
3. *(Finite ancestor cone)* For every $u = (w, W_0) \in V'$, the ancestor set $\mathrm{Anc}(u) := \{ x \in V' \mid x \to^* u \}$ satisfies $\mathrm{Anc}(u) \subseteq W_0 \times \wp(W_0)$, and hence $|\mathrm{Anc}(u)| \le |W_0| \cdot 2^{|W_0|} < \infty$.

*Proof.*
1. Holds for all $(v, V_0) \in I$ by hypothesis, and is preserved by the closure step $(v, V_0) \mapsto (v', V_0 \cup \{v'\})$ since $V_0 \cup \{v'\}$ is finite and contains $v'$.
2. For a single edge $((v, V_0), (v', V'_0)) \in E'$, Definition 3(3) gives $V'_0 = V_0 \cup \{v'\} \supseteq V_0$. Induction on path length yields $V_0 \subseteq W_0$.
3. If $x = (v, V_0) \in \mathrm{Anc}(u)$, then $V_0 \subseteq W_0$ by (2), and $v \in V_0 \subseteq W_0$ by (1). Hence $(v, V_0) \in W_0 \times \wp(W_0)$. Since $W_0$ is finite by (1), $|W_0 \times \wp(W_0)| = |W_0| \cdot 2^{|W_0|} < \infty$. $\square$

### Corollary 2.2 (Finite SCCs, No Infinite Backward Paths, and Singleton Cycles)
*Let $H = \mathrm{SetUnf}_I(G)$ be as in Lemma 2.1. Then:*
1. Every strongly connected component (SCC) of $(V', E')$ is finite. Indeed, if $C \subseteq V'$ is an SCC and $u = (w, W_0) \in C$, then $C \subseteq \mathrm{Anc}(u)$, so $|C| \le |W_0| \cdot 2^{|W_0|}$ (in fact, all $(v, V_0) \in C$ share the exact same set $W_0$ by monotonicity, giving $|C| \le |W_0|$).
2. $(V', E')$ contains no infinite backward directed path $u_0 \leftarrow u_1 \leftarrow u_2 \leftarrow \cdots$ of pairwise distinct vertices (since $\{u_k : k \ge 0\} \subseteq \mathrm{Anc}(u_0)$, which is finite).
3. If $I = \{(v_0, \{v_0\})\}$ (Corollary 6), then the SCC containing $(v_0, \{v_0\})$ has size $1$: by (1), every vertex $(v, V_0)$ in that SCC has $V_0 = \{v_0\}$ and $v \in V_0$, forcing $v = v_0$. In particular, no strongly connected graph with at least $2$ vertices (such as any directed cycle $C_m$ for $m \ge 2$) is isomorphic to $\mathrm{SetUnf}_{v_0}(G)$. $\square$

### Lemma 2.3 (Sharp Grid Obstruction / Diamond Lemma)
*Let $H = \mathrm{SetUnf}_I(G)$ be as in Lemma 2.1. For any integer $k \ge 1$, write $G_{k \times k}$ for the unlabeled directed grid graph on vertex set $\{0, \dots, k - 1\}^2$ with edges $(x, y) \to (x + 1, y)$ (for $x < k - 1$) and $(x, y) \to (x, y + 1)$ (for $y < k - 1$).*
1. *If $\iota : G_{k \times k} \hookrightarrow (V', E')$ is any injective graph homomorphism (not necessarily induced, ignoring edge labels and unary predicates), and $\iota(0, 0) = (v_{0,0}, W_{0,0})$, then $|W_{0,0}| \ge k^2 - 1$.*
2. *This bound is sharp for every $k \ge 2$: there exist a finite graph $G_k$ and a singleton initial trace $I_k = \{((0, 0), W_0)\}$ with $|W_0| = k^2 - 1$ such that $\mathrm{SetUnf}_{I_k}(G_k)$ is isomorphic to $G_{k \times k}$ with edge labels preserved. (For $k = 1$, $|W_{0,0}| \ge 1$ is strictly stronger than $k^2 - 1 = 0$, attained by $|W_0| = 1$.)*
3. *Consequently, $(V', E')$ contains no subgraph isomorphic to the infinite acyclic directed grid $\mathbb{N}^2_+ = (\mathbb{N}^2, S_1, S_2)$.*

*Proof.*
1. Write $\iota(x, y) = (v_{x,y}, W_{x,y})$ for $(x, y) \in \{0, \dots, k - 1\}^2$. For any $0 \le x < k - 1$ and $0 \le y < k - 1$, Definition 3(3) applied to the four edges of the unit square gives:
   $$W_{x+1, y} = W_{x, y} \cup \{v_{x+1, y}\}, \qquad W_{x, y+1} = W_{x, y} \cup \{v_{x, y+1}\},$$
   $$W_{x+1, y+1} = W_{x+1, y} \cup \{v_{x+1, y+1}\} = W_{x, y+1} \cup \{v_{x+1, y+1}\}.$$
   In particular, $v_{x+1, y} \in W_{x+1, y} \subseteq W_{x+1, y+1} = W_{x, y} \cup \{v_{x, y+1}, v_{x+1, y+1}\}$.
   - If $v_{x+1, y} = v_{x, y+1}$, then $W_{x+1, y} = W_{x, y} \cup \{v_{x+1, y}\} = W_{x, y} \cup \{v_{x, y+1}\} = W_{x, y+1}$, so $\iota(x+1, y) = \iota(x, y+1)$, contradicting injectivity of $\iota$.
   - If $v_{x+1, y} = v_{x+1, y+1}$, then (since $v_{x+1, y} \in W_{x+1, y}$) we have $W_{x+1, y+1} = W_{x+1, y} \cup \{v_{x+1, y+1}\} = W_{x+1, y}$, so $\iota(x+1, y+1) = \iota(x+1, y)$, contradicting injectivity of $\iota$.
   Hence $v_{x+1, y} \in W_{x, y}$, which forces $W_{x+1, y} = W_{x, y}$. Symmetrically, $v_{x, y+1} \in W_{x, y}$, forcing $W_{x, y+1} = W_{x, y}$.

   We now show by induction on $x + y$ that $W_{x, y} = W_{0, 0}$ for every $(x, y) \in D_k := \{0, \dots, k - 1\}^2 \setminus \{(k - 1, k - 1)\}$:
   - Base case $(x, y) = (0, 0)$: immediate.
   - Inductive step: let $(x, y) \in D_k \setminus \{(0, 0)\}$. Since $(x, y) \neq (k - 1, k - 1)$, either $y \le k - 2$ or $x \le k - 2$.
     - If $x \ge 1$ and $y \le k - 2$, then applying the unit-square identity at $(x - 1, y)$ yields $W_{x, y} = W_{x-1, y} = W_{0, 0}$ (by IH, since $(x - 1, y) \in D_k$).
     - Otherwise either $x = 0$ (so $y \ge 1$ and $x \le k - 2$) or $y = k - 1$ (so $x \le k - 2$ and $y \ge 1$, as $k \ge 2$); in both cases applying the unit-square identity at $(x, y - 1)$ yields $W_{x, y} = W_{x, y-1} = W_{0, 0}$ (by IH, since $(x, y - 1) \in D_k$).

   By Lemma 2.1(1), for every $(x, y) \in D_k$, we have $v_{x, y} \in W_{x, y} = W_{0, 0}$. Since $\iota$ is injective and all points of $\iota(D_k)$ share the same second coordinate $W_{0, 0}$, their first coordinates $v_{x, y}$ are pairwise distinct elements of $W_{0, 0}$. Therefore $|W_{0, 0}| \ge |D_k| = k^2 - 1$.

2. Let $V_k := \{0, \dots, k - 1\}^2$, let $G_k$ be the grid graph on $V_k$ with $S_1$-edges $((x, y), (x+1, y))$ and $S_2$-edges $((x, y), (x, y+1))$, and set $W_0 := V_k \setminus \{(k - 1, k - 1)\}$ (so $|W_0| = k^2 - 1$ and $(0, 0) \in W_0$ for $k \ge 1$) and $I_k := \{((0, 0), W_0)\}$. Every vertex $(x, y) \in W_0$ is reached with trace $((x, y), W_0)$, and $(k - 1, k - 1)$ is reached (via either $(k - 2, k - 1)$ or $(k - 1, k - 2)$ for $k \ge 2$) with trace $((k - 1, k - 1), V_k)$. Thus $\mathrm{SetUnf}_{I_k}(G_k) \cong G_k$ (for $k = 1$, $W_0 = \emptyset$ fails $(0,0) \in W_0$, so sharpness holds for all $k \ge 2$, while for $k = 1$, $|W_{0,0}| \ge 1$ is strictly stronger than $k^2 - 1 = 0$).

3. If $\iota : \mathbb{N}^2_+ \hookrightarrow (V', E')$ existed with $\iota(0, 0) = (v_{0,0}, W_{0,0})$, then restricting $\iota$ to $G_{k \times k}$ for any $k \ge 1$ would give $|W_{0,0}| \ge k^2 - 1$ by (1), contradicting the finiteness of $W_{0,0}$ (Lemma 2.1(1)). $\square$

---

## 3. Theorem 1 (Strict Inclusion)

**Theorem 1.** *The family of graphs with decidable $\mathrm{FO}(\mathrm{Reg})$ theory strictly contains the family of graphs isomorphic to $\mathrm{SetUnf}_I(G)$ for any graph structure $G$ (even without assuming $\mathrm{MSO}(G)$ decidable) and any initial trace set $I \subseteq V \times \wp_{\mathrm{fin}}(V)$ with $v \in V_0$ for all $(v, V_0) \in I$. In particular, it strictly contains all graphs obtainable by Corollary 6 ($\mathrm{SetUnf}_{v_0}(G)$ with $\mathrm{MSO}(G)$ decidable and $v_0$, finiteness MSO-definable).*

*Proof.* Every graph in the following list has a decidable $\mathrm{FO}(\mathrm{Reg})$ theory, yet fails to be isomorphic to $\mathrm{SetUnf}_I(G)$ for **any** $G$ and **any** $I$:
1. **The 2-dimensional undirected grid $\mathbb{N}^2 = (\mathbb{N}^2, S_1, \bar{S}_1, S_2, \bar{S}_2)$:** $\mathrm{FO}(\mathrm{Reg})$-decidable by Schulz's Theorem 1 (p. 495). Since $\mathbb{N}^2$ is infinite and strongly connected, it is excluded by Corollary 2.2(1).
2. **The grids $\mathbb{Z}^n = (\mathbb{Z}^n, (S_i, \bar{S}_i)_{1 \le i \le n})$ for all $n \ge 1$:** $\mathrm{FO}(\mathrm{Reg})$-decidable by reduction to Presburger arithmetic via Parikh images (Schulz §3, p. 497: $\mathrm{reach}_L(x, y)$ holds iff $y - x$ belongs to the effectively semi-linear Parikh image of $L$, counting each $S_i$ as $+e_i$ and $\bar{S}_i$ as $-e_i$). Excluded by Corollary 2.2(1) (infinite strongly connected).
3. **The directed line $(\mathbb{Z}, S)$:** $\mathrm{FO}(\mathrm{Reg})$-decidable by Parikh images (a word $w \in \{S\}^*$ connects $x$ to $y$ iff $y = x + |w|$ and $|w|$ lies in the ultimately periodic length set of $L$, definable in Presburger arithmetic $\mathrm{FO}(\mathbb{Z}, +, <)$). Excluded by Corollary 2.2(2) (contains the infinite backward directed path $0 \leftarrow -1 \leftarrow -2 \leftarrow \cdots$).
4. **The acyclic directed grid $\mathbb{N}^2_+ = (\mathbb{N}^2, S_1, S_2)$:** $\mathrm{FO}(\mathrm{Reg})$-decidable by Parikh images (Schulz §3, p. 496: $\mathrm{reach}_L(x, y)$ holds iff $y - x \in \mathrm{Parikh}(L)$, definable in Presburger arithmetic $\mathrm{FO}(\mathbb{N}, +, <)$). Notice $\mathbb{N}^2_+$ is even acyclic and has finite ancestor cones, yet is excluded by Lemma 2.3(3).
5. **For singleton $\mathrm{SetUnf}_{v_0}(G)$ (Corollary 6 specifically):** even the finite directed cycle $C_m = (\mathbb{Z}/m\mathbb{Z}, S)$ for any $m \ge 2$ is trivially $\mathrm{FO}(\mathrm{Reg})$-decidable (finite structure, and every $\mathrm{reach}_L$ is computable by a finite-state product), yet excluded by Corollary 2.2(3).

*(Minor remark on Lemma 2.3(2): for $k = 1$, $|W_0| \ge 1$ is attained by $G_1$ with $I_1 = \{((0,0), \{(0,0)\})\}$; for every $k \ge 2$, $|W_0| = k^2 - 1$ is attained exactly.)* $\square$

---

## 4. Explicit Non-Claims

1. This proof separates $\mathrm{FO}(\mathrm{Reg})$-decidable graphs from the **unquotiented** set-based unfolding class $\{\mathrm{SetUnf}_I(G)\}$ (covering Corollary 6 and Definition 3 verbatim). It does **not** separate $\mathrm{FO}(\mathrm{Reg})$-decidable graphs from the **quotient** class $\{\mathrm{SetUnf}_I(G)/{\sim} : \mathrm{MSO}(G)\text{ decidable},\; I, \sim, \text{finiteness MSO-definable}\}$ of Theorem 5. (Note that without requiring $\mathrm{MSO}(G)$ decidable, taking $(v, V_0) \sim (v', V'_0) \iff v = v'$ recovers any graph $G$ as $\mathrm{SetUnf}_I(G)/{\sim}$ with $I = \{(v, \{v\}) : v \in V\}$.)
2. We do not provide a complete characterization of the class of graphs with decidable $\mathrm{FO}(\mathrm{Reg})$ theory, nor do we address the second open question in §6 (VR trees vs. RSGTR graphs).
