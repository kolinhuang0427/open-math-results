# Proof: $\mathrm{Exact}\text{-}(k, \{1\}, \mathbb{N})\text{-Partition}$ Is $\mathsf{DP}$-Complete for All $k \ge 4$

We improve Row $\sigma = \{1\}, \rho = \mathbb{N}$ of Table 2 (and Theorem 17(4), p. 14 & §6, p. 18) of T. Riege and J. Rothe, *Completeness in the Boolean Hierarchy: Exact-Four-Colorability, Minimal Graph Uncolorability, and Exact Domatic Number Problems*, `ECCC TR06-036` (Feb 7, 2006) — surveying `[RR04a]` (*Theory of Computing Systems*, Dec 2004) — from **`2 | 5`** to **`2 | 4`**, and sharpen the corresponding Boolean-hierarchy completeness from $M_r = \{4r+1, \dots, 6r-1\}$ to $M_r = \{3r+1, \dots, 5r-1\}$. We also record the exact reduction between the first two `?` cells in column $\rho = \{0, 1\}$.

---

## 1. Definitions (`ECCC TR06-036`, §5.1–§5.2)

All graphs $G = (V, E)$ are finite, simple, and undirected, with $N_G(u) := \{w \in V : \{u, w\} \in E\}$. Set $\mathbb{N} := \{0, 1, 2, \dots\}$ and $\mathbb{N}^+ := \{1, 2, 3, \dots\}$.

For $\sigma, \rho \subseteq \mathbb{N}$ and $k \in \mathbb{N}^+$:
- A subset $U \subseteq V$ is a *$(\sigma, \rho)$-set* of $G$ iff $|N_G(u) \cap U| \in \sigma$ for all $u \in U$, and $|N_G(u) \cap U| \in \rho$ for all $u \notin U$.
- A *$(k, \sigma, \rho)$-partition* of $G$ is a partition $V = V_1 \sqcup \cdots \sqcup V_k$ into $k$ pairwise disjoint $(\sigma, \rho)$-sets. (Note: for $\sigma = \{0\}$ or $\sigma = \{1\}$ and $\rho \in \{\mathbb{N}, \{0, 1\}\}$, an empty set $V_i = \emptyset$ is vacuously a $(\sigma, \rho)$-set since $0 \in \rho$. Thus $(k, \sigma, \rho)\text{-Partition}$ is a minimum problem: $(k, \sigma, \rho)\text{-Partition} \subseteq (k+1, \sigma, \rho)\text{-Partition}$ for all $k \ge 1$. Under the alternative convention requiring every $V_i \neq \emptyset$, monotonicity holds on the exact-parameter class $\chi_{\sigma,\rho}(G) := \min\{k \ge 1 : G \in (k, \sigma, \rho)\text{-Partition}\}$, and Proposition 1 below holds identically under both conventions.)
- For $k \ge 2$ and $\sigma \in \{\{0\}, \{1\}\}, \rho \in \{\mathbb{N}, \{0, 1\}\}$,
  $$\mathrm{Exact}\text{-}(k, \sigma, \rho)\text{-Partition} \;:=\; (k, \sigma, \rho)\text{-Partition} \setminus (k - 1, \sigma, \rho)\text{-Partition}.$$
  Equivalently, $\chi_{\sigma, \rho}(G) = k$ (with the convention $\chi_{\sigma, \rho}(G) = \infty$ if $G$ admits no $(k, \sigma, \rho)$-partition for any $k$). For any finite nonempty set $M \subseteq \{2, 3, \dots\}$, define
  $$\mathrm{Exact}\text{-}M\text{-}(\sigma, \rho)\text{-Partition} \;:=\; \{G : \chi_{\sigma, \rho}(G) \in M\}.$$
- Recall that $\mathrm{Exact}\text{-}(k, \{0\}, \mathbb{N})\text{-Partition} = \mathrm{Exact}\text{-}k\text{-Colorability} = \{G : \chi(G) = k\}$, and $\mathrm{Exact}\text{-}M_r\text{-Colorability} = \{G : \chi(G) \in M_r\}$.
- In a $(k, \{1\}, \mathbb{N})$-partition, each nonempty part $V_i$ induces a $1$-regular subgraph (an induced matching covering $V_i$). In a $(k, \{0\}, \{0, 1\})$-partition, each part is independent and no vertex outside $V_i$ has two neighbors in $V_i$ — equivalently, a proper $k$-coloring of the graph square $G^2$ (edges between distinct vertices at distance $\le 2$ in $G$).

*(Note on `TR02-068` isolate-free convention.)* `ECCC TR02-068` §2 assumes graphs have no isolated vertices. Notice that the graph $\widehat{G}$ constructed below always satisfies $\delta(\widehat{G}) \ge 1$ (every vertex has degree at least $1$), and is finite and simple.

---

## 2. Universal Pendant-Leaf Equivalence

For any finite simple graph $G = (V, E)$, define $\widehat{G}$ by attaching one fresh degree-$1$ pendant leaf $\ell_u$ to every vertex $u \in V$:
$$V(\widehat{G}) \;:=\; V \sqcup \{\ell_u : u \in V\}, \qquad E(\widehat{G}) \;:=\; E \sqcup \bigl\{\{u, \ell_u\} : u \in V\bigr\}.$$
Clearly $G \mapsto \widehat{G}$ is deterministic logspace (hence polynomial-time) computable, outputs a finite simple graph with $\delta(\widehat{G}) \ge 1$ (if $V \neq \emptyset$), and preserves planarity, bipartiteness, and connectedness.

**Proposition 1 (Pendant-Leaf Equivalence).** *For every finite simple graph $G = (V, E)$, every integer $k \ge 1$, and both $\rho \in \{\mathbb{N}, \{0, 1\}\}$:*
$$\widehat{G} \in (k, \{1\}, \rho)\text{-Partition} \;\Longleftrightarrow\; G \in (k, \{0\}, \rho)\text{-Partition}.$$
*Moreover, the exact same equivalence holds if all $k$ parts are required to be nonempty.*

*Proof.*
- **($\Longleftarrow$)** Let $V = V_1 \sqcup \cdots \sqcup V_k$ be a $(k, \{0\}, \rho)$-partition of $G$ (with color function $c : V \to [k]$, $V_i = c^{-1}(i)$). For each $i \in [k]$, set
  $$\widehat{V}_i \;:=\; V_i \sqcup \{\ell_u : u \in V_i\}.$$
  Then $V(\widehat{G}) = \widehat{V}_1 \sqcup \cdots \sqcup \widehat{V}_k$, and $\widehat{V}_i \neq \emptyset \iff V_i \neq \emptyset$. Fix any $i \in [k]$ and any vertex $w \in V(\widehat{G})$:
  1. *If $w \in \widehat{V}_i$:* If $w = \ell_u$ with $u \in V_i$, then $N_{\widehat{G}}(\ell_u) = \{u\} \subseteq \widehat{V}_i$, so $|N_{\widehat{G}}(w) \cap \widehat{V}_i| = 1$. If $w = u \in V_i$, then $N_{\widehat{G}}(u) \cap \widehat{V}_i = (N_G(u) \cap V_i) \sqcup \{\ell_u\}$; since $|N_G(u) \cap V_i| = 0$ (as $V_i$ is a $(\{0\}, \rho)$-set), we get $|N_{\widehat{G}}(u) \cap \widehat{V}_i| = 1$.
  2. *If $w \notin \widehat{V}_i$:* If $w = \ell_u$ with $u \notin V_i$, then $N_{\widehat{G}}(\ell_u) = \{u\}$ is disjoint from $\widehat{V}_i$, so $|N_{\widehat{G}}(w) \cap \widehat{V}_i| = 0 \in \rho$ (since $0 \in \rho$ for both $\rho = \mathbb{N}$ and $\rho = \{0, 1\}$). If $w = u \notin V_i$, then $\ell_u \notin \widehat{V}_i$, so $N_{\widehat{G}}(u) \cap \widehat{V}_i = N_G(u) \cap V_i$, giving $|N_{\widehat{G}}(u) \cap \widehat{V}_i| = |N_G(u) \cap V_i| \in \rho$.
  Hence every $\widehat{V}_i$ is a $(\{1\}, \rho)$-set of $\widehat{G}$.

- **($\implies$)** Let $V(\widehat{G}) = \widehat{V}_1 \sqcup \cdots \sqcup \widehat{V}_k$ be a $(k, \{1\}, \rho)$-partition of $\widehat{G}$, and set $V_i := \widehat{V}_i \cap V$ for each $i \in [k]$, so $V = V_1 \sqcup \cdots \sqcup V_k$. First consider any $u \in V$, and let $i \in [k]$ be the unique index such that $\ell_u \in \widehat{V}_i$. Because $N_{\widehat{G}}(\ell_u) = \{u\}$ and $|N_{\widehat{G}}(\ell_u) \cap \widehat{V}_i| = 1$, we must have $u \in \widehat{V}_i$ (hence $\ell_u \in \widehat{V}_j \iff u \in \widehat{V}_j$ for all $j \in [k]$). Consequently, $\widehat{V}_i = V_i \sqcup \{\ell_u : u \in V_i\}$ for every $i \in [k]$, which immediately gives $V_i \neq \emptyset \iff \widehat{V}_i \neq \emptyset$. Now fix any $i \in [k]$ and any $u \in V$:
  1. *If $u \in V_i$:* Since $u \in \widehat{V}_i$ and $\ell_u \in N_{\widehat{G}}(u) \cap \widehat{V}_i$, we have $1 = |N_{\widehat{G}}(u) \cap \widehat{V}_i| = |N_G(u) \cap V_i| + 1$, forcing $|N_G(u) \cap V_i| = 0 \in \{0\}$.
  2. *If $u \notin V_i$:* Since $u \notin \widehat{V}_i$ and $\ell_u \notin \widehat{V}_i$, we have $|N_G(u) \cap V_i| = |N_{\widehat{G}}(u) \cap \widehat{V}_i| \in \rho$.
  Hence every $V_i$ is a $(\{0\}, \rho)$-set of $G$. $\square$

*(Remark on $V = \emptyset$ and isolated vertices.)* If $G$ has an isolated vertex $u$, then $\ell_u$ still forces $\ell_u$ and $u$ into the same part $\widehat{V}_i$, which induces $\{u, \ell_u\} \cong K_2$ ($1$-regular!). Under the nonempty-part convention, $\widehat{G}$ and $G$ have the exact same minimum and maximum numbers of nonempty parts (if $V \neq \emptyset$, $\min = \chi_{\{0\}, \rho}(G)$ and $\max = |V|$). If $V = \emptyset$, then $\widehat{G} = \emptyset$ too.

**Corollary 1 (Exact Parameter Equality and `?`-Cell Reduction).** *For every finite simple graph $G$ with $V(G) \neq \emptyset$, $\chi_{\{1\}, \mathbb{N}}(\widehat{G}) = \chi(G)$ and $\chi_{\{1\}, \{0, 1\}}(\widehat{G}) = \chi(G^2)$. Consequently, for every integer $k \ge 2$ and every finite nonempty set $M \subseteq \{2, 3, \dots\}$:*
$$\mathrm{Exact}\text{-}(k, \{0\}, \rho)\text{-Partition} \;\le_m^{\mathrm{L}}\; \mathrm{Exact}\text{-}(k, \{1\}, \rho)\text{-Partition},$$
$$\mathrm{Exact}\text{-}M\text{-}(\{0\}, \rho)\text{-Partition} \;\le_m^{\mathrm{L}}\; \mathrm{Exact}\text{-}M\text{-}(\{1\}, \rho)\text{-Partition}$$
*for both $\rho = \mathbb{N}$ and $\rho = \{0, 1\}$ (mapping the empty graph, if ever passed, to $K_2$ with $\chi_{\{1\}, \rho}(K_2) = 1 \notin \{k\} \cup M$).*

*Proof.* Immediate from Proposition 1: for $V(G) \neq \emptyset$, $\chi_{\{1\}, \rho}(\widehat{G}) = \chi_{\{0\}, \rho}(G)$, and for $G = \emptyset$ we have $\chi_{\{0\}, \rho}(\emptyset) = 0 \notin \{k\} \cup M$ while $\chi_{\{1\}, \rho}(K_2) = 1 \notin \{k\} \cup M$ (as the single edge $K_2$ itself forms a $(1, \{1\}, \rho)$-partition). $\square$

*(In particular, Corollary 1 for $\rho = \{0, 1\}$ reduces the second `?` cell $\mathrm{Exact}\text{-}(k, \{1\}, \{0, 1\})\text{-Partition}$ (`3 | ?`) in `TR06-036` Table 2 directly to the first `?` cell $\mathrm{Exact}\text{-}(k, \{0\}, \{0, 1\})\text{-Partition}$ (`4 | ?`): any $\mathsf{DP}$-completeness threshold $k_0$ for exact $k_0$-coloring of $G^2$ immediately gives $\mathsf{DP}$-completeness for $\mathrm{Exact}\text{-}(k_0, \{1\}, \{0, 1\})\text{-Partition}$.)*

---

## 3. Main Theorems (Closing Row $\sigma = \{1\}, \rho = \mathbb{N}$ to `2 | 4`)

Recall `ECCC TR06-036` Theorem 9 (p. 5, citing Rothe `[Rot03]` via Guruswami–Khanna `[GK00]`):

> **Theorem 9 (`TR06-036`).** *For every integer $r \ge 1$, the problem $\mathrm{Exact}\text{-}M_r\text{-Colorability}$ is $\mathsf{BH}_{2r}(\mathsf{NP})$-complete for $M_r := \{3r + 1, 3r + 3, \dots, 5r - 1\}$. In particular, for $r = 1$, $\mathrm{Exact}\text{-}4\text{-Colorability}$ is $\mathsf{DP}$-complete.*

Also recall the standard Boolean-hierarchy class $\mathsf{BH}_{2r}(\mathsf{NP})$ (Cai et al. 1988; `TR06-036` §2): a language $L$ belongs to $\mathsf{BH}_{2r}(\mathsf{NP})$ iff there exist languages $L_1, L_2, \dots, L_{2r} \in \mathsf{NP}$ with $L_1 \supseteq L_2 \supseteq \cdots \supseteq L_{2r}$ such that $L = \bigcup_{j=1}^r (L_{2j-1} \setminus L_{2j})$ (for $r = 1$, $\mathsf{BH}_2(\mathsf{NP}) = \mathsf{DP} = \{L_1 \setminus L_2 : L_1, L_2 \in \mathsf{NP}\}$).

**Theorem 1 (`TR06-036` Table 2 Row 3: `2 | 5` → `2 | 4`).** *For every fixed integer $k \ge 4$, $\mathrm{Exact}\text{-}(k, \{1\}, \mathbb{N})\text{-Partition}$ is $\mathsf{DP}$-complete (even restricted to connected, finite, simple, isolate-free graphs, and identically under both the possibly-empty and nonempty-part conventions).*

*Proof.*
- **Membership in $\mathsf{DP}$.** For each fixed $k \ge 1$, $(k, \{1\}, \mathbb{N})\text{-Partition} \in \mathsf{NP}$: a nondeterministic verifier guesses a map $c : V(H) \to [k]$ and checks in polynomial time that every vertex $u \in V(H)$ has exactly $1$ neighbor $w \in N_H(u)$ with $c(w) = c(u)$ (and, under the nonempty-part convention, that $c$ is surjective). Hence $\mathrm{Exact}\text{-}(k, \{1\}, \mathbb{N})\text{-Partition} = (k, \{1\}, \mathbb{N})\text{-Partition} \setminus (k - 1, \{1\}, \mathbb{N})\text{-Partition} \in \mathsf{DP}$ (`TR06-036` Fact 12).
- **$\mathsf{DP}$-hardness.** First, for any fixed $k \ge 4$, $\mathrm{Exact}\text{-}k\text{-Colorability}$ is $\mathsf{DP}$-complete: for $k = 4$ this is `TR06-036` Theorem 9 ($r = 1$), and for $k \ge 5$ the logspace map $G \mapsto G \oplus K_{k-4}$ (join with a clique of size $k - 4$) satisfies $\chi(G \oplus K_{k-4}) = \chi(G) + (k - 4)$, so $\chi(G \oplus K_{k-4}) = k \iff \chi(G) = 4$. (Note that $G \oplus K_{k-4}$ is automatically connected for $k \ge 5$; for $k = 4$, if $V(G) = \{v_1, \dots, v_n\}$ with $n \ge 2$, add a fresh length-$3$ path $v_t - a_t - b_t - v_{t+1}$ for each $1 \le t \le n - 1$, calling the result $G_{\mathrm{conn}}$; for $n = 1$ take $G_{\mathrm{conn}} := G$, and for $n = 0$ map to $K_2$. Then $G \mapsto G_{\mathrm{conn}}$ is trivially deterministic logspace, outputs a connected finite simple graph, and preserves $\chi(G)$ exactly whenever $\chi(G) \ge 3$ while keeping $\chi(G_{\mathrm{conn}}) \le 3$ whenever $\chi(G) \le 2$: for any $q \ge 3$, any proper $q$-coloring $c$ of $G$ extends across each length-$3$ path $v_t - a_t - b_t - v_{t+1}$ by picking $c(b_t) \in [q] \setminus \{c(v_t), c(v_{t+1})\}$ and then $c(a_t) \in [q] \setminus \{c(v_t), c(b_t)\}$, both nonempty since $q \ge 3$, properly coloring all three bridge edges $\{v_t, a_t\}, \{a_t, b_t\}, \{b_t, v_{t+1}\}$; conversely $G$ is a subgraph of $G_{\mathrm{conn}}$, so $\chi(G_{\mathrm{conn}}) \ge \chi(G)$. Hence $\chi(G_{\mathrm{conn}}) = 4 \iff \chi(G) = 4$.)
- Composing with Corollary 1 ($\rho = \mathbb{N}$), the deterministic logspace (hence poly-time) map $G \mapsto \widehat{G_{\mathrm{conn}}}$ (resp. $G \mapsto \widehat{G \oplus K_{k-4}}$ for $k \ge 5$) outputs a connected, finite, simple, isolate-free graph satisfying
  $$\chi_{\{1\}, \mathbb{N}}(\widehat{H}) = k \;\Longleftrightarrow\; \chi(H) = k \;\Longleftrightarrow\; \chi(G) = 4.$$
  Moreover, under the nonempty-part convention, since $k \ge 4$, any $(k, \{1\}, \mathbb{N})$-partition of $\widehat{H}$ into $k$ possibly-empty parts must have all $k$ parts nonempty (otherwise $\chi_{\{1\}, \mathbb{N}}(\widehat{H}) \le k - 1$, contradicting $\chi_{\{1\}, \mathbb{N}}(\widehat{H}) = k$); and $\widehat{H}$ has no $(k - 1, \{1\}, \mathbb{N})$-partition under either convention (by Proposition 1, since $\chi(H) = k$). Thus $\widehat{H} \in \mathrm{Exact}\text{-}(k, \{1\}, \mathbb{N})\text{-Partition}$ holds identically under both conventions. $\blacksquare$

**Theorem 2 (Sharper $\mathsf{BH}_{2r}(\mathsf{NP})$-Completeness).** *For every fixed integer $r \ge 1$ and $M_r := \{3r + 1, 3r + 3, \dots, 5r - 1\}$, $\mathrm{Exact}\text{-}M_r\text{-}(\{1\}, \mathbb{N})\text{-Partition}$ is $\mathsf{BH}_{2r}(\mathsf{NP})$-complete (even on connected, finite, simple, isolate-free graphs, and under both conventions).*

*Proof.*
- **Membership in $\mathsf{BH}_{2r}(\mathsf{NP})$.** Write the elements of $M_r$ in descending order as $a_1 > a_2 > \cdots > a_r$, where $a_j := 5r - 2j + 1$. Since $a_j - a_{j+1} = 2$, we have the strictly descending chain of positive integers
  $$a_1 > a_1 - 1 > a_2 > a_2 - 1 > \cdots > a_r > a_r - 1 \ge 3r \ge 3.$$
  Define $L_{2j-1} := (a_j, \{1\}, \mathbb{N})\text{-Partition}$ and $L_{2j} := (a_j - 1, \{1\}, \mathbb{N})\text{-Partition}$ for $1 \le j \le r$. Each $L_t \in \mathsf{NP}$. Under the possibly-empty-part convention, monotonicity $(q, \{1\}, \mathbb{N}) \subseteq (q + 1, \{1\}, \mathbb{N})$ gives $L_1 \supseteq L_2 \supseteq \cdots \supseteq L_{2r}$ and
  $$\bigcup_{j=1}^r (L_{2j-1} \setminus L_{2j}) \;=\; \{H : \chi_{\{1\}, \mathbb{N}}(H) \in M_r\} \;=\; \mathrm{Exact}\text{-}M_r\text{-}(\{1\}, \mathbb{N})\text{-Partition}.$$
  *(Under the nonempty-part convention, replace $L_t$ by $L'_t := \{H : \chi_{\{1\}, \mathbb{N}}(H) \le q_t\}$ where $q_{2j-1} = a_j, q_{2j} = a_j - 1$: $L'_t \in \mathsf{NP}$ because a verifier guesses $q' \in [q_t]$ and a surjective $(q', \{1\}, \mathbb{N})$-partition; again $L'_1 \supseteq \cdots \supseteq L'_{2r}$ and $\bigcup_{j=1}^r (L'_{2j-1} \setminus L'_{2j}) = \{H : \chi_{\{1\}, \mathbb{N}}(H) \in M_r\}$.)*
- **$\mathsf{BH}_{2r}(\mathsf{NP})$-hardness.** Every element of $M_r$ is at least $3r + 1 \ge 4$. Given $G$ (mapping $V(G) = \emptyset$ to $K_2$, with $\chi_{\{1\}, \mathbb{N}}(K_2) = 1 \notin M_r$), form the connected simple graph $G_{\mathrm{conn}}$ via consecutive-vertex length-$3$ bridges $v_t - a_t - b_t - v_{t+1}$ as in Theorem 1. If $\chi(G) \le 2$, then $\chi(G_{\mathrm{conn}}) \le 3$, so neither $\chi(G)$ nor $\chi(G_{\mathrm{conn}})$ lies in $M_r$ (since $\min M_r \ge 4$). If $\chi(G) \ge 3$, then $\chi(G_{\mathrm{conn}}) = \chi(G)$. Applying $G_{\mathrm{conn}} \mapsto \widehat{G_{\mathrm{conn}}}$ gives $\chi_{\{1\}, \mathbb{N}}(\widehat{G_{\mathrm{conn}}}) = \chi(G_{\mathrm{conn}})$ by Corollary 1, so
  $$\widehat{G_{\mathrm{conn}}} \in \mathrm{Exact}\text{-}M_r\text{-}(\{1\}, \mathbb{N})\text{-Partition} \;\Longleftrightarrow\; \chi(G) \in M_r \;\Longleftrightarrow\; G \in \mathrm{Exact}\text{-}M_r\text{-Colorability}.$$
  By `TR06-036` Theorem 9, $\mathrm{Exact}\text{-}M_r\text{-Colorability}$ is $\mathsf{BH}_{2r}(\mathsf{NP})$-complete, completing the proof. $\blacksquare$

---

## 4. Updated Status of `ECCC TR06-036` Table 2 Row $\sigma = \{1\}, \rho = \mathbb{N}$

| Row $(\sigma, \rho)$ | `TR06-036` Table 2 | This work | Remaining open |
|---|---|---|---|
| $(\{1\}, \mathbb{N})$ | `2 \| 5` (Thm. 17(4)) | **`2 \| 4`** (Thm. 1) | Only $k = 3$ |
| $(\{1\}, \mathbb{N})$, $\mathsf{BH}_{2r}(\mathsf{NP})$ | $\{4r+1, \dots, 6r-1\}$ (`TR06-036` p. 17) | **$\{3r+1, \dots, 5r-1\}$** (Thm. 2) | — |
| $(\{1\}, \{0, 1\})$ | `3 \| ?` | Reduces to $(\{0\}, \{0, 1\})$ (`4 \| ?`) (Cor. 1) | Absolute threshold |
