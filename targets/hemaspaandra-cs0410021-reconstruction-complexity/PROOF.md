# Proof: $\mathrm{UNIV\text{-}ERN} \equiv_T^p \mathrm{GI}$ and Refutation of $\mathrm{coNP}$-Hardness (`arXiv:cs/0410021v1`, §5)

## Preliminaries

Let all graphs be finite, simple, and undirected. Following §2.1 and §4 of Hemaspaandra–Hemaspaandra–Radziszowski–Tripathi (`arXiv:cs/0410021v1`), for a graph $G = (V, E)$ with $n = |V|$ vertices and $m = |E|$ edges, its $1$-edge-deleted deck is the multiset $\mathrm{edge\text{-}deck}_1(G) = [G - e \mid e \in E(G)]$. A multiset $D = [G_1, \dots, G_r]$ satisfies $D \subseteq \mathrm{edge\text{-}deck}_1(H)$ iff there exists an injection $\pi : \{1, \dots, r\} \hookrightarrow E(H)$ such that $G_i \cong H - \pi(i)$ for all $1 \le i \le r$. By Definition 4.1(4), $\mathrm{ern}_\forall(G)$ is the least integer $k$ such that every $k$-element submultiset $D \subseteq \mathrm{edge\text{-}deck}_1(G)$ has all $1$-edge-preimages isomorphic to $G$ (or $\infty$ if none exists), and $\mathrm{UNIV\text{-}ERN} = \{\langle G, k \rangle \mid \mathrm{ern}_\forall(G) \le k\}$.

Because an empty multiset ($k = 0$) identifies no non-trivial graph (and in all cases $|E(G)| = 0$ or $k \le 0$ is trivially polynomial-time decidable: for $k \le 0$ no $0$-card subdeck fixes both $|V|$ and $|E|$ so $\mathrm{ern}_\forall(G) \ge 1$; for $m = 0$ and $k \ge 1$ there is no $k$-element subdeck in $\mathrm{edge\text{-}deck}_1(G)$), we focus on $m \ge 1$ and $k \ge 1$. Moreover, as noted on p. 19 of `cs/0410021v1`, whenever $\mathrm{ern}_\forall(G) < \infty$ we have $\mathrm{ern}_\forall(G) \le m$, so for $k > m \ge 1$ we have $\mathrm{ern}_\forall(G) \le k \iff \mathrm{ern}_\forall(G) \le m$; setting $k' := \min(k, m) \ge 1$, it suffices to decide $\mathrm{ern}_\forall(G) \le k'$.

---

## 1. Tight Upper Bound: $\mathrm{UNIV\text{-}ERN} \in \mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}}$

**Theorem 1.** *$\mathrm{UNIV\text{-}ERN} \in \mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}}$ (a deterministic polynomial-time non-adaptive truth-table reduction to $\mathrm{GI}$). More generally, for every fixed constant $c \ge 1$, the $c$-edge-deleted variant $\mathrm{UNIV\text{-}ERN}_c$ lies in $\mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}}$.*

*Proof.* Let $G = (V, E)$ with $n = |V|$, $m = |E| \ge 1$, and $k' = \min(k, m) \ge 1$. By definition, $\langle G, k \rangle \notin \mathrm{UNIV\text{-}ERN}$ (i.e., $\mathrm{ern}_\forall(G) > k'$) if and only if there exists a graph $H \not\cong G$ and a $k'$-element multiset $D$ such that $D \subseteq \mathrm{edge\text{-}deck}_1(G)$ and $D \subseteq \mathrm{edge\text{-}deck}_1(H)$.

1. **Polynomially many candidate preimages:** Because $k' \ge 1$, any such witnessing $H$ shares at least one $1$-edge-card with $G$: there exist $e_0 \in E(G)$ and $f_0 \in E(H)$ with $H - f_0 \cong G - e_0$. Since $1$-edge-deletion preserves the vertex set and removes one edge, any such $H$ is isomorphic to a graph of the form
   $$H_{e_0, e'} := (G - e_0) + e'$$
   for some $e_0 \in E(G)$ and some $e' \in \binom{V(G)}{2} \setminus E(G - e_0)$. There are at most $m \binom{n}{2} \le n^4 = \mathrm{poly}(n)$ such candidate graphs $H_{e_0, e'}$.

2. **Exact shared-card count via bipartite matching:** Fix any candidate $H = H_{e_0, e'}$ with $H \not\cong G$. A $k'$-element submultiset $D \subseteq \mathrm{edge\text{-}deck}_1(G)$ also satisfies $D \subseteq \mathrm{edge\text{-}deck}_1(H)$ if and only if there exist a $k'$-subset $S_G \subseteq E(G)$ and an injection $\pi : S_G \hookrightarrow E(H)$ with $G - e \cong H - \pi(e)$ for every $e \in S_G$. Equivalently, the bipartite graph $B(G, H)$ with parts $E(G)$ and $E(H)$ and edges $\{(e, f) \in E(G) \times E(H) : G - e \cong H - f\}$ has a matching of size at least $k'$.

3. **Non-adaptive $\mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}}$ algorithm:** On input $\langle G, k \rangle$:
   - Handle $k \le 0$ or $m = 0$ directly in deterministic polynomial time.
   - Otherwise, in parallel, construct all pairs $(e_0, e') \in E(G) \times (\binom{V}{2} \setminus E(G - e_0))$ and generate all non-adaptive $\mathrm{GI}$ queries:
     - $Q_{\mathrm{iso}}(e_0, e') := \langle G, H_{e_0, e'} \rangle \in \mathrm{GI}$, and
     - $Q_{\mathrm{card}}(e_0, e', e, f) := \langle G - e, H_{e_0, e'} - f \rangle \in \mathrm{GI}$ for all $e \in E(G)$ and $f \in E(H_{e_0, e'})$.
     Total number of queries is at most $m \binom{n}{2} (1 + m^2) = O(n^8) = \mathrm{poly}(n)$.
   - Using the oracle answers, for each $(e_0, e')$ with $Q_{\mathrm{iso}}(e_0, e') = 0$ ($H_{e_0, e'} \not\cong G$), construct the bipartite graph $B(G, H_{e_0, e'})$ and compute its maximum matching size $\nu(B(G, H_{e_0, e'}))$ in deterministic polynomial time (Hopcroft–Karp, $O(m^{5/2})$).
   - **Accept** $\langle G, k \rangle$ if and only if $\nu(B(G, H_{e_0, e'})) < k'$ for every $(e_0, e')$ with $Q_{\mathrm{iso}}(e_0, e') = 0$.

Correctness is exact: $\langle G, k \rangle \notin \mathrm{UNIV\text{-}ERN}$ iff some $H \not\cong G$ shares $\ge k'$ $1$-edge-cards iff some $H_{e_0, e'} \not\cong G$ has $\nu(B(G, H_{e_0, e'})) \ge k'$.

For any fixed $c \ge 1$, the same argument replaces $1$-edge-card candidates $(G - e_0) + e'$ by $c$-edge-card candidates $(G - S_0) + S'$ over all $S_0 \subseteq E(G), |S_0| = c$ and $S' \subseteq \binom{V}{2} \setminus E(G - S_0), |S'| = c$, yielding $\binom{m}{c} \binom{\binom{n}{2} - m + c}{c} = O(n^{4c}) = \mathrm{poly}(n)$ candidates and $\mathrm{UNIV\text{-}ERN}_c \in \mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}}$. $\square$

---

## 2. Matching Lower Bound: $\mathrm{GI} \le_m^l \mathrm{UNIV\text{-}ERN}$

**Theorem 2.** *$\mathrm{GI} \le_m^l \mathrm{UNIV\text{-}ERN}$. Combined with Theorem 1, $\mathrm{UNIV\text{-}ERN} \equiv_T^p \mathrm{GI}$.*

*Proof.* Given an input pair $\langle A_0, B_0 \rangle$ to $\mathrm{GI}$, first check in logspace whether $|V(A_0)| = |V(B_0)| \ge 1$ and $|E(A_0)| = |E(B_0)|$ (if not, output a fixed $\mathrm{NO}$-instance such as $\langle 2K_2, 1 \rangle$, since $\mathrm{ern}_\forall(2K_2) = \infty > 1$; if $|V(A_0)| = |V(B_0)| = 0$, output fixed $\mathrm{YES}$-instance $\langle K_2, 1 \rangle$). Otherwise, let $A := A_0 + K_3$ and $B := B_0 + K_3$ be the joins with $K_3$. Note that $A$ and $B$ are connected graphs on $n := |V(A_0)| + 3 \ge 4$ vertices with identical edge counts $m_0 := |E(A)| = |E(B)|$, minimum degree $\delta(A), \delta(B) \ge 3$, and $A \cong B \iff A_0 \cong B_0$ (since if $X_0$ has $r$ universal vertices, $X_0 + K_3$ has $r + 3$ universal vertices and deleting any three universal vertices recovers $X_0$). Clearly $(A, B)$ is logspace computable from $\langle A_0, B_0 \rangle$.

Set $M := 2(m_0 + n) + 3$. For any graph $X$ on $n$ vertices and any integer $0 \le r \le M$, define $G_r(X)$ on $n + 1 + M$ vertices to consist of:
- a copy of $X$ together with one universal vertex $u_X$ adjacent to all $n$ vertices of $X$,
- $r$ pendant vertices $p_1, \dots, p_r$ adjacent solely to $u_X$, and
- $M - r$ isolated vertices.

Our logspace reduction $\sigma$ outputs $\langle G, M \rangle$ where
$$G := G_M(A) \cup G_{M-1}(B).$$
Note that $G$ has two nontrivial connected components, $K_A := G_M(A)$ (of order $n + 1 + M$, edge count $m_0 + n + M$, unique maximum-degree vertex $u_A$ of degree $n + M$, $M$ degree-$1$ vertices on $u_A$, and all vertices of $A$ of degree $\ge 4$) and $K_B := G_{M-1}(B)$ (of order $n + M$, edge count $m_0 + n + M - 1$, unique maximum-degree vertex $u_B$ of degree $n + M - 1$, $M - 1$ degree-$1$ vertices on $u_B$, and all vertices of $B$ of degree $\ge 4$), plus $1$ isolated vertex $w_B$. The total number of edges in $G$ is $2(m_0 + n) + 2M - 1$.

Observe the $1$-edge-cards of $G$:
- Deleting any of the $M$ pendant edges on $u_A$ yields $C_A := G_{M-1}(A) \cup G_{M-1}(B)$ (with $2$ isolated vertices and nontrivial component orders $(n + M, n + M)$), occurring with multiplicity $M$.
- Deleting any of the $M - 1$ pendant edges on $u_B$ yields $C_B := G_M(A) \cup G_{M-2}(B)$ (with $2$ isolated vertices and nontrivial component orders $(n + M + 1, n + M - 1)$), occurring with multiplicity $M - 1$.
- Deleting any of the $2(m_0 + n)$ internal edges $e \in E(A + u_A) \cup E(B + u_B)$ leaves $(A + u_A) - e$ and $(B + u_B) - e$ connected (since $\delta(A), \delta(B) \ge 3$ and $u_A, u_B$ are universal), so **every** non-pendant card of $G$ has **exactly $1$ isolated vertex**, all vertices in $V(A) \cup V(B)$ of degree $\ge 3$, and nontrivial component orders $(n + M + 1, n + M)$.

We prove $\langle G, M \rangle \in \mathrm{UNIV\text{-}ERN} \iff A \cong B$:

- **($A \not\cong B \implies \mathrm{ern}_\forall(G) > M$):** Consider $H := G_{M-1}(A) \cup G_M(B)$. Its nontrivial components have orders $(n + M, n + M + 1)$, with $M$ pendants on $u_B$ and $M - 1$ on $u_A$. If $H \cong G$, matching the unique component of order $n + M + 1$ forces $G_M(B) \cong G_M(A)$, where $u_A, u_B$ are the unique degree-$(n+M)$ vertices and the $M$ pendants are the unique degree-$1$ vertices; removing $u_A$ and its pendants forces $A \cong B$, contradiction. Thus $H \not\cong G$. Yet deleting any of the $M$ pendant edges on $u_B$ in $H$ produces $G_{M-1}(A) \cup G_{M-1}(B) = C_A$, so $H$ and $G$ share at least $M$ copies of $C_A$. Hence $\mathrm{ern}_\forall(G) \ge M + 1 > M$.

- **($A \cong B \implies \mathrm{ern}_\forall(G) \le M$):** Suppose for contradiction that $A \cong B$ and some $H' \not\cong G$ shares at least $M$ $1$-edge-cards with $G$. Since $G$ has only $2(m_0 + n) < M$ non-pendant cards, $H'$ must share at least one pendant card $C \in \{C_A, C_B\}$ with $G$, so $H' \cong C + e'$ for a single edge $e'$ added to $C$. Let $z_1, z_2$ be the two isolated vertices of $C$. We examine all possible placements of $e'$:
  1. *$e'$ connects $u_A$ or $u_B$ to $z_1$ or $z_2$:*
     - If $C = C_A = G_{M-1}(A) \cup G_{M-1}(B)$, then since $A \cong B$, joining either $u_A$ or $u_B$ to $z_1$ yields $G_M(A) \cup G_{M-1}(B) \cong G$, contradicting $H' \not\cong G$.
     - If $C = C_B = G_M(A) \cup G_{M-2}(B)$, joining $u_B$ to $z_1$ yields $G$, contradicting $H' \not\cong G$. Joining $u_A$ to $z_1$ yields $H' = G_{M+1}(A) \cup G_{M-2}(B)$, whose $1$-edge-cards are either $M + 1$ copies of $C_B$ (matching at most $M - 1$ copies of $C_B$ in $G$) or else retain a connected component of order $n + M + 2$ (which never occurs in any $1$-edge-card of $G$), giving $\le M - 1 < M$ shared cards.
  2. *$e' = \{z_1, z_2\}$:* Then $H'$ has a $K_2$ component. Every $1$-edge-card of $H'$ except $H' - e' = C$ ($1$ card) retains the $K_2$ component, whereas no $1$-edge-card of $G$ contains a $K_2$ component (nontrivial components have order $\ge n + M - 2 \ge 11$). Hence $H'$ shares at most $1 < M$ cards.
  3. *$e'$ joins $z_1$ to a pendant vertex $p$ on $u_A$ or $u_B$, or to a vertex $v \in V(A) \cup V(B)$:* In the former case, $p$ has degree $2$ and is adjacent to the degree-$1$ vertex $z_1$; in the latter case, $v$ has degree $\le n + 1 < n + M - 2$ and is adjacent to the degree-$1$ vertex $z_1$. In every $1$-edge-card of $H'$ except $H' - e' = C$ ($1$ card), $z_1$ remains a degree-$1$ vertex whose neighbor either has degree $\le 2$ (if $p$ was hit by $e'$ and not deleted) or degree $\le n + 1$ (if $v$ was hit), or else deleting $\{u_X, p\}$ produces a $K_2$ component. Since every degree-$1$ vertex in every $1$-edge-card of $G$ is adjacent to a vertex of degree at least $n + M - 2 \ge 2m_0 + 3n + 1 > n + 1$ and no $1$-edge-card of $G$ has a $K_2$ component, $H'$ shares at most $1 < M$ cards.
  4. *$e'$ touches neither $z_1$ nor $z_2$:* Then $z_1$ and $z_2$ remain isolated in $H'$, so every $1$-edge-card $H' - f$ has at least $2$ isolated vertices and thus cannot match any of the $2(m_0 + n)$ non-pendant cards of $G$ (each of which has $1$ isolated vertex). Moreover, note that neither $C_A$ nor $C_B$ contains any vertex of degree $2$ (every vertex of $C \in \{C_A, C_B\}$ is either isolated, a degree-$1$ pendant adjacent to $u_A$ or $u_B$, or a vertex of $S_{\mathrm{core}} := V(A) \cup \{u_A\} \cup V(B) \cup \{u_B\}$ of degree $\ge 4$, since $\delta(A), \delta(B) \ge 3$ and $u_A, u_B$ are universal). Partition according to how many endpoints of $e'$ are pendant vertices of $C$:
     - *(4a) Both endpoints of $e'$ lie in $S_{\mathrm{core}}$:* Every pendant vertex of $C$ remains a pendant vertex in $H'$, so deleting any pendant edge of $H'$ creates at least a $3$rd isolated vertex, preventing a match with $C_A$ or $C_B$ (which have $2$ isolated vertices). Only the non-pendant edges of $H'$ — namely the $2(m_0 + n)$ edges of $E(A + u_A) \cup E(B + u_B)$ plus $e'$, at most $2(m_0 + n) + 1$ edges in total — can match $C_A$ or $C_B$. Since $M = 2(m_0 + n) + 3 > 2(m_0 + n) + 1$, $H'$ shares fewer than $M$ cards.
     - *(4b) $e' = \{p_1, v\}$ joins a pendant vertex $p_1$ of $C$ (with original edge $e_1 = \{u_X, p_1\}$) to $v \in S_{\mathrm{core}}$ ($v \neq u_X$):* Then $\deg_{H'}(p_1) = 2$. For any edge $f \notin \{e_1, e'\}$, $p_1$ still has degree $2$ in $H' - f$, so $H' - f$ cannot be isomorphic to $C_A$ or $C_B$. Hence at most $2 < M$ cards of $H'$ can match $G$.
     - *(4c) $e' = \{p_1, p_2\}$ joins two distinct pendant vertices $p_1, p_2$ of $C$:* Then $\deg_{H'}(p_1) = \deg_{H'}(p_2) = 2$. Deleting any edge $f \neq e'$ leaves at least one of $p_1, p_2$ with degree $2$ in $H' - f$, so $H' - f$ cannot match $C_A$ or $C_B$. Hence at most $1 < M$ card ($H' - e' = C$) can match $G$.

In every case $H'$ shares $< M$ cards with $G$, proving $\mathrm{ern}_\forall(G) \le M$. $\square$

---

## 3. Complexity Consequences (Refuting $\mathrm{coNP}$-Hardness)

**Corollary 3.** *$\mathrm{UNIV\text{-}ERN} \in \mathrm{SPP} \cap \mathrm{AM} \cap \mathrm{coAM}$ and is low for $\mathrm{PP}$, $\Sigma_2^p$, and $\mathrm{ZPP}^{\mathrm{NP}}$. Consequently, $\mathrm{UNIV\text{-}ERN}$ is **not** $\mathrm{coNP}$-hard unless $\mathrm{coNP} \subseteq \mathrm{SPP}$ and $\mathrm{PH} = \Sigma_2^p = \Pi_2^p$.*

*Proof.* By Arvind–Kurur (`[AK02b]`, cited on p. 6 of `cs/0410021v1`), $\mathrm{GI} \in \mathrm{SPP}$. Because $\mathrm{SPP}$ is closed under polynomial-time Turing reductions ($\mathrm{P}^{\mathrm{SPP}} = \mathrm{SPP}$, Fenner–Fortnow–Kurtz 1994), Theorem 1 yields $\mathrm{UNIV\text{-}ERN} \in \mathrm{P}^{\mathrm{GI}} \subseteq \mathrm{SPP}$ (which is low for $\mathrm{PP}$). Likewise, $\mathrm{GI} \in \mathrm{NP} \cap \mathrm{coAM}$ (`[GMW91, GS89, Sch87]`, cited on p. 6), and any language in $\mathrm{P}^{\mathrm{NP} \cap \mathrm{coAM}}$ lies in $\mathrm{AM} \cap \mathrm{coAM}$ (each $\mathrm{GI}$ query in the polynomial-time truth-table evaluation has an $\mathrm{NP}$ certificate for `YES` and an $\mathrm{AM}$ protocol for `NO`, which parallelize into a single $\mathrm{AM}$ round; symmetrically for $\mathrm{coAM}$), so $\mathrm{UNIV\text{-}ERN} \in \mathrm{AM} \cap \mathrm{coAM}$ (which is low for $\Sigma_2^p$ and $\mathrm{ZPP}^{\mathrm{NP}}$). If $\mathrm{UNIV\text{-}ERN}$ were $\mathrm{coNP}$-hard, then $\mathrm{coNP} \subseteq \mathrm{AM} \cap \mathrm{coAM}$ (hence $\mathrm{PH} = \Sigma_2^p = \Pi_2^p$ by Boppana–Håstad–Zachos 1987) and $\mathrm{coNP} \subseteq \mathrm{SPP}$. $\square$

---

## 4. Exact Mechanical Verification (`verify.py`)

`verify.py` (exact combinatorial / integer matching, zero floats) verifies:
- **Suite 1:** Exact equivalence between ground-truth $\mathrm{ern}_\forall(G)$ (searching all same-$(n, m)$ graphs) and our $\mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}}$ candidate search $(G - e_0) + e'$ across all $10$ non-isomorphic graphs on $n=4$ ($m \ge 1$) and all $33$ non-isomorphic graphs on $n=5$ ($m \ge 1$).
- **Suite 2:** Logspace join $X_0 + K_3$ isomorphism preservation and $\delta \ge 3$ on all $3$-vertex graphs; exact threshold $M = 2(m_0 + n) + 3 = 23$ on $A = B = K_4$ ($\mathrm{ern}_\forall(G) = 23$); cubic non-isomorphic $K_{3,3}$ vs Prism at $M = 33$ (twin shares $\ge 33$ cards); and exhaustive check on $n = 5, m_0 = 6, M = 7$.
- **Suite 3:** Exact extension to $c = 2$ edge deletions across all $n = 4, m \ge 2$ graphs.
