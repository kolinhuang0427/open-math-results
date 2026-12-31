# Affirmative Resolution of Ernst–Sieben (2014/2018) Question 1: Directed Cycles in Simplified Structure Digraphs

## 1. Exact Statement and Answer

**Primary source:** Dana C. Ernst and Nándor Sieben, *"Impartial achievement and avoidance games for generating finite groups"*, `arXiv:1407.0784v2` (`groupGen.tex`, updated `2017-10-01`, Section 10 `\section{Further questions}`, item 1; published in *International Journal of Game Theory* **47**(2):509–542, 2018, `doi:10.1007/s00182-017-0602-x`; all verbatim quotations and definitions below were verified directly against `arXiv:1407.0784v2`, while the paywalled *IJGT* VoR was not directly inspected).

> **Question 1 (Ernst–Sieben, `groupGen.tex`, Section 10):**
> *"Is it possible to have a directed cycle in the simplified structure digraph? This never happens for the groups we have considered, but are there groups for which this is possible?"*

**Answer:** **YES.** For every odd prime $p$ and every integer $r \ge 3$, the simplified structure digraph of the avoidance game $\mathrm{DNG}\!\left(\mathrm{PSL}(2, 11) \times \mathbb{Z}_p^r\right)$ contains both a directed $2$-cycle and a directed $3$-cycle. In particular, the explicit finite group
$$G = \mathrm{PSL}(2, 11) \times \mathbb{Z}_3^3 \qquad (|G| = 660 \cdot 27 = 17{,}820)$$
has a $6$-vertex simplified structure digraph for $\mathrm{DNG}(G)$ containing both a directed $2$-cycle and a directed $3$-cycle.

---

## 2. Preliminaries and Exact Definitions

We follow Ernst and Sieben (`groupGen.tex`, Sections 2–3) verbatim. For a nontrivial finite group $G$:
- $\mathcal{M}(G)$ is the set of maximal proper subgroups of $G$, and $\mathcal{I}(G) := \{\bigcap \mathcal{N} \mid \emptyset \neq \mathcal{N} \subseteq \mathcal{M}(G)\}$ is the set of *intersection subgroups* of $G$ (partially ordered by inclusion, with unique minimum $\Phi(G)$).
- For any subset $S \subseteq G$, denote its $\mathcal{I}$-closure by
  $$\overline{S}^G := \bigcap \{M \in \mathcal{M}(G) \mid S \subseteq M\}$$
  (with the empty intersection interpreted as $G$). By Proposition 2.2 of Ernst–Sieben, $\langle S \rangle = G$ if and only if $\overline{S}^G = G$; otherwise $\overline{S}^G \in \mathcal{I}(G)$ is the unique smallest intersection subgroup containing $S$.
- For each $I \in \mathcal{I}(G)$, the *structure class* is $X_I := \mathcal{P}(I) \setminus \bigcup \{\mathcal{P}(J) \mid J \in \mathcal{I}(G),\; J \subset I\}$, i.e., $P \in X_I \iff \overline{P}^G = I$.
- In $\mathrm{DNG}(G)$, a position is a non-generating subset $P \subseteq G$, and its options are $\mathrm{opt}(P) = \{P \cup \{g\} \mid g \in G \setminus P,\; \langle P \cup \{g\} \rangle \neq G\}$. For $I, J \in \mathcal{I}(G)$ with $I \neq J$, $X_J \in \mathrm{opt}(X_I)$ iff $\mathrm{opt}(I) \cap X_J \neq \emptyset$, i.e., iff there exists $g \in G \setminus I$ such that $\overline{I \cup \{g\}}^G = J$. The *structure digraph* of $\mathrm{DNG}(G)$ has vertices $\{X_I \mid I \in \mathcal{I}(G)\}$ and directed edges $\{(X_I, X_J) \mid X_J \in \mathrm{opt}(X_I)\}$.
- Let $\mathrm{pty}(n) := n \bmod 2$ and $\mathrm{pty}(X_I) := \mathrm{pty}(|I|)$. The *type* of $X_I$ is $\mathrm{type}(X_I) := (\mathrm{pty}(I), \mathrm{nim}(P), \mathrm{nim}(Q))$ for even $P \in X_I$ and odd $Q \in X_I$; recursively from bottom up, $\mathrm{type}(X_I) = (\mathrm{pty}(I), a, b)$ where $A := \{\tilde{a} \mid (\epsilon, \tilde{a}, \tilde{b}) \in \mathrm{otype}(X_I)\}$, $B := \{\tilde{b} \mid (\epsilon, \tilde{a}, \tilde{b}) \in \mathrm{otype}(X_I)\}$,
  $$\mathrm{otype}(X_I) := \{\mathrm{type}(X_K) \mid X_K \in \mathrm{opt}(X_I)\}, \qquad \mathrm{Otype}(X_I) := \mathrm{otype}(X_I) \cup \{\mathrm{type}(X_I)\},$$
  and
  $$a := \mathrm{mex}(B),\; b := \mathrm{mex}(A \cup \{a\}) \text{ if } \mathrm{pty}(I) = 0; \qquad b := \mathrm{mex}(A),\; a := \mathrm{mex}(B \cup \{b\}) \text{ if } \mathrm{pty}(I) = 1.$$
- Two structure classes $X_I, X_J$ are *type equivalent* if $\mathrm{type}(X_I) = \mathrm{type}(X_J)$ and $\mathrm{Otype}(X_I) = \mathrm{Otype}(X_J)$. The *simplified structure digraph* of $\mathrm{DNG}(G)$ identifies type-equivalent structure classes and removes any resulting self-loops.
- By Ernst–Sieben (`groupGen.tex`, Section 3), every structure class of $\mathrm{DNG}(G)$ has type in
  $$T = \{t_1 := (0, 0, 1),\; t_2 := (1, 0, 1),\; t_3 := (1, 1, 0),\; t_4 := (1, 3, 2)\},$$
  according to the complete transition table reproduced below for reference (for odd $I$ with $t_1 \in \mathrm{otype}(X_I)$):

  | $\mathrm{otype}(X_I)$ (odd $|I|$, containing $t_1$) | $A$ | $B$ | $b = \mathrm{mex}(A)$ | $a = \mathrm{mex}(B \cup \{b\})$ | $\mathrm{type}(X_I)$ |
  |---|---|---|---|---|---|
  | $\{t_1\}$ | $\{0\}$ | $\{1\}$ | $1$ | $0$ | $t_2$ |
  | $\{t_1, t_2\}$ | $\{0\}$ | $\{1\}$ | $1$ | $0$ | $t_2$ |
  | $\{t_1, t_4\}$ | $\{0, 3\}$ | $\{1, 2\}$ | $1$ | $0$ | $t_2$ |
  | $\{t_1, t_2, t_4\}$ | $\{0, 3\}$ | $\{1, 2\}$ | $1$ | $0$ | $t_2$ |
  | $\{t_1, t_3\}$ | $\{0, 1\}$ | $\{0, 1\}$ | $2$ | $3$ | $t_4$ |
  | $\{t_1, t_2, t_3\}$ | $\{0, 1\}$ | $\{0, 1\}$ | $2$ | $3$ | $t_4$ |
  | $\{t_1, t_3, t_4\}$ | $\{0, 1, 3\}$ | $\{0, 1, 2\}$ | $2$ | $3$ | $t_4$ |
  | $\{t_1, t_2, t_3, t_4\}$ | $\{0, 1, 3\}$ | $\{0, 1, 2\}$ | $2$ | $3$ | $t_4$ |

---

## 3. Structural Lemmas

### Lemma 1 (Maximal and Intersection Subgroups of Perfect $\times$ Abelian Products)
Let $A$ be a finite perfect group ($[A, A] = A$) and let $B$ be a finite abelian group. Set $G := A \times B$. Then:
1. $\mathcal{M}(G) = \{M_A \times B \mid M_A \in \mathcal{M}(A)\} \sqcup \{A \times M_B \mid M_B \in \mathcal{M}(B)\}$.
2. When $B = \mathbb{Z}_p^r$ ($p$ prime, $r \ge 1$), $\mathcal{I}(B) \cup \{B\}$ is the lattice of all $\mathbb{F}_p$-subspaces of $B$,
   $$\mathcal{I}(G) = \{I_A \times H \mid I_A \in \mathcal{I}(A) \cup \{A\},\; H \le B,\; (I_A, H) \neq (A, B)\},$$
   and for every $I = I_A \times H \in \mathcal{I}(G)$ and every $(a, b) \in G$,
   $$\overline{I \cup \{(a, b)\}}^G = \overline{I_A \cup \{a\}}^A \times \langle H, b \rangle.$$

**Proof.**
1. By the Correspondence Theorem applied to the coordinate projections $\pi_A : G \to A$ and $\pi_B : G \to B$, every subgroup of the form $M_A \times B$ ($M_A \in \mathcal{M}(A)$) or $A \times M_B$ ($M_B \in \mathcal{M}(B)$) is maximal in $G$. Conversely, let $M \in \mathcal{M}(G)$. If $\pi_A(M) < A$, then $M \le \pi_A(M) \times B < G$, so maximality forces $M = \pi_A(M) \times B$ with $\pi_A(M) \in \mathcal{M}(A)$. Similarly, if $\pi_B(M) < B$, then $M = A \times \pi_B(M)$ with $\pi_B(M) \in \mathcal{M}(B)$. Suppose finally that $\pi_A(M) = A$ and $\pi_B(M) = B$. For any $a_1, a_2 \in A$, choose $b_1, b_2 \in B$ with $(a_1, b_1), (a_2, b_2) \in M$. Because $B$ is abelian, $[b_1, b_2] = 1_B$, so
   $$[(a_1, b_1), (a_2, b_2)] = ([a_1, a_2], 1_B) \in M.$$
   Since $A = [A, A]$ is generated by commutators, $A \times \{1_B\} \le M$. Then for any $(a, b) \in A \times B$, choosing $a' \in A$ with $(a', b) \in M$ yields $(a, b) = (a(a')^{-1}, 1_B)(a', b) \in M$, so $M = G$, contradicting $M \in \mathcal{M}(G)$.
2. In $B = \mathbb{Z}_p^r$, maximal subgroups are precisely the $(r - 1)$-dimensional $\mathbb{F}_p$-subspaces, and every subspace $H \le B$ is an intersection of hyperplanes (empty intersection for $H = B$). Intersecting a nonempty family $\mathcal{N} = \mathcal{N}_A \sqcup \mathcal{N}_B \subseteq \mathcal{M}(G)$ intersects the $A$-factors independently of the $B$-factors, giving $\mathcal{I}(G)$ as stated. Likewise, the maximal subgroups of $G$ containing $(I_A \times H) \cup \{(a, b)\}$ are precisely those $M_A \times B$ with $I_A \cup \{a\} \subseteq M_A$ together with those $A \times M_B$ with $H \cup \{b\} \subseteq M_B$; intersecting them yields $\overline{I_A \cup \{a\}}^A \times \overline{H \cup \{b\}}^B = \overline{I_A \cup \{a\}}^A \times \langle H, b \rangle$. $\blacksquare$

---

### Lemma 2 (Exact Characterization of `DNG(G)` Types and Hereditary $t_2$-Stability)
Let $G$ be any finite group of even order and let $I \in \mathcal{I}(G)$ have **odd** order. Then in $\mathrm{DNG}(G)$:
1. **(Even-Option Criterion):** $t_1 \in \mathrm{otype}(X_I)$ if and only if $I$ is contained in at least one even-order maximal subgroup of $G$.
2. **(Characterization of $t_3$):** $\mathrm{type}(X_I) = t_3$ if and only if every maximal subgroup $M \in \mathcal{M}(G)$ containing $I$ has odd order.
3. **(Characterization of $t_4$ vs. $t_2$):** If $I$ lies in at least one even-order maximal subgroup of $G$, then $\mathrm{type}(X_I) = t_4 \iff t_3 \in \mathrm{otype}(X_I)$, and $\mathrm{type}(X_I) = t_2 \iff t_3 \notin \mathrm{otype}(X_I)$.
4. **(Hereditary $t_2$-Stability):** If $I$ is contained in **no** odd-order maximal subgroup of $G$, then $\mathrm{type}(X_I) = t_2$ and $\mathrm{Otype}(X_I) = \{t_1, t_2\}$.

**Proof.**
1. ($\Rightarrow$) If $X_E \in \mathrm{opt}(X_I)$ has type $t_1$, then $|E|$ is even and $I \subset E \subseteq M$ for some $M \in \mathcal{M}(G)$, so $|M|$ is even. ($\Leftarrow$) Suppose $I \subseteq M \in \mathcal{M}(G)$ with $|M|$ even. By Cauchy's theorem, $M$ contains an element $\tau$ of order $2$; since $|I|$ is odd, $\tau \notin I$. Because $I \cup \{\tau\} \subseteq M < G$, $E := \overline{I \cup \{\tau\}}^G \in \mathcal{I}(G)$ satisfies $X_E \in \mathrm{opt}(X_I)$ and $2 \mid |E|$, whence $\mathrm{type}(X_E) = t_1$.
2. We proceed by reverse induction on $|I|$. If every maximal subgroup containing $I$ has odd order, then every $J \in \mathcal{I}(G)$ with $I \subset J$ also lies only in odd maximal subgroups (hence has odd order and $\mathrm{type}(X_J) = t_3$ by induction). Thus $\mathrm{otype}(X_I) \subseteq \{t_3\}$, which gives $b = \mathrm{mex}(\{1\}) = 0$ (or $\mathrm{mex}(\emptyset) = 0$) and $a = \mathrm{mex}(\{0\}) = 1$, so $\mathrm{type}(X_I) = (1, 1, 0) = t_3$. Conversely, if $I$ lies in some even maximal subgroup, then $t_1 \in \mathrm{otype}(X_I)$ by (1); as shown in the table in Section 2, every odd class with $t_1 \in \mathrm{otype}(X_I)$ has type $t_2$ or $t_4$, never $t_3$.
3. Immediate from (1) and direct inspection of all eight rows of the table in Section 2.
4. We proceed by reverse induction on $|I|$. Since $I \in \mathcal{I}(G)$ is proper and lies in no odd maximal subgroup, $I$ lies in at least one even maximal subgroup, so $t_1 \in \mathrm{otype}(X_I)$ by (1). For any option $X_J \in \mathrm{opt}(X_I)$, we have $I \subset J$. If $|J|$ is even, then $\mathrm{type}(X_J) = t_1$. If $|J|$ is odd, then $J$ also lies in no odd maximal subgroup (as $I \subset J$), so $\mathrm{type}(X_J) = t_2$ by induction. Thus $\{t_1\} \subseteq \mathrm{otype}(X_I) \subseteq \{t_1, t_2\}$, whence $\mathrm{type}(X_I) = t_2$ and $\mathrm{Otype}(X_I) = \mathrm{otype}(X_I) \cup \{t_2\} = \{t_1, t_2\}$. $\blacksquare$

---

### Lemma 3 (Types of Odd Product Classes in $\mathrm{DNG}(A \times \mathbb{Z}_p^r)$)
Let $A$ be a finite perfect group of even order, let $B = \mathbb{Z}_p^r$ ($p$ odd prime, $r \ge 3$), and put $G := A \times B$. Let $I_A \in \mathcal{I}(A)$ have odd order, let $H \le B$ be an $\mathbb{F}_p$-subspace of dimension $d := \dim_{\mathbb{F}_p}(H) \in \{0, 1, \dots, r\}$, and consider $I = I_A \times H \in \mathcal{I}(G)$ (which has odd order $|I_A| \cdot p^d$).
1. If $d = r$ (i.e., $H = B$), then $\mathrm{type}_G(X_{I_A \times B}) = t_3 \iff \mathrm{type}_A(X_{I_A}) = t_3$.
2. If $d \le r - 1$, then $t_1 \in \mathrm{otype}_G(X_{I_A \times H})$ and $\mathrm{type}_G(X_{I_A \times H}) \in \{t_2, t_4\}$.
3. If $d = r - 1$, then $\mathrm{type}_G(X_{I_A \times H}) = t_4 \iff \mathrm{type}_A(X_{I_A}) \in \{t_3, t_4\}$.
4. If $d \le r - 2$, then $\mathrm{type}_G(X_{I_A \times H}) = t_2$.

**Proof.**
1. By Lemma 1(1), the maximal subgroups of $G$ containing $I_A \times B$ are precisely $\{M_A \times B \mid M_A \in \mathcal{M}(A),\; I_A \subseteq M_A\}$. Since $|B| = p^r$ is odd, $\mathrm{pty}(|M_A \times B|) = \mathrm{pty}(|M_A|)$, so the claim follows immediately from Lemma 2(2).
2. If $d \le r - 1$, choose a hyperplane $M_B \in \mathcal{M}(B)$ containing $H$. Then $I_A \times H \subseteq A \times M_B \in \mathcal{M}(G)$, and $|A \times M_B| = |A| \cdot p^{r - 1}$ is even. By Lemma 2(1)–(2), $t_1 \in \mathrm{otype}_G(X_{I_A \times H})$ and $\mathrm{type}_G(X_{I_A \times H}) \neq t_3$, hence $\mathrm{type}_G(X_{I_A \times H}) \in \{t_2, t_4\}$.
3. By (1) and (2), the $t_3$-classes of $\mathrm{DNG}(G)$ are precisely $\{X_{J_A \times B} \mid J_A \in \mathcal{I}(A),\; \mathrm{type}_A(X_{J_A}) = t_3\}$. When $\dim(H) = r - 1$, picking any $b \in B \setminus H$ satisfies $\langle H, b \rangle = B$. By Lemma 1(2), $X_{I_A \times H}$ has an option of the form $X_{J_A \times B}$ (with $J_A \in \mathcal{I}(A)$) iff $J_A = I_A$ (taking $(1_A, b)$) or $X_{J_A} \in \mathrm{opt}_A(X_{I_A})$ (taking $(a, b)$ with $\overline{I_A \cup \{a\}}^A = J_A$). Hence $t_3 \in \mathrm{otype}_G(X_{I_A \times H})$ iff either $\mathrm{type}_A(X_{I_A}) = t_3$ or $t_3 \in \mathrm{otype}_A(X_{I_A})$. By Lemma 2(2)–(3) applied in $A$, the latter holds iff $\mathrm{type}_A(X_{I_A}) \in \{t_3, t_4\}$. Applying Lemma 2(3) in $G$ completes (3).
4. If $d \le r - 2$, then by Lemma 1(2) every option $X_{J_A \times H'} \in \mathrm{opt}_G(X_{I_A \times H})$ satisfies $\dim(H') \le d + 1 \le r - 1$, so $H' \neq B$. By (2), no such option has type $t_3$, so $t_3 \notin \mathrm{otype}_G(X_{I_A \times H})$, whence $\mathrm{type}_G(X_{I_A \times H}) = t_2$ by Lemma 2(3). $\blacksquare$

---

## 4. Main Theorems

### Theorem 1 (General Criterion for Directed 2-Cycles and 3-Cycles)
Let $A$ be a finite perfect group of even order possessing odd-order intersection subgroups $I_0, K_0 \in \mathcal{I}(A)$ such that:
1. $\mathrm{type}_A(X_{I_0}) = t_4$ in $\mathrm{DNG}(A)$,
2. $X_{K_0} \in \mathrm{opt}_A(X_{I_0})$ in $\mathrm{DNG}(A)$, and
3. $K_0$ is contained in no odd-order maximal subgroup of $A$.

Then for every odd prime $p$ and every integer $r \ge 3$, the simplified structure digraph of $\mathrm{DNG}(A \times \mathbb{Z}_p^r)$ contains the three distinct vertices
$$v_3 := \big(t_2,\; \{t_1, t_2\}\big), \qquad v_4 := \big(t_2,\; \{t_1, t_2, t_4\}\big), \qquad v_5 := \big(t_4,\; \{t_1, t_2, t_3, t_4\}\big),$$
together with the directed $2$-cycle $v_3 \to v_4 \to v_3$ and the directed $3$-cycle $v_3 \to v_4 \to v_5 \to v_3$.

**Proof.**
Put $B := \mathbb{Z}_p^r$ and $G := A \times B$. Fix a flag of $\mathbb{F}_p$-subspaces $\{0\} = H_0 < H_1 < \dots < H_{r - 1} < H_r = B$ with $\dim_{\mathbb{F}_p}(H_d) = d$, and choose $b_d \in H_d \setminus H_{d - 1}$ for each $1 \le d \le r$. Choose $g_0 \in A \setminus I_0$ witnessing $X_{K_0} \in \mathrm{opt}_A(X_{I_0})$, i.e., $\overline{I_0 \cup \{g_0\}}^A = K_0$. Since $r \ge 3$, we have $r - 3 \ge 0$, and we define five odd-order intersection subgroups in $\mathcal{I}(G)$:
$$U := I_0 \times H_{r - 3}, \qquad V := I_0 \times H_{r - 2}, \qquad W := K_0 \times H_{r - 2}, \qquad Z := I_0 \times H_{r - 1}, \qquad W' := K_0 \times H_{r - 1}.$$

We verify the four option edges in the structure digraph of $\mathrm{DNG}(G)$ using Lemma 1(2):
- $\overline{U \cup \{(1_A, b_{r - 2})\}}^G = I_0 \times \langle H_{r - 3}, b_{r - 2} \rangle = I_0 \times H_{r - 2} = V$, so $X_V \in \mathrm{opt}_G(X_U)$.
- $\overline{V \cup \{(g_0, 0_B)\}}^G = \overline{I_0 \cup \{g_0\}}^A \times H_{r - 2} = K_0 \times H_{r - 2} = W$, so $X_W \in \mathrm{opt}_G(X_V)$.
- $\overline{V \cup \{(1_A, b_{r - 1})\}}^G = I_0 \times \langle H_{r - 2}, b_{r - 1} \rangle = I_0 \times H_{r - 1} = Z$, so $X_Z \in \mathrm{opt}_G(X_V)$.
- $\overline{Z \cup \{(g_0, 0_B)\}}^G = \overline{I_0 \cup \{g_0\}}^A \times H_{r - 1} = K_0 \times H_{r - 1} = W'$, so $X_{W'} \in \mathrm{opt}_G(X_Z)$.

Next we determine $(\mathrm{type}_G, \mathrm{Otype}_G)$ for each of the five classes:
1. **$X_U$ ($\dim H_{r - 3} = r - 3 \le r - 2$):** By Lemma 3(2) and 3(4), $\mathrm{type}_G(X_U) = t_2$ and $t_1 \in \mathrm{otype}_G(X_U)$. By Lemma 1(2), every option $X_{J_A \times H'} \in \mathrm{opt}_G(X_U)$ satisfies $\dim(H') \le r - 2$: if $|J_A|$ is even then $\mathrm{type}_G(X_{J_A \times H'}) = t_1$, and if $|J_A|$ is odd then $\mathrm{type}_G(X_{J_A \times H'}) = t_2$ by Lemma 3(4). Hence $\{t_1\} \subseteq \mathrm{otype}_G(X_U) \subseteq \{t_1, t_2\}$, giving
   $$\big(\mathrm{type}_G(X_U),\; \mathrm{Otype}_G(X_U)\big) = \big(t_2,\; \{t_1, t_2\}\big) = v_3.$$
2. **$X_W$ and $X_{W'}$:** By Lemma 1(1), every maximal subgroup of $G$ has the form $A \times M_B$ (even order, as $|A|$ is even) or $M_A \times B$. If $W \subseteq M_A \times B$ or $W' \subseteq M_A \times B$, then $K_0 \subseteq M_A$, so $|M_A|$ is even by Hypothesis (3), and hence $|M_A \times B|$ is even. Thus neither $W$ nor $W'$ is contained in any odd-order maximal subgroup of $G$. By Lemma 2(4),
   $$\big(\mathrm{type}_G(X_W),\; \mathrm{Otype}_G(X_W)\big) = \big(\mathrm{type}_G(X_{W'}),\; \mathrm{Otype}_G(X_{W'})\big) = \big(t_2,\; \{t_1, t_2\}\big) = v_3.$$
3. **$X_Z$ ($\dim H_{r - 1} = r - 1$):** Since $\mathrm{type}_A(X_{I_0}) = t_4$, Lemma 3(2)–(3) yields $t_1 \in \mathrm{otype}_G(X_Z)$ and $\mathrm{type}_G(X_Z) = t_4$, whence $t_3 \in \mathrm{otype}_G(X_Z)$ by Lemma 2(3). Moreover, $X_{W'} \in \mathrm{opt}_G(X_Z)$ has $\mathrm{type}_G(X_{W'}) = t_2$, so $t_2 \in \mathrm{otype}_G(X_Z)$. Thus
   $$\big(\mathrm{type}_G(X_Z),\; \mathrm{Otype}_G(X_Z)\big) = \big(t_4,\; \{t_1, t_2, t_3, t_4\}\big) = v_5.$$
4. **$X_V$ ($\dim H_{r - 2} = r - 2$):** By Lemma 3(2) and 3(4), $\mathrm{type}_G(X_V) = t_2$, $t_1 \in \mathrm{otype}_G(X_V)$, and $t_3 \notin \mathrm{otype}_G(X_V)$. Since $X_Z \in \mathrm{opt}_G(X_V)$ has $\mathrm{type}_G(X_Z) = t_4$, we have $\{t_1, t_4\} \subseteq \mathrm{otype}_G(X_V) \subseteq \{t_1, t_2, t_4\}$ (in fact $X_W \in \mathrm{opt}_G(X_V)$ also contributes $t_2$), giving
   $$\big(\mathrm{type}_G(X_V),\; \mathrm{Otype}_G(X_V)\big) = \big(t_2,\; \{t_1, t_2, t_4\}\big) = v_4.$$

Passing to the simplified structure digraph identifies $X_U, X_W, X_{W'}$ to $v_3$, sends $X_V$ to $v_4$, and sends $X_Z$ to $v_5$. Because $v_3, v_4, v_5$ are pairwise distinct, the four edges $X_U \to X_V$, $X_V \to X_W$, $X_V \to X_Z$, $X_Z \to X_{W'}$ project to the directed edges $v_3 \to v_4$, $v_4 \to v_3$, $v_4 \to v_5$, and $v_5 \to v_3$, forming both the directed $2$-cycle $v_3 \to v_4 \to v_3$ and the directed $3$-cycle $v_3 \to v_4 \to v_5 \to v_3$. $\blacksquare$

---

### Theorem 2 (Explicit Instantiation with $A = \mathrm{PSL}(2, 11)$)
The group $A = \mathrm{PSL}(2, 11)$ of order $660$ satisfies all hypotheses of Theorem 1 with $I_0 = \{1_A\}$ and $K_0 = \langle g_3 \rangle \cong \mathbb{Z}_3$. Consequently, for every odd prime $p$ and every integer $r \ge 3$, the simplified structure digraph of $\mathrm{DNG}\!\left(\mathrm{PSL}(2, 11) \times \mathbb{Z}_p^r\right)$ contains directed $2$-cycles and $3$-cycles. In particular, this holds for $G = \mathrm{PSL}(2, 11) \times \mathbb{Z}_3^3$ of order $17{,}820$.

**Proof.**
Represent $A = \mathrm{PSL}(2, 11)$ as fractional linear transformations $x \mapsto \frac{ax + b}{cx + d}$ ($ad - bc = 1$ in $\mathbb{F}_{11}$) acting on $\mathbb{P}^1(\mathbb{F}_{11}) = \mathbb{F}_{11} \cup \{\infty\}$.
1. **Even order and perfectness:** $|A| = \frac{11(11^2 - 1)}{2} = 660$ is even, and $\mathrm{PSL}(2, 11)$ is a non-abelian simple group, hence $[A, A] = A$.
2. **Maximal subgroups of $A$:** By Dickson's classification of subgroups of $\mathrm{PSL}(2, q)$ (independently verified by exhaustive subgroup enumeration in [verify.py](verify.py)), the $89$ maximal subgroups of $A$ fall into four conjugacy classes:
   - $12$ conjugates of the Borel point-stabilizer $B_\infty \cong \mathbb{Z}_{11} \rtimes \mathbb{Z}_5$ (Frobenius group $F_{55}$ of **odd** order $55$),
   - $22$ subgroups isomorphic to $A_5$ (two conjugacy classes of size $11$, **even** order $60$),
   - $55$ conjugates of the dihedral group $D_{12}$ (**even** order $12$).
3. **Verification of $I_0 = \{1_A\}$:** Since $A$ is simple and nontrivial, $\Phi(A) = \{1_A\} \in \mathcal{I}(A)$ has odd order $1$. Clearly $I_0$ lies in the even maximal subgroups $A_5$ and $D_{12}$, so $t_1 \in \mathrm{otype}_A(X_{I_0})$ by Lemma 2(1). Let $g_{11} \in A$ be the translation $x \mapsto x + 1 \pmod{11}$ of order $11$. Because $11 \nmid 60$ and $11 \nmid 12$, $g_{11}$ lies in no $A_5$ or $D_{12}$ maximal subgroup; because $g_{11}$ fixes only $\infty \in \mathbb{P}^1(\mathbb{F}_{11})$, the unique maximal subgroup of $A$ containing $g_{11}$ is $B_\infty \cong F_{55}$. Hence $\overline{\{1_A, g_{11}\}}^A = B_\infty$. Since $|B_\infty| = 55$ is odd and $B_\infty$ is maximal, $\mathrm{type}_A(X_{B_\infty}) = t_3$, so $t_3 \in \mathrm{otype}_A(X_{I_0})$ and $\mathrm{type}_A(X_{I_0}) = t_4$ by Lemma 2(3).
4. **Verification of $K_0 = \langle g_3 \rangle$:** Let $g_3 \in A$ be the element $x \mapsto \frac{-1}{x + 1} \pmod{11}$ (represented by $\begin{pmatrix} 0 & -1 \\ 1 & 1 \end{pmatrix} \in \mathrm{SL}(2, 11)$, which has trace $1$ and therefore order $3$ in $\mathrm{PSL}(2, 11)$), and set $K_0 := \langle g_3 \rangle \cong \mathbb{Z}_3$.
   - Because $3 \nmid 55$, **$K_0$ is contained in no odd-order maximal subgroup of $A$**.
   - Every maximal subgroup of $A$ containing $K_0$ is therefore either $D_{12}$ or $A_5$. Since $11 \equiv 2 \pmod 3$, $A$ has a single conjugacy class of $55$ subgroups of order $3$, and $D_{12} := N_A(K_0)$ is the unique $D_{12}$ maximal subgroup containing $K_0$. Each of the $22$ copies of $A_5$ has $10$ subgroups of order $3$; by transitivity on the $55$ order-$3$ subgroups, exactly $11 \cdot 10 / 55 = 2$ copies of $A_5$ from *each* of the two $A_5$-conjugacy classes contain $K_0$ ($4$ copies of $A_5$ in total). Because $A_5$ contains no element of order $6$, any $A_5$ containing $K_0$ cannot contain $D_{12}$, and its intersection with $D_{12}$ is a proper subgroup of $D_{12}$ containing $K_0$; as $N_{A_5}(K_0) \cong S_3$ lies in $N_A(K_0) = D_{12}$, each of the four $A_5$'s meets $D_{12}$ in one of the two $S_3$-subgroups of $D_{12}$. Inside $\mathrm{PGL}(2, 11) \cong \mathrm{Aut}(A)$ (which contains $A$ as an index-$2$ normal subgroup), the normalizer $N_{\mathrm{PGL}(2, 11)}(K_0) \cong D_{24} = \langle r, s \mid r^{12} = s^2 = 1,\; srs = r^{-1} \rangle$ contains $D_{12} = A \cap N_{\mathrm{PGL}(2, 11)}(K_0) = \langle r^2, s \rangle$ as an index-$2$ normal subgroup, with $K_0 = \langle r^4 \rangle$. The two $S_3$-subgroups of $D_{12}$ are $S_3^{(1)} := \langle r^4, s \rangle$ and $S_3^{(2)} := \langle r^4, r^2 s \rangle$, which intersect precisely in $K_0$. Choosing $\tau := r \in N_{\mathrm{PGL}(2, 11)}(K_0) \setminus D_{12}$ gives $\tau s \tau^{-1} = r^2 s$ and $\tau r^4 \tau^{-1} = r^4$, so conjugation by $\tau$ normalizes both $A$ and $D_{12}$, fixes $K_0$, and swaps $S_3^{(1)} \leftrightarrow S_3^{(2)}$. Fixing any maximal subgroup $A_5^{(1)}$ of $A$ containing $K_0$ (relabelling so that $D_{12} \cap A_5^{(1)} = S_3^{(1)}$) and setting $A_5^{(2)} := \tau A_5^{(1)} \tau^{-1}$ yields a maximal subgroup of $A$ isomorphic to $A_5$ containing $K_0$ with $D_{12} \cap A_5^{(2)} = \tau(D_{12} \cap A_5^{(1)})\tau^{-1} = \tau S_3^{(1)} \tau^{-1} = S_3^{(2)}$, whence
     $$K_0 \subseteq \overline{\{1_A, g_3\}}^A \subseteq D_{12} \cap A_5^{(1)} \cap A_5^{(2)} = S_3^{(1)} \cap S_3^{(2)} = K_0,$$
     so $K_0 = \overline{\{1_A, g_3\}}^A \in \mathcal{I}(A)$ and $X_{K_0} \in \mathrm{opt}_A(X_{I_0})$.

All hypotheses of Theorem 1 hold, completing the proof. $\blacksquare$

---

## 5. Complete Simplified Structure Digraph of $\mathrm{DNG}(\mathrm{PSL}(2, 11) \times \mathbb{Z}_3^3)$

Direct computation on all $17{,}820$ elements, all $102$ maximal subgroups, all $15{,}483$ intersection subgroups, and all $495{,}023$ directed edges of the structure digraph of $\mathrm{DNG}(\mathrm{PSL}(2, 11) \times \mathbb{Z}_3^3)$ in [verify.py](verify.py) confirms the complete $6$-vertex simplified structure digraph (with $\mathrm{nim}(\mathrm{DNG}(G)) = 0$ since $X_{\Phi(G)} = X_{\{1_A\} \times \{0_B\}} \in v_3$ has type $t_2 = (1, 0, 1)$):

| Vertex | $(\mathrm{type}, \mathrm{Otype})$ | Class count | Out-neighbors (non-loop) |
|---|---|---:|---|
| $v_1$ | $(t_1,\; \{t_1\})$ | $11{,}731$ | $\emptyset$ |
| $v_2$ | $(t_3,\; \{t_3\})$ | $12$ | $\emptyset$ |
| $v_3$ | $(t_2,\; \{t_1, t_2\})$ | $1{,}619$ | $\{v_1,\; v_4\}$ |
| $v_4$ | $(t_2,\; \{t_1, t_2, t_4\})$ | $1{,}027$ | $\{v_1,\; v_3,\; v_5,\; v_6\}$ |
| $v_5$ | $(t_4,\; \{t_1, t_2, t_3, t_4\})$ | $14$ | $\{v_1,\; v_2,\; v_3,\; v_6\}$ |
| $v_6$ | $(t_4,\; \{t_1, t_3, t_4\})$ | $1{,}080$ | $\{v_1,\; v_2\}$ |

Total intersection subgroups: $11{,}731 + 12 + 1{,}619 + 1{,}027 + 14 + 1{,}080 = 15{,}483 = 553 \cdot 28 - 1$.
Directed cycles in the simplified structure digraph:
- **$2$-cycle:** $v_3 \to v_4 \to v_3$ (witnessed by $\{1_A\} \times \{0\} \to \{1_A\} \times \langle e_1 \rangle \to \langle g_3 \rangle \times \langle e_1 \rangle$).
- **$3$-cycle:** $v_3 \to v_4 \to v_5 \to v_3$ (witnessed by $\{1_A\} \times \{0\} \to \{1_A\} \times \langle e_1 \rangle \to \{1_A\} \times \langle e_1, e_2 \rangle \to \langle g_3 \rangle \times \langle e_1, e_2 \rangle$).

**Remark on the order threshold $511$:** By Hall's theorem, in any finite solvable group of even order possessing an odd-order maximal subgroup (which, as a maximal subgroup of a finite solvable group, has prime-power index — hence $2$-power index, since the subgroup has odd order and the ambient group has even order — and is therefore a Hall $2'$-subgroup), every odd-order subgroup lies in a conjugate of that odd maximal subgroup. Thus Hypothesis (3) of Theorem 1 requires a non-solvable factor $A$; among even-order non-solvable groups, $\mathrm{PSL}(2, 11)$ (order $660 > 511$) is the smallest having both an odd-order maximal subgroup ($F_{55}$) and an odd-order subgroup lying in no odd maximal subgroup ($\mathbb{Z}_3$), explaining why no such example occurred in Ernst and Sieben's search up to order $511$.

---

## 6. Mechanical Verification

Run the exact, zero-float, from-scratch verifier [verify.py](verify.py):

```bash
.venv/bin/python -B -W error -u targets/ernst-1407.0784-q1-simp-cycle/verify.py
```

It independently verifies: (i) AST-enforced absence of floating-point literals/constructors and `/` true division, (ii) explicit permutation construction and perfectness $[A, A] = A$ of $A = \mathrm{PSL}(2, 11)$ ($|A| = 660$), (iii) exhaustive enumeration of all $620$ subgroups and all $89$ maximal subgroups of $A$ and all $28$ subgroups ($13$ maximal) of $B = \mathbb{Z}_3^3$, (iv) direct $17{,}820$-bit maximal-subgroup and intersection-subgroup construction for $G = A \times B$ ($102$ maximal subgroups, $15{,}483$ intersection subgroups, $495{,}023$ structure-digraph edges), (v) exact bottom-up $\mathrm{type}$, $\mathrm{otype}$, $\mathrm{Otype}$ computation and cross-check against the Ernst–Sieben type table, (vi) exact identification of the $6$-vertex simplified structure digraph and both the directed $2$-cycle and $3$-cycle with explicit witnessing elements, and (vii) the next infinite-family instance $\mathrm{PSL}(2, 11) \times \mathbb{Z}_5^3$ via the exact Lemma 1 subspace-dimension quotient (rather than direct $82{,}500$-element enumeration).
