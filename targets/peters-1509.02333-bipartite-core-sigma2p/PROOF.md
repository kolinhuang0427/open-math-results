# Proof: $\Sigma_2^p$-Completeness of Core and Strict-Core Existence in Bipartite Symmetric Bounded-Degree Additive Hedonic Games

**Source:** Dominik Peters, *"Precise Complexity of the Core in Dichotomous and Additive Hedonic Games"*, `arXiv:1509.02333v2` (*ADT 2017*, LNCS 10576:214–227, `doi:10.1007/978-3-319-67504-6_15`), §5 *Conclusions and Open Problems* (`main.tex` L402).

An **additive hedonic game** is a pair $G = (V, v_G)$ where $V$ is a finite set of agents and $v_G : V \times V \to \mathbb{Z}$ assigns valuations with $v_G(u, u) = 0$ for all $u \in V$. For a coalition $C \subseteq V$ containing $u$, the utility of $u$ is $u_G(u, C) := \sum_{w \in C \setminus \{u\}} v_G(u, w)$. Given a partition $\pi$ of $V$, write $\pi(u)$ for the unique coalition in $\pi$ containing $u$.
- A nonempty coalition $S \subseteq V$ **blocks** $\pi$ if $u_G(u, S) > u_G(u, \pi(u))$ for all $u \in S$; $\pi$ is **core-stable** if no coalition blocks $\pi$.
- A nonempty coalition $S \subseteq V$ **weakly blocks** $\pi$ if $u_G(u, S) \ge u_G(u, \pi(u))$ for all $u \in S$, with strict inequality for at least one $u \in S$; $\pi$ is **strict-core-stable** if no coalition weakly blocks $\pi$.
- The game is **symmetric** if $v_G(u, w) = v_G(w, u)$ for all $u, w \in V$. Its **underlying graph** has vertex set $V$ and edge set $E(G) := \{\{u, w\} \subseteq V : u \neq w \text{ and } (v_G(u, w) \neq 0 \text{ or } v_G(w, u) \neq 0)\}$, with maximum degree $\Delta(G)$.

---

## 1. Theorem 1: Weighted Bipartite Double-Cover Reduction

**Theorem 1.** *Let $G = (V, v_G)$ be any additive hedonic game (with $V \neq \emptyset$). Define the positive integer*
$$W := 1 + \max_{u \in V} \sum_{w \in V \setminus \{u\}} \max\bigl(0, v_G(u, w)\bigr).$$
*Construct the additive hedonic game $H = (V_H, v_H)$ on vertex set $V_H := V^L \cup V^R$, where $V^L := \{u^L : u \in V\}$ and $V^R := \{u^R : u \in V\}$ are disjoint copies of $V$, with valuations:*
- *$v_H(u^L, u^R) = v_H(u^R, u^L) := W$ for every $u \in V$;*
- *$v_H(u^L, w^R) = v_H(u^R, w^L) := v_G(u, w)$ for every ordered pair of distinct $u, w \in V$;*
- *$v_H(x, y) := 0$ for all other pairs $(x, y) \in V_H \times V_H$ (in particular, all pairs within $V^L$ or within $V^R$).*

*Then:*
1. *The underlying graph of $H$ is bipartite with bipartition $(V^L, V^R)$, $|V_H| = 2|V|$, $\Delta(H) = \Delta(G) + 1$, and $H$ is symmetric whenever $G$ is symmetric.*
2. *For any partition $\pi_G$ of $V$, define the paired partition $\widehat{\pi}_G := \{D^L \cup D^R : D \in \pi_G\}$ of $V_H$. Then $\pi_G \mapsto \widehat{\pi}_G$ is a **bijection** between the core-stable partitions of $G$ and those of $H$, and simultaneously a **bijection** between the strict-core-stable partitions of $G$ and those of $H$.*

### Proof

**(1) Structural properties.** Clearly $|V_H| = 2|V|$. Every nonzero entry $v_H(x, y)$ has one endpoint in $V^L$ and one in $V^R$, so $(V^L, V^R)$ is a bipartition of the underlying graph of $H$. For each $u \in V$, the neighbors of $u^L$ in $H$ are $\{u^R\} \cup \{w^R : \{u, w\} \in E(G)\}$, giving $\deg_H(u^L) = \deg_G(u) + 1$, and symmetrically $\deg_H(u^R) = \deg_G(u) + 1$; thus $\Delta(H) = \Delta(G) + 1$. If $G$ is symmetric, then for $u \neq w$, $v_H(u^L, w^R) = v_G(u, w) = v_G(w, u) = v_H(w^R, u^L)$ and $v_H(u^R, w^L) = v_G(u, w) = v_G(w, u) = v_H(w^L, u^R)$, and $v_H(u^L, u^R) = W = v_H(u^R, u^L)$, so $H$ is symmetric.

*(Key bound:)* For any $u \in V$ and any coalition $S \subseteq V_H$ containing $u^L$ with $u^R \notin S$,
$$u_H(u^L, S) = \sum_{w \in V \setminus \{u\} :\, w^R \in S} v_G(u, w) \le \sum_{w \in V \setminus \{u\}} \max\bigl(0, v_G(u, w)\bigr) \le W - 1 < W. \tag{$\ast$}$$
By identical symmetry between $L$ and $R$, if $u^R \in S$ and $u^L \notin S$, then $u_H(u^R, S) \le W - 1 < W$.

Also, for any subset $T \subseteq V$ and any $u \in T$, writing $\widehat{T} := T^L \cup T^R$, we have
$$u_H(u^L, \widehat{T}) = v_H(u^L, u^R) + \sum_{w \in T \setminus \{u\}} v_H(u^L, w^R) = W + u_G(u, T), \tag{$\dagger$}$$
and identically $u_H(u^R, \widehat{T}) = W + u_G(u, T)$.

**(2) Bijection for core-stable and strict-core-stable partitions.** First observe that the map $\pi_G \mapsto \widehat{\pi}_G$ is injective on all partitions of $V$.

*Claim A (Every core-stable partition of $H$ is paired and non-negative).* Let $\pi$ be any core-stable partition of $H$ (this includes every strict-core-stable partition of $H$). Then $\pi = \widehat{\pi}_G$ for a unique partition $\pi_G$ of $V$, and $u_G(u, \pi_G(u)) \ge 0$ for all $u \in V$.

*Proof of Claim A.* Suppose first that $\pi(u^L) \neq \pi(u^R)$ for some $u \in V$. Then $u^R \notin \pi(u^L)$ and $u^L \notin \pi(u^R)$, so by $(\ast)$, both $u_H(u^L, \pi(u^L)) < W$ and $u_H(u^R, \pi(u^R)) < W$. Hence the pair $\{u^L, u^R\}$ (which gives utility $W$ to both agents) strictly blocks $\pi$, contradicting core-stability. Therefore $\pi(u^L) = \pi(u^R)$ for every $u \in V$, so $\pi = \widehat{\pi}_G$ for a unique partition $\pi_G$ of $V$. Next, if $u_G(u, \pi_G(u)) < 0$ for some $u \in V$, then by $(\dagger)$, $u_H(u^L, \pi(u^L)) = u_H(u^R, \pi(u^R)) = W + u_G(u, \pi_G(u)) < W$, so again $\{u^L, u^R\}$ strictly blocks $\pi$, a contradiction. Thus $u_G(u, \pi_G(u)) \ge 0$ for all $u \in V$. $\square$

*Claim B (Every weakly or strictly improving coalition against an IR paired partition is paired).* Let $\pi_G$ be a partition of $V$ with $u_G(u, \pi_G(u)) \ge 0$ for all $u \in V$, and let $S \subseteq V_H$ be any nonempty coalition satisfying $u_H(x, S) \ge u_H(x, \widehat{\pi}_G(x))$ for all $x \in S$. Then $S = \widehat{T}$ for a unique nonempty $T \subseteq V$.

*Proof of Claim B.* Suppose for contradiction that for some $u \in V$, $u^L \in S$ and $u^R \notin S$. By $(\ast)$ and $(\dagger)$,
$$u_H(u^L, S) < W \le W + u_G(u, \pi_G(u)) = u_H(u^L, \widehat{\pi}_G(u^L)),$$
contradicting $u_H(u^L, S) \ge u_H(u^L, \widehat{\pi}_G(u^L))$. The case $u^R \in S$ and $u^L \notin S$ is identical by $L \leftrightarrow R$ symmetry. Thus $S = T^L \cup T^R = \widehat{T}$ for a unique nonempty $T \subseteq V$. $\square$

Now finish (2):
- **Core stability:** Let $\pi_G$ be a partition of $V$. If $\pi_G$ is core-stable in $G$, then $u_G(u, \pi_G(u)) \ge 0$ for all $u \in V$ (otherwise $\{u\}$ blocks $\pi_G$). If some nonempty $S \subseteq V_H$ blocked $\widehat{\pi}_G$, Claim B would yield $S = \widehat{T}$ for nonempty $T \subseteq V$, and by $(\dagger)$, $u_G(u, T) > u_G(u, \pi_G(u))$ for all $u \in T$, so $T$ would block $\pi_G$, contradiction. Conversely, if $\pi$ is core-stable in $H$, Claim A yields $\pi = \widehat{\pi}_G$; if some nonempty $T \subseteq V$ blocked $\pi_G$, then by $(\dagger)$, $\widehat{T}$ would block $\widehat{\pi}_G = \pi$, contradiction.
- **Strict-core stability:** Replace "blocked" by "weakly blocked". If $\pi_G$ is strict-core-stable in $G$, then $u_G(u, \pi_G(u)) \ge 0$ for all $u \in V$ (else $\{u\}$ blocks); any weakly blocking coalition $S$ of $\widehat{\pi}_G$ satisfies $u_H(x, S) \ge u_H(x, \widehat{\pi}_G(x))$ for all $x \in S$ with at least one strict inequality, so Claim B gives $S = \widehat{T}$ and $(\dagger)$ implies $T$ weakly blocks $\pi_G$, contradiction. Conversely, if $\pi$ is strict-core-stable in $H$, it is core-stable so Claim A gives $\pi = \widehat{\pi}_G$; any weakly blocking coalition $T$ of $\pi_G$ yields $\widehat{T}$ weakly blocking $\pi$ by $(\dagger)$, contradiction. $\square$

---

## 2. Corollary 2: $\Sigma_2^p$-Completeness for Bipartite Symmetric Degree-11 Games

**Corollary 2.** *Deciding whether a **bipartite, symmetric** additive hedonic game with maximum degree at most $11$ and constant integer valuations in $\{-100, -10, 0, 5, 13, 14, 20, 30, 72\}$ admits a core-stable (resp. strict-core-stable) partition is $\Sigma_2^p$-complete.*

### Proof
Membership in $\Sigma_2^p = \mathsf{NP}^{\mathsf{NP}}$ is immediate: guess a partition $\pi$ of $V_H$ and query an $\mathsf{NP}$-oracle whether there exists a nonempty coalition $S \subseteq V_H$ that (weakly) blocks $\pi$.

For $\Sigma_2^p$-hardness, start from the symmetric additive hedonic game $G$ constructed in Peters (`arXiv:1509.02333v2`, `Theorem \ref{thm:additive}`, Table 1, `main.tex` L225–303) from an instance of $\mathsf{RESTRICTED\ TRUE\ \exists\forall\text{-}3DNF}$. In $G$:
- Valuations are symmetric and lie in $\{-100, -10, 0, 5, 13, 14, 20, 30\}$ (taking $-\infty := -100$, matching Table 1).
- Every agent has at most $10$ non-zero valuations ($\Delta(G) \le 10$).
- Inspecting every agent type in Table 1 (`main.tex` L225–303), the sum of positive valuations incident to any agent is bounded above by $71$:
  - $x_i, \overline{x}_i$: $20 + 14 + 5 = 39$ (each $x$-literal appears in one clause);
  - $t_i, f_i$: $30 + 20 + 14 = 64$;
  - $y_j, \overline{y}_j$: at most $2 \cdot 5 = 10$ (each $y$-literal appears in at most two clauses);
  - $c_k$: $30 + 13 + 13 + 3 \cdot 5 = 71$ (at most three literals in each clause of $\neg\phi$);
  - $c_k', t_i', f_i'$: $30$.

  *(Note: even if an $x$-literal or $y$-literal occurred more than twice, $W = 1 + \max_u \sum_{w \neq u} \max(0, v_G(u, w))$ remains polynomial in the input size; under the bounded-occurrence restriction stated in `main.tex` L144 and L294, $W = 72$ is a universal constant.)*

Applying Theorem 1 with $W = 72$ produces in polynomial time a bipartite, symmetric additive hedonic game $H$ with $\Delta(H) \le 11$ and valuations in $\{-100, -10, 0, 5, 13, 14, 20, 30, 72\}$ that admits a core-stable (resp. strict-core-stable) partition iff $G$ does, iff the input $\exists\forall$-3DNF formula is true. $\square$
