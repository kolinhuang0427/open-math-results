# Proof: Popular Matching (with Ties) $\leq_{\mathrm{NC}}$ Maximum-Cardinality Bipartite Matching (and $\in \mathrm{RNC}$, $\in \mathrm{NC}$ via TR26-100)

We give a completely self-contained proof settling **Conjecture 1** (`conj:nc-reduction-left`) and the **RNC open problem** of Hu and Garg (`arXiv:1910.13386v2`, *IEEE IPDPS 2020*, pp. 759–768; underlying problem Abraham–Irving–Kavitha–Mehlhorn, *SIAM J. Comput.* **37**(4):1030–1045, 2007):

- **Main Theorem (Unconditional):** Popular Matching (with arbitrary ties in one-sided preference lists) reduces to Maximum-Cardinality Bipartite Matching ($\mathrm{MCBM}$) via a logspace-uniform $\mathrm{NC}^2$ Turing reduction using **2 adaptive rounds** of oracle queries:
  - For the **search** version: 1 query to search-$\mathrm{MCBM}$ (on $G_1$), followed by $\mathrm{NC}^2$ reachability, followed by 1 query to search-$\mathrm{MCBM}$ (on $H^*$).
  - For the **decision** version: $O(n^2)$ parallel (non-adaptive) YES/NO queries to decision-$\mathrm{MCBM}$ (testing $\nu(G_1) \ge k$ and $\nu(G_1 - v) \ge k$ for all $v \in V(G_1)$ and $k \in [n]$, or equivalently $|V(G_1)| + 1$ queries to a function oracle returning $\nu$), followed by 1 query to decision-$\mathrm{MCBM}$ (testing $\nu(H^*) \ge n$ on $H^*$).
  Combined with Theorem `thm:nc-reduction` of Hu and Garg (`1910.13386v2`, §4), **search**-Popular Matching with ties and **search**-Maximum-Cardinality Bipartite Matching are $\mathrm{NC}$-equivalent (and decision-Popular Matching with ties $\le_{\mathrm{NC}}$ decision-$\mathrm{MCBM}$).
- **Corollary 1 (Unconditional):** Popular Matching with ties is in **$\mathrm{RNC}$** (search and decision), via Mulmuley–Vazirani–Vazirani (1987) (`MCBM ∈ RNC`).
- **Corollary 2 (Conditional on `ECCC TR26-100`):** Popular Matching with ties — and indeed **Maximum-Cardinality Popular Matching with ties** — is in deterministic **$\mathrm{NC}$** (search and decision), via Chatterjee–Ghosh–Gurjar–Raj–Thierauf (`ECCC TR26-100`, June 2026: unweighted and polynomially weighted bipartite matching are in $\mathrm{NC}$). *(Likewise, Maximum-Cardinality Popular Matching with ties is unconditionally in $\mathrm{RNC}$ via Mulmuley–Vazirani–Vazirani 1987.)*

---

## 1. Setup and Last-Resort-Post Equivalence

An instance of Popular Matching (with ties) is a bipartite graph $G = (\mathcal{A} \cup \mathcal{P}, E)$ with a rank partition $E = E_1 \dot\cup E_2 \dot\cup \cdots \dot\cup E_r$ (where for $(a, p) \in E_i$ we write $\mathrm{rank}(a, p) = i$; smaller rank is preferred; equal rank denotes indifference/tie). Let $n_{\mathcal{A}} = |\mathcal{A}|$, $n_{\mathcal{P}} = |\mathcal{P}|$, and $n = n_{\mathcal{A}} + n_{\mathcal{P}}$. Every applicant $a \in \mathcal{A}$ has a non-empty list of acceptable posts in $\mathcal{P}$ (we also verify the edge case of an empty list seamlessly below).

Following `arXiv:1910.13386v2` §2 and Abraham–Irving–Kavitha–Mehlhorn (2007), form the augmented instance $G' = (\mathcal{A} \cup \mathcal{P}', E')$ by adding a unique **last-resort post** $l(a)$ for each $a \in \mathcal{A}$, setting
$$\mathcal{P}' := \mathcal{P} \cup \{l(a) : a \in \mathcal{A}\}, \qquad E' := E \cup \{(a, l(a)) : a \in \mathcal{A}\},$$
with $\mathrm{rank}(a, l(a)) := r + 1$. Note $|\mathcal{P}'| = n_{\mathcal{P}} + n_{\mathcal{A}} = n$.

**Proposition 1 (Equivalence with/without last-resort posts).**
The map $\Phi(M) := M \cup \{(a, l(a)) : a \in \mathcal{A} \setminus V(M)\}$ is a bijection from the set of all matchings of $G$ to the set of all applicant-complete matchings of $G'$, with inverse $\Phi^{-1}(M') = M' \cap E$. For any two matchings $M_1, M_2$ of $G$, every applicant $a \in \mathcal{A}$ has the exact same preference between $M_1$ and $M_2$ in $G$ as between $\Phi(M_1)$ and $\Phi(M_2)$ in $G'$. Moreover, a matching $M^*$ of $G'$ that leaves some applicant $a$ unmatched is strictly less popular than (or tied with, never beating) $M^* \cup \{(a, l(a))\}$, so $M$ is popular in $G$ iff $\Phi(M)$ is popular among all applicant-complete matchings of $G'$ iff $\Phi(M)$ is popular among all matchings of $G'$.

*Proof.* Every applicant $a$ ranks every post in $N_G(a)$ in $\{1,\dots,r\}$, strictly ahead of $l(a)$ at rank $r+1$, and $l(a)$ has degree $1$ (adjacent only to $a$), so adding $(a, l(a))$ whenever $a$ is unmatched never conflicts with any other edge, strictly increases $a$'s preference by $+1$, and leaves all other applicants' preferences unchanged. For any $M_1, M_2$ of $G$, an applicant unmatched in both gets $l(a)$ in both (indifferent); an applicant matched in $M_1$ and unmatched in $M_2$ prefers $\Phi(M_1)(a) \in \mathcal{P}$ to $l(a)$ (matches rule (i) in §2); an applicant matched in both sees identical posts and ranks. $\square$

For each applicant $a \in \mathcal{A}$, let
$$r_{\min}(a) := \min\{\mathrm{rank}(a, p) : (a, p) \in E'\}, \qquad f(a) := \{p \in \mathcal{P}' : (a, p) \in E',\; \mathrm{rank}(a, p) = r_{\min}(a)\}$$
be the set of **first-choice** posts of $a$. Define the **first-choice graph**
$$G_1 := (\mathcal{A} \cup \mathcal{P}', E_1), \qquad E_1 := \{(a, p) \in E' : p \in f(a)\}.$$
(Note: if $N_G(a) \neq \emptyset$, then $r_{\min}(a) \le r$, so $l(a) \notin f(a)$ and $l(a)$ is an isolated vertex of $G_1$; if $N_G(a) = \emptyset$, then $f(a) = \{l(a)\}$ and $\{a, l(a)\}$ forms an isolated $K_2$-component of $G_1$.)

---

## 2. Self-Contained Bipartite Gallai–Edmonds Decomposition

For any bipartite graph $G_1 = (\mathcal{A} \cup \mathcal{P}', E_1)$, let $\nu(G_1)$ denote the size of a maximum-cardinality matching of $G_1$. Define:
$$\mathcal{E} := \{v \in V(G_1) : \text{there exists a maximum matching } M \text{ of } G_1 \text{ leaving } v \text{ unmatched}\},$$
$$\mathcal{O} := \{v \in V(G_1) \setminus \mathcal{E} : N_{G_1}(v) \cap \mathcal{E} \neq \emptyset\},$$
$$\mathcal{U} := V(G_1) \setminus (\mathcal{E} \cup \mathcal{O}).$$

**Lemma 1 (Bipartite Gallai–Edmonds structure and $\mathrm{NC}^2$ computation).**
Let $M_1$ be any maximum-cardinality matching of $G_1$, and let $A_0 := \mathcal{A} \setminus V(M_1)$ and $P_0 := \mathcal{P}' \setminus V(M_1)$.
Form two directed graphs on vertex set $V(G_1)$:
- $D_A$: orient every edge of $E_1 \setminus M_1$ from $\mathcal{A}$ to $\mathcal{P}'$, and every edge of $M_1$ from $\mathcal{P}'$ to $\mathcal{A}$. Let $R_A$ be the set of vertices reachable from $A_0$ in $D_A$ (including $A_0$).
- $D_P$: orient every edge of $E_1 \setminus M_1$ from $\mathcal{P}'$ to $\mathcal{A}$, and every edge of $M_1$ from $\mathcal{A}$ to $\mathcal{P}'$. Let $R_P$ be the set of vertices reachable from $P_0$ in $D_P$ (including $P_0$).

Then:
1. $R_A \cap R_P = \emptyset$.
2. $\mathcal{E} = (R_A \cap \mathcal{A}) \cup (R_P \cap \mathcal{P}')$, $\mathcal{O} = (R_A \cap \mathcal{P}') \cup (R_P \cap \mathcal{A})$, and $\mathcal{U} = V(G_1) \setminus (R_A \cup R_P)$.
3. No edge of $E_1$ joins $\mathcal{E}$ to $\mathcal{E} \cup \mathcal{U}$; in fact, $N_{G_1}(\mathcal{E} \cap \mathcal{A}) \subseteq \mathcal{O} \cap \mathcal{P}'$ and $N_{G_1}(\mathcal{E} \cap \mathcal{P}') \subseteq \mathcal{O} \cap \mathcal{A}$.
4. In **every** maximum matching $M$ of $G_1$: every vertex of $\mathcal{O}$ is matched to a vertex of $\mathcal{E}$, every vertex of $\mathcal{U}$ is matched to a vertex of $\mathcal{U}$, no edge of $M$ lies in $E_1(\mathcal{O}, \mathcal{O} \cup \mathcal{U})$, and
   $$\nu(G_1) = |\mathcal{O}| + \frac{|\mathcal{U}|}{2} = |\mathcal{O} \cap \mathcal{P}'| + |\mathcal{O} \cap \mathcal{A}| + |\mathcal{U} \cap \mathcal{P}'|,$$
   with $|\mathcal{U} \cap \mathcal{A}| = |\mathcal{U} \cap \mathcal{P}'|$.
5. Every $v \in V(G_1)$ satisfies $v \in \mathcal{E} \iff \nu(G_1 - v) = \nu(G_1)$.
6. For every $a \in \mathcal{A}$ with $N_G(a) \neq \emptyset$, the last-resort post $l(a)$ lies in $P_0 \subseteq \mathcal{E} \cap \mathcal{P}'$.

*Proof.*
Set $\widetilde{\mathcal{E}} := (R_A \cap \mathcal{A}) \cup (R_P \cap \mathcal{P}')$, $\widetilde{\mathcal{O}} := (R_A \cap \mathcal{P}') \cup (R_P \cap \mathcal{A})$, and $\widetilde{\mathcal{U}} := V(G_1) \setminus (R_A \cup R_P)$.

**(1)** Suppose for contradiction that $R_A \cap R_P \neq \emptyset$, and take a simple directed path $\pi_A$ in $D_A$ from some $a_0 \in A_0$ to a vertex $v \in R_A \cap R_P$, and a simple directed path $\pi_P$ in $D_P$ from some $p_0 \in P_0$ to $v$. Let $u$ be the first vertex of $\pi_A$ that lies on $\pi_P$ (so the prefix $\pi_A[a_0 \to u]$ and the suffix $\pi_P^{\mathrm{rev}}[u \to p_0]$ intersect only at $u$). Consider the simple path $\pi := \pi_A[a_0 \to u] \circ \pi_P^{\mathrm{rev}}[u \to p_0]$ from $a_0 \in A_0$ to $p_0 \in P_0$:
- If $u = a_0$, then since $A_0 \cap P_0 = \emptyset$, $\pi_P[p_0 \to a_0]$ has length $\ge 1$, starts at $p_0$ with an unmatched edge of $E_1 \setminus M_1$, alternates between $E_1 \setminus M_1$ and $M_1$, and ends at $a_0 \in A_0$ with an unmatched edge of $E_1 \setminus M_1$ — so $\pi_P$ is itself an $M_1$-augmenting path!
- Symmetrically, if $u = p_0$, then $\pi_A[a_0 \to p_0]$ is itself an $M_1$-augmenting path!
- If $u \notin A_0 \cup P_0$ and $u \in \mathcal{A}$, then $\pi_A$ enters $u$ along its unique incident $M_1$-edge (since in $D_A$, all edges entering $\mathcal{A}$ belong to $M_1$), while $\pi_P$ enters $u$ along an edge of $E_1 \setminus M_1$ (since in $D_P$, all edges entering $\mathcal{A}$ belong to $E_1 \setminus M_1$). Reversing $\pi_P$, the path $\pi$ enters $u$ on $M_1$ and leaves $u$ on $E_1 \setminus M_1$.
- If $u \notin A_0 \cup P_0$ and $u \in \mathcal{P}'$, then $\pi_A$ enters $u$ along an edge of $E_1 \setminus M_1$, while $\pi_P$ enters $u$ along its unique incident $M_1$-edge; so $\pi$ enters $u$ on $E_1 \setminus M_1$ and leaves $u$ on $M_1$.
- Every internal vertex of $\pi_A[a_0 \to u]$ and of $\pi_P^{\mathrm{rev}}[u \to p_0]$ alternates between $M_1$ and $E_1 \setminus M_1$, and the endpoints $a_0 \in A_0, p_0 \in P_0$ are unmatched in $M_1$.

In every case we obtain an $M_1$-augmenting path in $G_1$, contradicting the maximality of $M_1$. Thus $R_A \cap R_P = \emptyset$, so $(\widetilde{\mathcal{E}}, \widetilde{\mathcal{O}}, \widetilde{\mathcal{U}})$ partitions $V(G_1)$.

**(3) for $\widetilde{\mathcal{E}}, \widetilde{\mathcal{O}}, \widetilde{\mathcal{U}}$:** Let $a \in \widetilde{\mathcal{E}} \cap \mathcal{A} = R_A \cap \mathcal{A}$ and let $(a, p) \in E_1$.
- If $(a, p) \notin M_1$, then $a \to p$ is an arc of $D_A$, so $p \in R_A \cap \mathcal{P}' = \widetilde{\mathcal{O}} \cap \mathcal{P}'$.
- If $(a, p) \in M_1$, then $a \notin A_0$, so any directed path in $D_A$ from $A_0$ to $a$ must enter $a$ via its unique incident $M_1$-edge, namely the arc $p \to a$; hence $p \in R_A \cap \mathcal{P}' = \widetilde{\mathcal{O}} \cap \mathcal{P}'$.

Symmetrically, every $E_1$-neighbor of any $p \in \widetilde{\mathcal{E}} \cap \mathcal{P}' = R_P \cap \mathcal{P}'$ lies in $R_P \cap \mathcal{A} = \widetilde{\mathcal{O}} \cap \mathcal{A}$.

**(4) for $M_1$ and arbitrary maximum matchings:** For any $p \in \widetilde{\mathcal{O}} \cap \mathcal{P}' = R_A \cap \mathcal{P}'$, we have $p \notin P_0$ (as $R_A \cap R_P = \emptyset$), so $p$ is matched by $M_1$ to some $a \in \mathcal{A}$; then $p \to a$ is an arc of $D_A$, so $a \in R_A \cap \mathcal{A} = \widetilde{\mathcal{E}} \cap \mathcal{A}$. Symmetrically, every $a \in \widetilde{\mathcal{O}} \cap \mathcal{A}$ is matched by $M_1$ to some $p \in \widetilde{\mathcal{E}} \cap \mathcal{P}'$. Since $A_0 \cup P_0 \subseteq \widetilde{\mathcal{E}}$, every vertex of $\widetilde{\mathcal{U}}$ is matched by $M_1$, and by (3) its partner cannot lie in $\widetilde{\mathcal{E}}$ nor (by the previous two sentences) in $\widetilde{\mathcal{O}}$, so its partner lies in $\widetilde{\mathcal{U}}$. Hence $|\widetilde{\mathcal{U}} \cap \mathcal{A}| = |\widetilde{\mathcal{U}} \cap \mathcal{P}'| = |\widetilde{\mathcal{U}}|/2$, and $|M_1| = |\widetilde{\mathcal{O}}| + |\widetilde{\mathcal{U}}|/2 = |\widetilde{\mathcal{O}} \cap \mathcal{P}'| + |\widetilde{\mathcal{O}} \cap \mathcal{A}| + |\widetilde{\mathcal{U}} \cap \mathcal{P}'|$.

Now let $M$ be **any** matching of $G_1$. By (3), every edge of $M$ incident to $\widetilde{\mathcal{E}}$ has its other endpoint in $\widetilde{\mathcal{O}}$, so $|V(M) \cap \widetilde{\mathcal{E}}| \le |\widetilde{\mathcal{O}}|$. Clearly $|V(M) \cap (\widetilde{\mathcal{O}} \cup \widetilde{\mathcal{U}})| \le |\widetilde{\mathcal{O}}| + |\widetilde{\mathcal{U}}|$. Therefore:
$$|M| = \frac{1}{2}\big(|V(M) \cap \widetilde{\mathcal{E}}| + |V(M) \cap (\widetilde{\mathcal{O}} \cup \widetilde{\mathcal{U}})|\big) \le \frac{1}{2}\big(|\widetilde{\mathcal{O}}| + |\widetilde{\mathcal{O}}| + |\widetilde{\mathcal{U}}|\big) = |\widetilde{\mathcal{O}}| + \frac{|\widetilde{\mathcal{U}}|}{2} = |M_1|.$$
Equality holds (i.e., $M$ is a maximum matching of $G_1$) if and only if $|V(M) \cap (\widetilde{\mathcal{O}} \cup \widetilde{\mathcal{U}})| = |\widetilde{\mathcal{O}}| + |\widetilde{\mathcal{U}}|$ and $|V(M) \cap \widetilde{\mathcal{E}}| = |\widetilde{\mathcal{O}}|$. The second equality means all $|\widetilde{\mathcal{O}}|$ vertices of $\widetilde{\mathcal{O}}$ are matched to distinct vertices of $\widetilde{\mathcal{E}}$ (hence no edge of $M$ lies in $E_1(\widetilde{\mathcal{O}}, \widetilde{\mathcal{O}} \cup \widetilde{\mathcal{U}})$). Together with the first equality, every vertex of $\widetilde{\mathcal{U}}$ is matched to another vertex of $\widetilde{\mathcal{U}}$.

**(2):** If $v \in \widetilde{\mathcal{O}} \cup \widetilde{\mathcal{U}}$, then by the preceding paragraph every maximum matching $M$ of $G_1$ saturates $v$, so $v \notin \mathcal{E}$. Conversely, if $v \in \widetilde{\mathcal{E}}$: say $v \in R_A \cap \mathcal{A}$ (the case $v \in R_P \cap \mathcal{P}'$ is symmetric). Take a simple directed path $\pi$ in $D_A$ from some $a_0 \in A_0$ to $v$. Because $G_1$ is bipartite and $a_0, v \in \mathcal{A}$, the path $\pi$ has even length $2k$ ($k \ge 0$), starts with an edge of $E_1 \setminus M_1$ (if $k \ge 1$), alternates between $E_1 \setminus M_1$ and $M_1$, and ends with an edge of $M_1$ (if $k \ge 1$). Thus $M_1 \triangle E(\pi)$ is a matching of $G_1$ of size $|M_1| = \nu(G_1)$ that leaves $v$ unmatched! Hence $\mathcal{E} = \widetilde{\mathcal{E}}$.
Next, every $v \in \widetilde{\mathcal{O}}$ lies outside $\mathcal{E} = \widetilde{\mathcal{E}}$ and has its $M_1$-partner in $\widetilde{\mathcal{E}} = \mathcal{E}$, so $v \in \mathcal{O}$. Every $v \in \widetilde{\mathcal{U}}$ lies outside $\mathcal{E}$ and has no neighbor in $\widetilde{\mathcal{E}} = \mathcal{E}$ by (3), so $v \notin \mathcal{O}$. Hence $\mathcal{O} = \widetilde{\mathcal{O}}$ and $\mathcal{U} = \widetilde{\mathcal{U}}$.

**(5):** If $v \in \mathcal{E}$, some maximum matching $M$ of $G_1$ avoids $v$, so $M$ is a matching in $G_1 - v$ and $\nu(G_1 - v) \ge |M| = \nu(G_1)$ (clearly $\nu(G_1 - v) \le \nu(G_1)$). Conversely, if $\nu(G_1 - v) = \nu(G_1)$, any maximum matching of $G_1 - v$ is a maximum matching of $G_1$ leaving $v$ unmatched, so $v \in \mathcal{E}$.

**(6):** If $N_G(a) \neq \emptyset$, then $l(a)$ has degree $0$ in $G_1$, so $l(a) \in P_0 \subseteq R_P \cap \mathcal{P}' = \mathcal{E} \cap \mathcal{P}'$. $\square$

---

## 3. Characterization of Popular Matchings with Ties (Self-Contained Proof of AIKM07 Theorem 3.3)

For each applicant $a \in \mathcal{A}$:
- If $N_{G'}(a) \cap (\mathcal{E} \cap \mathcal{P}') \neq \emptyset$, let
  $$r_{\mathcal{E}}(a) := \min\{\mathrm{rank}(a, p) : (a, p) \in E',\; p \in \mathcal{E} \cap \mathcal{P}'\}, \qquad s(a) := \{p \in \mathcal{E} \cap \mathcal{P}' : (a, p) \in E',\; \mathrm{rank}(a, p) = r_{\mathcal{E}}(a)\}.$$
- *(Degenerate case $N_G(a) = \emptyset$: then $f(a) = \{l(a)\}$ and $\{a, l(a)\}$ is a $K_2$-component of $G_1$, so $a \in \mathcal{U} \cap \mathcal{A}$ and $l(a) \in \mathcal{U} \cap \mathcal{P}'$; set $s(a) := \emptyset$.)*

Notice that:
- For every $a \in \mathcal{A}$ with $N_G(a) \neq \emptyset$, Lemma 1(6) gives $l(a) \in \mathcal{E} \cap \mathcal{P}'$, so $N_{G'}(a) \cap (\mathcal{E} \cap \mathcal{P}') \neq \emptyset$ and $s(a)$ is well-defined and non-empty.
- If $a \in \mathcal{O} \cap \mathcal{A}$, then by Lemma 1(4) $a$ has an $E_1$-neighbor in $\mathcal{E} \cap \mathcal{P}'$, so $r_{\mathcal{E}}(a) = r_{\min}(a)$ and $s(a) = f(a) \cap \mathcal{E}$.
- If $a \in (\mathcal{E} \cup \mathcal{U}) \cap \mathcal{A}$, then by Lemma 1(3) $f(a) \cap \mathcal{E} = \emptyset$, so $f(a)$ and $s(a)$ are disjoint and every post in $s(a)$ is strictly worse than every post in $f(a)$ for $a$.

**Theorem 1 (Abraham–Irving–Kavitha–Mehlhorn 2007, Theorem 3.3).**
An applicant-complete matching $M$ of $G'$ is popular if and only if:
- **(I)** $M \cap E_1$ is a maximum-cardinality matching of $G_1$, and
- **(II)** for every $a \in \mathcal{A}$, $M(a) \in f(a) \cup s(a)$.

*Proof.*
For any two applicant-complete matchings $M, M'$ of $G'$ and any $a \in \mathcal{A}$, write $v_{M', M}(a) \in \{-1, 0, +1\}$ for $a$'s vote: $+1$ if $\mathrm{rank}(a, M'(a)) < \mathrm{rank}(a, M(a))$, $-1$ if $\mathrm{rank}(a, M'(a)) > \mathrm{rank}(a, M(a))$, and $0$ if equal. Then $M$ is popular iff $\sum_{a \in \mathcal{A}} v_{M', M}(a) \le 0$ for every applicant-complete matching $M'$ of $G'$.

### Sufficiency ($\Leftarrow$)
Assume $M$ satisfies (I) and (II). Define node potentials:
$$\beta(p) := \begin{cases} 1 & \text{if } p \in (\mathcal{O} \cup \mathcal{U}) \cap \mathcal{P}', \\ 0 & \text{if } p \in \mathcal{E} \cap \mathcal{P}', \end{cases} \qquad \alpha(a) := \begin{cases} -1 & \text{if } a \in (\mathcal{E} \cup \mathcal{U}) \cap \mathcal{A} \text{ and } M(a) \in f(a), \\ 0 & \text{otherwise.} \end{cases}$$
We first verify that for every applicant $a \in \mathcal{A}$ and every edge $(a, p) \in E'$, letting $v(a, p) \in \{-1, 0, +1\}$ denote $a$'s vote for $p$ over $M(a)$, we have
$$v(a, p) \le \alpha(a) + \beta(p).$$
- *Case 1: $M(a) \in f(a)$ and $a \in (\mathcal{E} \cup \mathcal{U}) \cap \mathcal{A}$, so $\alpha(a) = -1$.*
  Since $M(a) \in f(a)$, $v(a, p) \le 0$ for all $p$. If $p \in (\mathcal{O} \cup \mathcal{U}) \cap \mathcal{P}'$, then $\alpha(a) + \beta(p) = -1 + 1 = 0 \ge v(a, p)$. If $p \in \mathcal{E} \cap \mathcal{P}'$, then by Lemma 1(3) $p \notin f(a)$, so $a$ strictly prefers $M(a)$ to $p$, giving $v(a, p) = -1 = -1 + 0 = \alpha(a) + \beta(p)$.
- *Case 2: $M(a) \in f(a)$ and $a \in \mathcal{O} \cap \mathcal{A}$, so $\alpha(a) = 0$.*
  Since $M(a) \in f(a)$ and $\beta(p) \ge 0$, we have $v(a, p) \le 0 \le \alpha(a) + \beta(p)$.
- *Case 3: $M(a) \notin f(a)$, so $\alpha(a) = 0$.*
  By (I) and Lemma 1(4), every applicant in $(\mathcal{O} \cup \mathcal{U}) \cap \mathcal{A}$ is matched in $M \cap E_1$, so we must have $a \in \mathcal{E} \cap \mathcal{A}$ and (by (II)) $M(a) \in s(a)$. If $p \in (\mathcal{O} \cup \mathcal{U}) \cap \mathcal{P}'$, then $\alpha(a) + \beta(p) = 0 + 1 = 1 \ge v(a, p)$. If $p \in \mathcal{E} \cap \mathcal{P}'$, then by definition of $s(a)$, $\mathrm{rank}(a, p) \ge r_{\mathcal{E}}(a) = \mathrm{rank}(a, M(a))$, so $v(a, p) \le 0 = 0 + 0 = \alpha(a) + \beta(p)$.

Next, count $\sum_{a \in \mathcal{A}} \alpha(a)$. By (I) and Lemma 1(4), the applicants in $(\mathcal{E} \cup \mathcal{U}) \cap \mathcal{A}$ matched in $M \cap E_1$ are precisely:
- all applicants in $\mathcal{U} \cap \mathcal{A}$, matched bijectively to $\mathcal{U} \cap \mathcal{P}'$ (count $|\mathcal{U} \cap \mathcal{P}'|$), and
- those applicants in $\mathcal{E} \cap \mathcal{A}$ matched by $M \cap E_1$ to $\mathcal{O} \cap \mathcal{P}'$, which saturates all of $\mathcal{O} \cap \mathcal{P}'$ (count $|\mathcal{O} \cap \mathcal{P}'|$).

Hence
$$\sum_{a \in \mathcal{A}} \alpha(a) = -(|\mathcal{O} \cap \mathcal{P}'| + |\mathcal{U} \cap \mathcal{P}'|) = -\sum_{p \in \mathcal{P}'} \beta(p).$$
Therefore, for any applicant-complete matching $M'$ of $G'$, since $M'$ injects $\mathcal{A}$ into $\mathcal{P}'$ and $\beta(p) \ge 0$ for all $p \in \mathcal{P}'$:
$$\sum_{a \in \mathcal{A}} v_{M', M}(a) \le \sum_{a \in \mathcal{A}} \big(\alpha(a) + \beta(M'(a))\big) \le \sum_{a \in \mathcal{A}} \alpha(a) + \sum_{p \in \mathcal{P}'} \beta(p) = 0.$$
Thus $M$ is popular in $G'$.

### Necessity ($\Rightarrow$)
Assume $M$ is a popular applicant-complete matching of $G'$.

**Proof of (I).** Suppose for contradiction that $M \cap E_1$ is not a maximum matching of $G_1$. Then $G_1$ contains a simple $(M \cap E_1)$-augmenting path $\pi = (a_0, p_1, a_1, \dots, a_{k-1}, p_k)$ ($k \ge 1$) with $a_0 \in \mathcal{A}$ and $p_k \in \mathcal{P}'$ unmatched in $M \cap E_1$, $(a_i, p_{i+1}) \in E_1 \setminus M$ for $0 \le i \le k-1$, and $(p_i, a_i) \in M \cap E_1$ for $1 \le i \le k-1$.

Notice that $a_0$ is matched in $M$ to some post $M(a_0) \notin f(a_0)$ (since $a_0$ is unmatched in $M \cap E_1$). Note also that replacing any applicant $x$'s assigned post by $l(x)$ yields a valid applicant-complete matching (since $l(x)$ is private to $x$) and decreases $x$'s vote by at most $1$ (i.e., $v(x, l(x)) \ge -1$, and $0$ if $M(x) = l(x)$).

- *Subcase 1a: $p_k$ is unmatched in $M$ or $p_k = M(a_0)$.* Form $M'$ by flipping $\pi$ (removing $(p_i, a_i)$ for $1 \le i \le k-1$ and $(a_0, M(a_0))$, and adding $(a_i, p_{i+1})$ for $0 \le i \le k-1$). Note that if $p_k$ is unmatched in $M$, no other applicant is displaced; if $p_k = M(a_0)$, then $k \ge 2$ (as $(a_0, p_1) \in E_1 \setminus M$) and $(a_0, p_k)$ is already removed as $(a_0, M(a_0))$, so again no other applicant is displaced. Votes: $a_0$ moves from $M(a_0) \notin f(a_0)$ to $p_1 \in f(a_0)$ ($+1$); $a_1, \dots, a_{k-1}$ move from $f(a_i)$ to $f(a_i)$ ($0$); all others stay put ($0$). Total $+1 > 0$, contradicting popularity of $M$.
- *Subcase 1b: $p_k$ is matched in $M$ to some $a^* \in \mathcal{A}$ with $a^* \neq a_0$ (i.e., $p_k \neq M(a_0)$).* Since $p_k$ is unmatched in $M \cap E_1$, $(a^*, p_k) \notin E_1$, so $M(a^*) = p_k \notin f(a^*)$. Because $a_1, \dots, a_{k-1}$ are all matched in $M \cap E_1$ while $a^*$ is not, and $a^* \neq a_0$ by assumption, we have $a^* \notin \{a_0, a_1, \dots, a_{k-1}\}$. Pick any $q \in f(a^*)$; note $q \neq p_k$ (as $p_k \notin f(a^*)$).
  - If $q = M(a_0)$: form $M'$ by removing $(a_0, M(a_0))$, $(a^*, p_k)$, and $(p_i, a_i)$ ($1 \le i \le k-1$), and adding $(a_i, p_{i+1})$ ($0 \le i \le k-1$) and $(a^*, q)$. Votes: $a_0$ gets $+1$, $a^*$ gets $+1$, $a_1, \dots, a_{k-1}$ get $0$, others $0$. Total $+2 > 0$, contradiction.
  - If $q = p_j$ for some $1 \le j \le k-1$: form $M'$ by flipping the cycle $(a_j, p_{j+1}, a_{j+1}, \dots, p_k, a^*, p_j)$ (removing $(p_i, a_i)$ for $j \le i \le k-1$ and $(a^*, p_k)$, and adding $(a_i, p_{i+1})$ for $j \le i \le k-1$ and $(a^*, p_j)$). Votes: $a^*$ gets $+1$, $a_j, \dots, a_{k-1}$ get $0$, others $0$. Total $+1 > 0$, contradiction.
  - If $q$ is unmatched in $M$: form $M'$ by removing $(a_0, M(a_0))$, $(a^*, p_k)$, and $(p_i, a_i)$ ($1 \le i \le k-1$), and adding $(a_i, p_{i+1})$ ($0 \le i \le k-1$) and $(a^*, q)$. Votes: $a_0$ gets $+1$, $a^*$ gets $+1$, others $0$. Total $+2 > 0$, contradiction.
  - Otherwise, $q \notin \{M(a_0), p_1, \dots, p_k\}$ and $q$ is matched in $M$ to some $a^{**} \in \mathcal{A}$. Since $M$ is a matching, $a^{**} \notin \{a_0, a_1, \dots, a_{k-1}, a^*\}$. Note also $q \neq l(a^{**})$ (because $q \in f(a^*)$ and $l(a^{**})$ is adjacent only to $a^{**} \neq a^*$), so $l(a^{**})$ is free in $M$. Form $M'$ by removing $(a_0, M(a_0))$, $(a^*, p_k)$, $(a^{**}, q)$, and $(p_i, a_i)$ ($1 \le i \le k-1$), and adding $(a_i, p_{i+1})$ ($0 \le i \le k-1$), $(a^*, q)$, and $(a^{**}, l(a^{**}))$. Votes: $a_0$ gets $+1$, $a^*$ gets $+1$, $a^{**}$ gets $-1$, $a_1, \dots, a_{k-1}$ get $0$, others $0$. Total $+1 > 0$, contradiction.

This proves (I).

**Proof of (II).** Suppose for contradiction that some $a \in \mathcal{A}$ satisfies $M(a) \notin f(a) \cup s(a)$. By (I) and Lemma 1(4), every applicant in $(\mathcal{O} \cup \mathcal{U}) \cap \mathcal{A}$ is matched in $M \cap E_1$ (hence to $f(a)$), so $a \in \mathcal{E} \cap \mathcal{A}$. Moreover, $N_G(a) \neq \emptyset$ (otherwise $a \in \mathcal{U}$), so $s(a) \neq \emptyset$. Furthermore, $M(a) \in \mathcal{E} \cap \mathcal{P}'$: if instead $M(a) \in (\mathcal{O} \cup \mathcal{U}) \cap \mathcal{P}'$, then by (I) and Lemma 1(4) the post $M(a)$ must be matched in $M \cap E_1$, forcing $(a, M(a)) \in E_1$ and $M(a) \in f(a)$, a contradiction.

Fix any $q \in s(a) \subseteq \mathcal{E} \cap \mathcal{P}'$. Since $M(a) \in \mathcal{E} \cap \mathcal{P}'$ and $M(a) \notin s(a)$, the applicant $a$ strictly prefers $q$ to $M(a)$ (and $q \neq M(a)$).

- *Subcase 2a: $q$ is unmatched in $M$.* Move $a$ from $M(a)$ to $q$. Votes: $a$ gets $+1$, all others $0$. Total $+1 > 0$, contradiction.
- *Subcase 2b: $q$ is matched in $M$ to some $a^* \in \mathcal{A}$ with $(a^*, q) \notin E_1$.* Clearly $a^* \neq a$. Pick any $p^* \in f(a^*)$ (note $p^* \neq q$).
  - If $p^* = M(a)$: swap $(a, M(a)), (a^*, q)$ to $(a, q), (a^*, M(a))$. Votes: $a$ gets $+1$, $a^*$ gets $+1$, others $0$. Total $+2 > 0$, contradiction.
  - If $p^*$ is unmatched in $M$: replace $(a, M(a)), (a^*, q)$ with $(a, q), (a^*, p^*)$. Votes: $a$ gets $+1$, $a^*$ gets $+1$, others $0$. Total $+2 > 0$, contradiction.
  - Otherwise $p^* \notin \{q, M(a)\}$ is matched in $M$ to some $a^{**} \notin \{a, a^*\}$, and $p^* \neq l(a^{**})$ (since $p^* \in f(a^*)$ and $a^* \neq a^{**}$). Replace $(a, M(a)), (a^*, q), (a^{**}, p^*)$ with $(a, q), (a^*, p^*), (a^{**}, l(a^{**}))$. Votes: $a$ gets $+1$, $a^*$ gets $+1$, $a^{**}$ gets $-1$, others $0$. Total $+1 > 0$, contradiction.
- *Subcase 2c: $q$ is matched in $M$ to some $a^* \in \mathcal{A}$ with $(a^*, q) \in M \cap E_1$.* Apply Lemma 1(2) to the maximum matching $M \cap E_1$ of $G_1$: since $q \in \mathcal{E} \cap \mathcal{P}' = R_P \cap \mathcal{P}'$, there exists a simple directed path in $D_P(G_1, M \cap E_1)$ from some $(M \cap E_1)$-unmatched post $q_0 \in \mathcal{P}' \setminus V(M \cap E_1)$ to $q$:
  $$\pi = (q_0, b_1, q_1, b_2, q_2, \dots, b_k, q_k = q) \qquad (k \ge 1),$$
  where $(b_i, q_{i-1}) \in E_1 \setminus M$ and $(b_i, q_i) \in M \cap E_1$ for all $1 \le i \le k$ (note $b_k = a^*$, and $k \ge 1$ because $q$ is matched in $M \cap E_1$ while $q_0$ is not). Every $b_i$ lies in $R_P \cap \mathcal{A} = \mathcal{O} \cap \mathcal{A}$, so $a \notin \{b_1, \dots, b_k\}$ (as $a \in \mathcal{E} \cap \mathcal{A}$). Every $q_i$ lies in $\mathcal{E} \cap \mathcal{P}'$.
  - If $q_0 = M(a)$ or $q_0$ is unmatched in $M$: replace $(a, M(a))$ and $(b_i, q_i)$ ($1 \le i \le k$) by $(a, q_k)$ and $(b_i, q_{i-1})$ ($1 \le i \le k$). Votes: $a$ gets $+1$, $b_1, \dots, b_k$ get $0$ (both $q_i, q_{i-1} \in f(b_i)$), others $0$. Total $+1 > 0$, contradiction.
  - Otherwise $q_0 \neq M(a)$ is matched in $M$ to some $c \in \mathcal{A}$. Since $q_0$ is unmatched in $M \cap E_1$, $(c, q_0) \notin E_1$, so $M(c) = q_0 \notin f(c)$ and $c \notin \{a, b_1, \dots, b_k\}$. Pick any $r \in f(c)$ (note $r \neq q_0$).
    - If $r = q_j$ for some $1 \le j \le k$: replace $(c, q_0)$ and $(b_i, q_i)$ ($1 \le i \le j$) by $(c, q_j)$ and $(b_i, q_{i-1})$ ($1 \le i \le j$). Votes: $c$ gets $+1$, $b_1, \dots, b_j$ get $0$, others $0$. Total $+1 > 0$, contradiction.
    - If $r = M(a)$ or $r$ is unmatched in $M$: replace $(a, M(a)), (c, q_0)$, and $(b_i, q_i)$ ($1 \le i \le k$) by $(a, q_k), (c, r)$, and $(b_i, q_{i-1})$ ($1 \le i \le k$). Votes: $a$ gets $+1$, $c$ gets $+1$, $b_1, \dots, b_k$ get $0$, others $0$. Total $+2 > 0$, contradiction.
    - Otherwise $r \notin \{M(a), q_0, q_1, \dots, q_k\}$ is matched in $M$ to some $d \in \mathcal{A}$. Since $M(a), M(c) = q_0$, and $M(b_i) = q_i$ are all distinct from $r$, we have $d \notin \{a, c, b_1, \dots, b_k\}$, and $r \neq l(d)$ (since $r \in f(c)$ and $c \neq d$). Replace $(a, M(a)), (c, q_0), (d, r)$, and $(b_i, q_i)$ ($1 \le i \le k$) by $(a, q_k), (c, r), (d, l(d))$, and $(b_i, q_{i-1})$ ($1 \le i \le k$). Votes: $a$ gets $+1$, $c$ gets $+1$, $d$ gets $-1$, $b_1, \dots, b_k$ get $0$, others $0$. Total $+1 > 0$, contradiction.

This proves (II) and completes the proof of Theorem 1. $\square$

---

## 4. The Logspace-Uniform $\mathrm{NC}^2$ Reduction to Unweighted $\mathrm{MCBM}$

Define the subgraph $H' = (\mathcal{A} \cup \mathcal{P}', E_{H'})$ of $G'$ by specifying the incident edges of each applicant $a \in \mathcal{A}$:
- If $a \in \mathcal{O} \cap \mathcal{A}$: all $(a, p) \in E_1$ with $p \in \mathcal{E} \cap \mathcal{P}'$.
- If $a \in \mathcal{U} \cap \mathcal{A}$: all $(a, p) \in E_1$ with $p \in \mathcal{U} \cap \mathcal{P}'$.
- If $a \in \mathcal{E} \cap \mathcal{A}$: all $(a, p) \in E_1$ with $p \in \mathcal{O} \cap \mathcal{P}'$, together with all $(a, p) \in E'$ with $p \in s(a)$ (note $s(a) \subseteq \mathcal{E} \cap \mathcal{P}'$).

Now add a set $\mathcal{D}$ of exactly **$n_{\mathcal{P}} = |\mathcal{P}|$ fresh dummy applicants** to form the **balanced** bipartite graph
$$H^* := \big((\mathcal{A} \cup \mathcal{D}) \cup \mathcal{P}',\; E_{H^*}\big), \qquad E_{H^*} := E_{H'} \cup \big(\mathcal{D} \times (\mathcal{E} \cap \mathcal{P}')\big).$$
Note that both sides of $H^*$ have size $|\mathcal{A} \cup \mathcal{D}| = n_{\mathcal{A}} + n_{\mathcal{P}} = n = |\mathcal{P}'|$.

**Theorem 2 (Exact Reduction via Perfect Matching in $H^*$).**
1. The instance $G$ admits a popular matching if and only if $H^*$ has a perfect matching (i.e., $\nu(H^*) = n$).
2. For every perfect matching $M^*$ of $H^*$, the restriction $M := M^* \cap E$ is a popular matching of $G$.

*Proof.*
**(1, $\Rightarrow$):** Suppose $G$ admits a popular matching, so by Proposition 1 there exists an applicant-complete popular matching $M'$ of $G'$. By Theorem 1, $M' \cap E_1$ is a maximum matching of $G_1$ and $M'(a) \in f(a) \cup s(a)$ for all $a \in \mathcal{A}$. By Lemma 1(4):
- every $a \in \mathcal{O} \cap \mathcal{A}$ is matched by $M' \cap E_1$ to some $p \in \mathcal{E} \cap \mathcal{P}'$;
- every $a \in \mathcal{U} \cap \mathcal{A}$ is matched by $M' \cap E_1$ to some $p \in \mathcal{U} \cap \mathcal{P}'$;
- every $a \in \mathcal{E} \cap \mathcal{A}$ is matched either by $M' \cap E_1$ to some $p \in \mathcal{O} \cap \mathcal{P}'$ (since $N_{G_1}(\mathcal{E} \cap \mathcal{A}) \subseteq \mathcal{O} \cap \mathcal{P}'$ by Lemma 1(3)) or to some $p \in s(a) \subseteq \mathcal{E} \cap \mathcal{P}'$.

Hence $M' \subseteq E_{H'}$. Moreover, by Lemma 1(4), $M'$ saturates all of $(\mathcal{O} \cup \mathcal{U}) \cap \mathcal{P}'$. Since $|M'| = n_{\mathcal{A}}$ and $|\mathcal{P}'| = n_{\mathcal{A}} + n_{\mathcal{P}}$, the set $\mathcal{P}' \setminus V(M')$ has size exactly $n_{\mathcal{P}} = |\mathcal{D}|$ and is entirely contained in $\mathcal{E} \cap \mathcal{P}'$. Adding any bijection between $\mathcal{D}$ and $\mathcal{P}' \setminus V(M')$ yields a perfect matching $M^*$ of $H^*$.

**(1, $\Leftarrow$) and (2):** Let $M^*$ be any perfect matching of $H^*$, and set $M' := M^* \cap (\mathcal{A} \times \mathcal{P}') \subseteq E_{H'}$. Because $M^*$ is perfect, $M'$ is an applicant-complete matching of $G'$, and by definition of $E_{H'}$ every $a \in \mathcal{A}$ satisfies $M'(a) \in f(a) \cup s(a)$ (condition (II) of Theorem 1).

Next, every dummy applicant $x \in \mathcal{D}$ has neighbors only in $\mathcal{E} \cap \mathcal{P}'$, so every post in $(\mathcal{O} \cup \mathcal{U}) \cap \mathcal{P}'$ is matched in $M^*$ to a real applicant in $\mathcal{A}$, i.e., in $M'$. By construction of $E_{H'}$, check the three pairwise disjoint subsets of edges of $M'$:
- $S_1$: edges of $M'$ incident to $\mathcal{O} \cap \mathcal{P}'$. Every edge of $E_{H'}$ incident to $\mathcal{O} \cap \mathcal{P}'$ connects $\mathcal{O} \cap \mathcal{P}'$ to $\mathcal{E} \cap \mathcal{A}$ and lies in $E_1$. Thus $S_1 \subseteq M' \cap E_1$ and $|S_1| = |\mathcal{O} \cap \mathcal{P}'|$.
- $S_2$: edges of $M'$ incident to $\mathcal{O} \cap \mathcal{A}$. Every edge of $E_{H'}$ incident to $\mathcal{O} \cap \mathcal{A}$ connects $\mathcal{O} \cap \mathcal{A}$ to $\mathcal{E} \cap \mathcal{P}'$ and lies in $E_1$. Since $M'$ saturates $\mathcal{A}$, we have $S_2 \subseteq M' \cap E_1$ and $|S_2| = |\mathcal{O} \cap \mathcal{A}|$.
- $S_3$: edges of $M'$ incident to $\mathcal{U} \cap \mathcal{P}'$. Every edge of $E_{H'}$ incident to $\mathcal{U} \cap \mathcal{P}'$ connects $\mathcal{U} \cap \mathcal{P}'$ to $\mathcal{U} \cap \mathcal{A}$ and lies in $E_1$. Thus $S_3 \subseteq M' \cap E_1$ and $|S_3| = |\mathcal{U} \cap \mathcal{P}'|$.

The endpoint classes $(\mathcal{O} \cap \mathcal{P}') \cup (\mathcal{E} \cap \mathcal{A})$, $(\mathcal{O} \cap \mathcal{A}) \cup (\mathcal{E} \cap \mathcal{P}')$, and $(\mathcal{U} \cap \mathcal{P}') \cup (\mathcal{U} \cap \mathcal{A})$ are pairwise disjoint, so $S_1, S_2, S_3$ are pairwise disjoint subsets of $M' \cap E_1$. By Lemma 1(4):
$$|M' \cap E_1| \ge |S_1| + |S_2| + |S_3| = |\mathcal{O} \cap \mathcal{P}'| + |\mathcal{O} \cap \mathcal{A}| + |\mathcal{U} \cap \mathcal{P}'| = \nu(G_1).$$
Thus $M' \cap E_1$ is a maximum-cardinality matching of $G_1$ (condition (I) of Theorem 1). By Theorem 1, $M'$ is popular in $G'$; by Proposition 1, $M := M' \cap E = M^* \cap E$ is popular in $G$. $\square$

### Parallel Complexity ($\mathrm{NC}^2$ Turing Reduction)

Given $G = (\mathcal{A} \cup \mathcal{P}, E)$ with rank partition (encoded as pairs $(e, \mathrm{rank}(e))$):
1. **Construct $G'$ and $G_1$ (uniform $\mathrm{NC}^1$):** Compute $r_{\max} = \max_{e \in E} \mathrm{rank}(e)$ (or $0$ if $E = \emptyset$), append last-resort edges $(a, l(a))$ of rank $r_{\max} + 1$. For each $a \in \mathcal{A}$ in parallel, compute $r_{\min}(a) = \min_{(a,p) \in E'} \mathrm{rank}(a, p)$ by a balanced binary min-tree of depth $O(\log n)$, and keep edges achieving $r_{\min}(a)$ to form $G_1$. (If ranks are given in arbitrary integer format, pairwise comparisons run in $\mathrm{AC}^0$ / $\mathrm{NC}^1$ in the bit-length.)
2. **Compute $(\mathcal{E}, \mathcal{O}, \mathcal{U})$ of $G_1$ (2 options):**
   - *Search oracle:* Make **1** call to search-$\mathrm{MCBM}$ on $G_1$ to get $M_1$. Form the directed graphs $D_A, D_P$ (in $\mathrm{AC}^0$) and compute reachability sets $R_A, R_P$ from $A_0, P_0$ by repeated squaring of the $(2n) \times (2n)$ Boolean adjacency matrix ($\lceil \log_2(2n) \rceil$ squarings, depth $O(\log^2 n)$, $O(n^3)$ processors — logspace-uniform $\mathrm{NC}^2$). Read off $(\mathcal{E}, \mathcal{O}, \mathcal{U})$ by Lemma 1(2).
   - *Decision oracle:* Make $(2n + 1)n = O(n^2)$ parallel (non-adaptive) YES/NO queries to decision-$\mathrm{MCBM}$ testing $\nu(G_1) \ge k$ and $\nu(G_1 - v) \ge k$ for all $v \in V(G_1)$ and $k \in [n]$ (depth $O(1)$), determining $\nu(G_1)$ and $\nu(G_1 - v)$ in $\mathrm{AC}^0$ (or equivalently $2n+1$ parallel calls to a function oracle returning $\nu$). Identify $\mathcal{E} = \{v : \nu(G_1 - v) = \nu(G_1)\}$ by Lemma 1(5), $\mathcal{O} = \{v \notin \mathcal{E} : \exists u \in \mathcal{E},\, (u,v) \in E_1\}$ in $\mathrm{AC}^0$, and $\mathcal{U} = V(G_1) \setminus (\mathcal{E} \cup \mathcal{O})$ in $\mathrm{AC}^0$.
3. **Construct $H^*$ (uniform $\mathrm{NC}^1$):** For each $a \in \mathcal{E} \cap \mathcal{A}$ in parallel, compute $r_{\mathcal{E}}(a) = \min\{\mathrm{rank}(a, p) : (a,p) \in E',\, p \in \mathcal{E} \cap \mathcal{P}'\}$ and $s(a)$ by a balanced binary min-tree. Output the edges of $H'$ and add the $n_{\mathcal{P}}$ dummy vertices $\mathcal{D}$ connected to all of $\mathcal{E} \cap \mathcal{P}'$ in $\mathrm{AC}^0$. Note $|V(H^*)| = 2n$.
4. **Solve $H^*$ (**1** call to $\mathrm{MCBM}$):** Call search-$\mathrm{MCBM}$ (resp. decision-$\mathrm{MCBM}$ with threshold $n$) on $H^*$. If $|M^*| < n$ (resp. $\nu(H^*) < n$), report that no popular matching exists; otherwise output $M^* \cap E$ (resp. YES).

Every step outside the $\mathrm{MCBM}$ oracle calls is logspace-uniform $\mathrm{NC}^2$ (total size $O(n^2)$ edges, polynomial processors, depth $O(\log^2 n)$). This proves **Conjecture 1** (`conj:nc-reduction-left`) unconditionally in both the search and decision settings! Together with Hu and Garg's Theorem `thm:nc-reduction` (`1910.13386v2`, §4, which proves search-$\mathrm{MCBM} \le_{\mathrm{NC}}$ search-Popular Matching since every all-rank-1 instance always admits a popular matching), search-Popular Matching with ties and search-$\mathrm{MCBM}$ are $\mathrm{NC}$-equivalent. $\square$

---

## 5. Corollaries: $\mathrm{RNC}$, $\mathrm{NC}$ (via TR26-100), and Maximum-Cardinality Popular Matching

1. **Corollary 1 (Unconditional: Popular Matching with ties $\in \mathrm{RNC}$).**
   By Mulmuley–Vazirani–Vazirani (1987), unweighted $\mathrm{MCBM}$ (search and decision) lies in $\mathrm{RNC}^2$ (for non-perfect maximum matching on the unbalanced graph $G_1 = (\mathcal{A} \cup \mathcal{P}', E_1)$ with $|\mathcal{A}| = n_{\mathcal{A}} \le n = |\mathcal{P}'|$ — if $n_{\mathcal{A}} = 0$, trivially $M_1 = \emptyset$ — test all thresholds $k \in \{1, \dots, n_{\mathcal{A}}\}$ in parallel via the balanced $(n + n_{\mathcal{A}} - k) \times (n + n_{\mathcal{A}} - k)$ bipartite graph $G_{1,k}$ formed from $G_1$ by adding a set $D_L$ of $n - k$ dummy vertices on the $\mathcal{A}$-side adjacent to all of $\mathcal{P}'$ and a set $D_R$ of $n_{\mathcal{A}} - k$ dummy vertices on the $\mathcal{P}'$-side adjacent to all of $\mathcal{A}$, with no edges between $D_L$ and $D_R$; $G_{1,k}$ has a perfect matching iff $\nu(G_1) \ge k$, and any perfect matching $M_k$ of $G_{1,k}$ restricts to a matching $M_k \cap E_1$ of $G_1$ of size exactly $k$ — since $D_L$ covers $n - k$ vertices of $\mathcal{P}'$ and $D_R$ covers $n_{\mathcal{A}} - k$ vertices of $\mathcal{A}$, forcing the remaining $k$ vertices on each side to match inside $E_1$ — and conversely any size-$k$ matching in $E_1$ extends to a perfect matching of $G_{1,k}$ by matching remaining vertices to $D_L, D_R$. Note $\nu(G_1) \ge 1$ whenever $n_{\mathcal{A}} \ge 1$ because every $a \in \mathcal{A}$ has $f(a) \neq \emptyset$. Running $\lceil \log_2(8n) \rceil$ independent parallel copies of MVV per threshold $k$ yields failure probability $\le 1/(8n)$ per $k$ and hence $\le 1/8$ overall in Round 1 by a union bound, staying in $\mathrm{RNC}^2$). Substituting this into our 2-round $\mathrm{NC}^2$ reduction places Popular Matching with ties (search and decision) in $\mathrm{RNC}$ unconditionally, resolving the final open problem of `arXiv:1910.13386v2` §6. (For Round 2 on $H^*$, run $3$ independent parallel copies of MVV so its failure probability is at most $1/8$, and select a maximum-cardinality valid matching among the returned outputs in $\mathrm{NC}^1$, giving total error probability at most $1/4$.)

2. **Corollary 2 (Conditional on `ECCC TR26-100`: Popular Matching with ties $\in \mathrm{NC}$).**
   By Chatterjee, Ghosh, Gurjar, Raj, and Thierauf (*"Bipartite Matching is in NC"*, `ECCC TR26-100`, June 2026), both unweighted and polynomially weighted bipartite matching (search and decision) lie in deterministic $\mathrm{NC}$. Substituting into our reduction places Popular Matching with ties (search and decision) in deterministic $\mathrm{NC}$.

3. **Corollary 3 (Maximum-Cardinality Popular Matching with ties).**
   Assign edge weights $w : E_{H^*} \to \{n + 1, n + 2\}$ on $H^*$ by setting
   $$w(x, l(a)) := n + 2 \quad (x \in \mathcal{D},\; a \in \mathcal{A} \text{ with } l(a) \in \mathcal{E} \cap \mathcal{P}'), \qquad w(e) := n + 1 \quad \text{for all other } e \in E_{H^*}.$$
   Let $M^*$ be any maximum-weight matching of $(H^*, w)$ (assuming $n \ge 1$; if $n = 0$ the unique empty matching is trivially optimal).
   - *Cardinality first:* Any matching $M_1^*$ with $|M_1^*| \le n - 1$ has weight at most $(n - 1)(n + 2) = n^2 + n - 2$, whereas any perfect matching $M_2^*$ has weight at least $n(n + 1) = n^2 + n > n^2 + n - 2$. So $H^*$ has a perfect matching iff $w(M^*) \ge n(n + 1)$, and in that case $M^*$ is necessarily a perfect matching!
   - *Maximum real size:* For any perfect matching $M^*$ of $H^*$, its total weight is
     $$w(M^*) = n(n + 1) + |\{x \in \mathcal{D} : M^*(x) \in \{l(a) : a \in \mathcal{A}\}\}|.$$
     Since $M^*$ pairs every last-resort post $l(a)$ with either $a$ (when $a$ is unmatched in $M = M^* \cap E$) or a dummy vertex $x \in \mathcal{D}$ (when $a$ is matched to a real post in $\mathcal{P}$ — note $\deg_{H'}(l(a)) \le 1$, with only possible neighbor $a$, and $l(a)$ connects to $\mathcal{D}$ iff $l(a) \in \mathcal{E} \cap \mathcal{P}'$, while if $l(a) \notin \mathcal{E} \cap \mathcal{P}'$ then $N_G(a) = \emptyset$ and $a$ is unmatched in every matching of $G$), the number of dummy vertices matched to last-resort posts equals $|M| = |\{a \in \mathcal{A} : M(a) \in \mathcal{P}\}|$. More explicitly:
     - Every $a \in \mathcal{A}$ with $N_G(a) \neq \emptyset$ has $l(a) \in \mathcal{E} \cap \mathcal{P}'$ (Lemma 1(6)), and in $M^*$ the post $l(a)$ is matched either to $a$ (if $a \notin V(M)$) or to a dummy vertex in $\mathcal{D}$ (if $a \in V(M)$).
     - Every $a \in \mathcal{A}$ with $N_G(a) = \emptyset$ has $l(a) \in \mathcal{U} \cap \mathcal{P}'$, so $l(a)$ is matched to $a$ and has no edges to $\mathcal{D}$.
     Thus $|\{x \in \mathcal{D} : M^*(x) \in \{l(a)\}\}| = |\{a \in \mathcal{A} : a \in V(M)\}| = |M|$!
   - By Theorem 2 and the exact bijection between popular matchings of $G$ and restrictions $M^* \cap E$ of perfect matchings of $H^*$ (Theorem 2(1)–(2)), a maximum-weight matching of $(H^*, w)$ yields a **maximum-cardinality popular matching** of $G$!
   Since $w$ takes values in $\{n+1, n+2\}$ (polynomially bounded!), Maximum-Cardinality Popular Matching with ties is unconditionally in $\mathrm{RNC}$ (via Mulmuley–Vazirani–Vazirani 1987) and in deterministic $\mathrm{NC}$ conditional on `ECCC TR26-100`. $\square$

---

## 6. Explicit Scope Boundaries

- **Settles:** `arXiv:1910.13386v2` §4 Conjecture 1 (`conj:nc-reduction-left`: Popular Matching with ties $\leq_{\mathrm{NC}}$ Maximum-Cardinality Bipartite Matching, both search and decision, unconditionally), §6 RNC open problem (Popular Matching with ties $\in \mathrm{RNC}$ unconditionally; $\in \mathrm{NC}$ conditional on `ECCC TR26-100`), and Maximum-Cardinality Popular Matching with ties ($\in \mathrm{RNC}$ unconditionally; $\in \mathrm{NC}$ conditional on `ECCC TR26-100`).
- **Does NOT settle:** The other sentence in §6 regarding $\mathrm{NC}$ reductions among Pareto-optimal matching, rank-maximal matching, and fair matching (note rank-maximal/fair weights are exponential, $n_1^{n_2+1}$), nor two-sided preference lists with ties (where popular matching existence is $\mathrm{NP}$-complete).
