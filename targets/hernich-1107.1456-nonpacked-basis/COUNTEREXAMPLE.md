# Counterexample to Non-Packed Lemma 6.23 (Hernich, LMCS 2011)

All numbering references the published journal version: André Hernich, *"Answering Non-Monotonic Queries in Relational Data Exchange"*, *Logical Methods in Computer Science* **7(3:9)**, pp. 1–55 (2011), `arXiv:1107.1456`, `doi:10.2168/LMCS-7(3:9)2011`.

## Definitions Used (Verbatim from LMCS 7(3:9))

- **Legal mapping & valuations (Section 2, Definition 6.10):** A mapping $f : X \to Y$ is *legal* for an instance $I$ if $\operatorname{dom}(I) \subseteq X$ and $f(c) = c$ for all $c \in \operatorname{const}(I)$. For $C \subseteq \textit{Const}$:
  - $\operatorname{val}_C(T)$ is the set of all mappings $f : \operatorname{dom}(T) \to \operatorname{dom}(T) \cup C$ that are legal for $T$.
  - $\operatorname{min}_C(T)$ is the set of all instances $\hat{T}$ such that $\hat{T} = f(T)$ for some $f \in \operatorname{val}_C(T)$ and there is no $f' \in \operatorname{val}_C(T)$ with $f'(T) \subsetneq \hat{T}$.
- **Atom block (Definition 6.13):** Connected component of the graph whose vertices are the atoms of $T$, with an edge between distinct atoms $A, A' \in T$ iff there is a **null** occurring in both $A$ and $A'$. An atom block $B$ is *packed* (Definition 6.21) iff every two distinct atoms in $B$ share a null.
- **Block-local minimal representatives (Definition 6.17):** For an atom block $B$ of $T$, let $\overline{B} := T \setminus B$.
  - $\operatorname{val}_C(T, B)$ is the set of all $f \in \operatorname{val}_C(T)$ such that $f(\bot) = \bot$ for all $\bot \in \operatorname{nulls}(\overline{B})$, and all nulls occurring in $f(B) \setminus \overline{B}$ belong to $\operatorname{nulls}(B)$.
  - $\operatorname{minval}_C(T, B)$ is the set of all $f \in \operatorname{val}_C(T, B)$ such that there is no $f' \in \operatorname{val}_C(T, B)$ with $f'(T) \subsetneq f(T)$.
  - $\operatorname{min}_C(T, B) := \{ \operatorname{Core}(f(T)) \mid f \in \operatorname{minval}_C(T, B) \}$, where $\operatorname{Core}(I) \subseteq I$ is a core of $I$.
- **Atom isomorphism (Notation 6.20):** $A_1 \cong A_2$ iff $\{A_1\} \cong \{A_2\}$. In particular, if $A$ is a ground atom, then $A' \cong A$ iff $A' = A$.

## Theorem (Disproof of Non-Packed Lemma 6.23 & Corollary 6.24)

There exists a 17-atom instance $T$ over target schema $\tau = \{E, R\}$ (both binary) such that:
1. $T$ is a core, and $T \cong \operatorname{Core}(M, S)$ for a schema mapping $M$ of 3 constant-free LAV st-tgds and a 3-atom ground source instance $S$.
2. For **every** set $C \subseteq \textit{Const}$ (finite or infinite), there is an instance $T_0 \in \operatorname{min}_C(T)$ containing the ground atom $A := E(a, a)$ (and also $R(a, a)$).
3. For **every** set $C \subseteq \textit{Const}$, **every** atom block $B$ of $T$, and **every** instance $T_B \in \operatorname{min}_C(T, B)$, $T_B$ contains **no** atom isomorphic to $E(a, a)$ (and **no** atom isomorphic to $R(a, a)$).

Consequently, condition (3) of **Lemma 6.23** (and the forward direction of **Corollary 6.24**) fails without packedness, for every $C \subseteq \textit{Const}$.

## Construction

Let $a, b, c, d \in \textit{Const}$ be four pairwise distinct constants, and let $\bot_1, \bot'_1, \bot_2, \bot'_2 \in \textit{Null}$ be four pairwise distinct nulls. Define three pairwise disjoint sets of atoms over $\tau = \{E, R\}$:

$$
\begin{aligned}
B_1 &:= \{ E(\bot_1, a),\; E(\bot_1, b),\; E(\bot_1, c),\; E(\bot_1, d),\; R(\bot_1, \bot'_1),\; R(\bot_1, a),\; E(\bot'_1, c) \}, \\
B_2 &:= \{ E(\bot_2, a),\; E(\bot_2, b),\; E(\bot_2, c),\; E(\bot_2, d),\; R(\bot_2, \bot'_2),\; R(\bot_2, a),\; E(\bot'_2, d) \}, \\
T_{\mathrm{const}} &:= \{ R(a, b),\; E(b, c),\; E(b, d) \}.
\end{aligned}
$$

Set
$$
T := B_1 \cup B_2 \cup T_{\mathrm{const}} \qquad (|T| = 7 + 7 + 3 = 17).
$$

*(Intuition: starting from Hernich's Example 6.25, we add $E(\bot_1, d), E(\bot_2, c)$ so both blocks produce the same ground atoms from $\bot_i \mapsto a$, add $R(\bot_i, \bot'_i), R(\bot_i, a)$ to prevent collapsing $\bot'_i \mapsto b$ inside $T$ while permitting $g_1(\bot_1) = \bot_2, g_1(\bot'_1) = a$ and $g_2(\bot_2) = \bot_1, g_2(\bot'_2) = a$, and add $T_{\mathrm{const}}$ so that $T_0 = f_0(T)$ stays minimal without forcing $E(a, a)$ or $R(a, a)$.)*

## Complete Proof

### Claim 1: $T$ is a core.

Let $h : \operatorname{dom}(T) \to \operatorname{dom}(T)$ be any homomorphism from $T$ to $T$. Since $h$ is legal for $T$, $h$ fixes $a, b, c, d$.

The $R$-atoms of $T$ are precisely
$$
R(\bot_1, \bot'_1),\; R(\bot_1, a),\; R(\bot_2, \bot'_2),\; R(\bot_2, a),\; R(a, b).
$$
Only $R(\bot_1, a)$ and $R(\bot_2, a)$ have second argument $a$. Since $R(\bot_1, a) \in T$ and $h(a) = a$, we have $R(h(\bot_1), a) \in T$, so $h(\bot_1) \in \{\bot_1, \bot_2\}$.

Now $R(\bot_1, \bot'_1) \in T$ implies $R(h(\bot_1), h(\bot'_1)) \in T$:
- If $h(\bot_1) = \bot_2$, then $h(\bot'_1) \in \{\bot'_2, a\}$, forcing $E(h(\bot'_1), c) \in \{E(\bot'_2, c), E(a, c)\}$. Neither atom belongs to $T$ (since $E(\bot'_1, c) \in T$ and $h(c) = c$, contradiction).
- Therefore $h(\bot_1) = \bot_1$, which forces $h(\bot'_1) \in \{\bot'_1, a\}$. Since $E(\bot'_1, c) \in T$ and $E(a, c) \notin T$, we must have $h(\bot'_1) = \bot'_1$.

By the exact symmetric argument on $R(\bot_2, a), R(\bot_2, \bot'_2), E(\bot'_2, d)$ — noting that $E(\bot'_1, d) \notin T$ and $E(a, d) \notin T$ — we obtain $h(\bot_2) = \bot_2$ and $h(\bot'_2) = \bot'_2$. Thus $h = \operatorname{id}$, so $T$ has no homomorphism to a proper subinstance; $T$ is a core. $\square$

### Claim 2: The atom blocks of $T$.

The nulls of $T$ are partitioned into $\operatorname{nulls}(B_1) = \{\bot_1, \bot'_1\}$ and $\operatorname{nulls}(B_2) = \{\bot_2, \bot'_2\}$, and $T_{\mathrm{const}}$ contains no nulls.
- In $B_1$, the six atoms containing $\bot_1$ form a clique in the Gaifman graph, and $E(\bot'_1, c)$ is adjacent to $R(\bot_1, \bot'_1)$ via $\bot'_1$. Hence $B_1$ is a single atom block. It is **not packed** because $E(\bot_1, a)$ and $E(\bot'_1, c)$ share no null.
- Symmetrically, $B_2$ is a single atom block, and is **not packed** because $E(\bot_2, a)$ and $E(\bot'_2, d)$ share no null.
- Each of the three ground atoms in $T_{\mathrm{const}}$ is isolated in the Gaifman graph, giving three singleton atom blocks $\{R(a, b)\}$, $\{E(b, c)\}$, and $\{E(b, d)\}$.

Thus $T$ has exactly 5 atom blocks: $B_1$, $B_2$, $\{R(a, b)\}$, $\{E(b, c)\}$, and $\{E(b, d)\}$. $\square$

### Claim 3: $T_0 \in \operatorname{min}_C(T)$ for every $C \subseteq \textit{Const}$.

Let $C \subseteq \textit{Const}$ be arbitrary. Define $f_0 \in \operatorname{val}_C(T)$ by
$$
f_0(\bot_1) = f_0(\bot_2) = a, \qquad f_0(\bot'_1) = f_0(\bot'_2) = b,
$$
and $f_0(u) = u$ for $u \in \{a, b, c, d\}$. Its image is the 8-atom ground instance
$$
T_0 := f_0(T) = \{ E(a, a),\; E(a, b),\; E(a, c),\; E(a, d),\; E(b, c),\; E(b, d),\; R(a, a),\; R(a, b) \}.
$$
Let $f' \in \operatorname{val}_C(T)$ satisfy $f'(T) \subseteq T_0$. Since $f'$ fixes constants, $T_{\mathrm{const}} = \{R(a, b), E(b, c), E(b, d)\} \subseteq f'(T)$. Moreover, $R(\bot_1, a) \in T$ implies $R(f'(\bot_1), a) \in T_0$. The only $R$-atom in $T_0$ with second argument $a$ is $R(a, a)$, so $f'(\bot_1) = a$. Applying $f'$ to $\{E(\bot_1, a), E(\bot_1, b), E(\bot_1, c), E(\bot_1, d), R(\bot_1, a)\} \subseteq B_1$ gives
$$
\{ E(a, a),\; E(a, b),\; E(a, c),\; E(a, d),\; R(a, a) \} \subseteq f'(T).
$$
Combined with $T_{\mathrm{const}} \subseteq f'(T)$, we obtain $T_0 \subseteq f'(T)$, hence $f'(T) = T_0$. Thus no $f' \in \operatorname{val}_C(T)$ yields a proper subinstance of $T_0$, proving $T_0 \in \operatorname{min}_C(T)$. Notice $E(a, a) \in T_0$ and $R(a, a) \in T_0$. $\square$

### Claim 4: No $T_B \in \operatorname{min}_C(T, B)$ contains an atom isomorphic to $E(a, a)$ or $R(a, a)$.

Let $C \subseteq \textit{Const}$ be arbitrary, let $B$ be any of the 5 atom blocks of $T$, and let $T_B \in \operatorname{min}_C(T, B)$. By Definition 6.17(3), $T_B = \operatorname{Core}(f(T)) \subseteq f(T)$ for some $f \in \operatorname{minval}_C(T, B)$. Since $A = E(a, a)$ (resp. $R(a, a)$) is ground, $A' \cong A$ iff $A' = A$ (Notation 6.20). Thus it suffices to show that neither $E(a, a)$ nor $R(a, a)$ belongs to $f(T)$ for any $f \in \operatorname{minval}_C(T, B)$.

1. **Case $B = B_1$:** Let $\overline{B}_1 = T \setminus B_1 = B_2 \cup T_{\mathrm{const}}$. Neither $E(a, a)$ nor $R(a, a)$ lies in $\overline{B}_1$. Suppose $f \in \operatorname{val}_C(T, B_1)$ satisfies $E(a, a) \in f(T)$ or $R(a, a) \in f(T)$. Then that atom lies in $f(B_1)$. Inspecting all 7 atoms of $B_1$ (remembering $f$ fixes $a, b, c, d$):
   - The only atom in $B_1$ that can map to $E(a, a)$ is $E(\bot_1, a)$ (the others are $E(\bot_1, b), E(\bot_1, c), E(\bot_1, d), E(\bot'_1, c)$ whose second argument is fixed to $b, c$, or $d$, or are $R$-atoms), forcing $f(\bot_1) = a$.
   - The only atoms in $B_1$ that can map to $R(a, a)$ are $R(\bot_1, a)$ and $R(\bot_1, \bot'_1)$, both forcing $f(\bot_1) = a$.

   Hence in either case $f(\bot_1) = a$. Then $E(\bot_1, c) \in B_1$ forces $E(a, c) \in f(B_1)$, so
   $$
   \overline{B}_1 \cup \{E(a, c), A\} \subseteq f(T) \qquad \text{for } A \in \{E(a, a), R(a, a)\} \cap f(T).
   $$
   Now define $g_1 : \operatorname{dom}(T) \to \operatorname{dom}(T) \cup C$ by
   $$
   g_1(\bot_1) = \bot_2, \qquad g_1(\bot'_1) = a, \qquad g_1(\bot_2) = \bot_2, \qquad g_1(\bot'_2) = \bot'_2,
   $$
   and $g_1(u) = u$ for $u \in \{a, b, c, d\}$. Clearly $g_1 \in \operatorname{val}_C(T)$ and $g_1$ fixes $\operatorname{nulls}(\overline{B}_1) = \{\bot_2, \bot'_2\}$. Moreover,
   $$
   g_1(B_1) = \{ E(\bot_2, a),\; E(\bot_2, b),\; E(\bot_2, c),\; E(\bot_2, d),\; R(\bot_2, a),\; E(a, c) \}.
   $$
   Every atom in $g_1(B_1)$ except $E(a, c)$ belongs to $B_2 \subseteq \overline{B}_1$, so $g_1(B_1) \setminus \overline{B}_1 = \{E(a, c)\}$ contains **no nulls** (hence all nulls in $g_1(B_1) \setminus \overline{B}_1$ belong to $\operatorname{nulls}(B_1)$). Therefore $g_1 \in \operatorname{val}_C(T, B_1)$. Yet
   $$
   g_1(T) = \overline{B}_1 \cup \{E(a, c)\} \subsetneq \overline{B}_1 \cup \{E(a, c), A\} \subseteq f(T),
   $$
   since $A \in \{E(a, a), R(a, a)\}$ is neither $E(a, c)$ nor in $\overline{B}_1$. Hence $f \notin \operatorname{minval}_C(T, B_1)$.

2. **Case $B = B_2$:** Symmetrically, let $\overline{B}_2 = B_1 \cup T_{\mathrm{const}}$. If $f \in \operatorname{val}_C(T, B_2)$ has $A \in f(T)$ for $A \in \{E(a, a), R(a, a)\}$, then $f(\bot_2) = a$, so $E(a, d) = f(E(\bot_2, d)) \in f(B_2)$ and $\overline{B}_2 \cup \{E(a, d), A\} \subseteq f(T)$. Define $g_2 \in \operatorname{val}_C(T)$ by $g_2(\bot_2) = \bot_1$, $g_2(\bot'_2) = a$, $g_2(\bot_1) = \bot_1$, $g_2(\bot'_1) = \bot'_1$, and identity on $\{a, b, c, d\}$. Then $g_2(B_2) \setminus \overline{B}_2 = \{E(a, d)\}$ has no nulls, so $g_2 \in \operatorname{val}_C(T, B_2)$ and $g_2(T) = \overline{B}_2 \cup \{E(a, d)\} \subsetneq f(T)$. Hence $f \notin \operatorname{minval}_C(T, B_2)$.

3. **Case $B \in \{\{R(a, b)\}, \{E(b, c)\}, \{E(b, d)\}\}$:** Here $\operatorname{nulls}(\overline{B}) = \{\bot_1, \bot'_1, \bot_2, \bot'_2\} = \operatorname{nulls}(T)$, so the only mapping in $\operatorname{val}_C(T, B)$ is $f = \operatorname{id}$, giving $f(T) = T$. Neither $E(a, a)$ nor $R(a, a)$ is in $T$.

Therefore, no $T_B \in \bigcup_B \operatorname{min}_C(T, B)$ contains any atom isomorphic to $E(a, a)$ or $R(a, a)$. $\square$

### Claim 5: Realizability as $\operatorname{Core}(M, S)$ and Failure of Algorithm 6.31

Let $\sigma = \{P_1, P_2, P_0\}$ (three 4-ary source relations) and $\tau = \{E, R\}$. Define the schema mapping $M = (\sigma, \tau, \Sigma)$ where $\Sigma$ consists of three **constant-free (0-generic) LAV st-tgds** (no egds, no target tgds):
$$
\begin{aligned}
\forall x_a x_b x_c x_d\;\Big(P_1(x_a,x_b,x_c,x_d) &\to \exists z z'\;\big(E(z,x_a)\land E(z,x_b)\land E(z,x_c)\land E(z,x_d)\land R(z,z')\land R(z,x_a)\land E(z',x_c)\big)\Big), \\
\forall x_a x_b x_c x_d\;\Big(P_2(x_a,x_b,x_c,x_d) &\to \exists z z'\;\big(E(z,x_a)\land E(z,x_b)\land E(z,x_c)\land E(z,x_d)\land R(z,z')\land R(z,x_a)\land E(z',x_d)\big)\Big), \\
\forall x_a x_b x_c x_d\;\Big(P_0(x_a,x_b,x_c,x_d) &\to \big(R(x_a,x_b)\land E(x_b,x_c)\land E(x_b,x_d)\big)\Big).
\end{aligned}
$$
For the ground source instance $S = \{P_1(a, b, c, d), P_2(a, b, c, d), P_0(a, b, c, d)\}$, the canonical chase produces $T$ directly (each st-tgd fires once, creating fresh nulls $\bot_1, \bot'_1$ and $\bot_2, \bot'_2$ for $P_1$ and $P_2$, and $T_{\mathrm{const}}$ for $P_0$). Hence $T$ is a universal solution for $S$ under $M$, and since $T$ is a core (Claim 1), $\operatorname{Core}(M, S) \cong T$.

Now take the 0-generic universal query $q(x) := \forall y\,\neg E(x, x)$ (equivalently quantifier-free $\neg E(x, x)$ on nonempty instances) and tuple $\bar{t} = (a)$. Then $\neg q(a) \equiv \exists y\, E(a, a)$, with $C = \{a\}$ (Section 6.3.3).
- **True answer:** By Claim 3, $T_0 \in \operatorname{min}_{\{a\}}(T)$ is a ground (hence minimal in $\operatorname{poss}(T)$) instance containing $E(a, a)$, so $\mathcal{T} = \{T_0\}$ satisfies $\bigcup \mathcal{T} \models \exists y\, E(a, a)$. Thus $a \notin \operatorname{cert}_{\mathrm{GCWA}^*}(q, M, S)$ (Section 6.3.1).
- **Algorithm 6.31 output:** In Step 2 (eq. 6.20, p. 43; Algorithm 6.31, p. 46), $k = 1$ with $R_1(\bar{x}_1) = E(a, a)$ (constant tuple). Since $\rho_1$ fixes constants and maps nulls to nulls (p. 42; Algorithm 6.31 Step 1, p. 46), $E(a, a) \in \rho_1(T'_0)$ iff $E(a, a) \in T'_0$. By Claim 4, no $T'_0 \in \operatorname{min}_{\{a\}}(T, B)$ contains $E(a, a)$, so $\mathcal{X}_1 = \emptyset$ and Algorithm 6.31 outputs `"no"` (wrongly causing the Section 6.3.3 procedure to accept $a \in \operatorname{cert}_{\mathrm{GCWA}^*}(q, M, S)$).

## Remarks

- **Contrast with Hernich's Example 6.25:** In Example 6.25 ($B_1 = \{E(\bot_1,a), E(\bot_1,b), E(\bot_1,\bot'_1), E(\bot'_1,c)\}$, $B_2 = \{E(\bot_2,a), E(\bot_2,b), E(\bot_2,\bot'_2), E(c,\bot'_2)\}$), our script confirms that $E(a, a)$ *does* occur in 2 instances of $\operatorname{min}_\emptyset(T, B_1)$ and 3 instances of $\operatorname{min}_\emptyset(T, B_2)$, so Example 6.25 only broke Hernich's proof, not Lemma 6.23 itself.
- **Minimality remark:** $T$ is inclusion-minimal **for the fixed witness $f_0$** ($\bot_1, \bot_2 \mapsto a$, $\bot'_1, \bot'_2 \mapsto b$), as checked in `verify.py`; however, $T$ is **not** inclusion-minimal over all witnesses — dropping all 3 atoms of $T_{\mathrm{const}}$ yields a smaller **14-atom** core counterexample $T' = B_1 \cup B_2$ with constant witness $f'_0 \equiv a$ ($T'_0 = \{E(a,a), E(a,b), E(a,c), E(a,d), R(a,a)\}$), also verified in `verify.py` for $C \in \{\emptyset, \{a\}, \{e\}\}$.
- **Scope note:** This refutes Lemma 6.23, Corollary 6.24, the direct extension of Algorithm 6.31, and the specific proof strategy conjectured in Section 7 of *LMCS* 7(3:9). It does **not** settle whether $\mathrm{Eval}_{\mathrm{GCWA}^*}(M, q) \in \mathrm{PTIME}$ for general st-tgds and universal queries $q$ via an alternative algorithm.
