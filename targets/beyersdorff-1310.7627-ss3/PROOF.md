# Proof of Conjecture `con:ss3`: $\mathrm{ss}(F) = 3 \implies \mathrm{rs}(F) = 3$

- **Target:** Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (2014-02-17), §3.2, Conjecture `con:ss3` (L2239–2246).
- **Result:** **TRUE.** For every unsatisfiable clause-set $F \in \mathcal{USAT}$,
  $$\mathrm{ss}(F) = 3 \implies \mathrm{rs}(F) = 3$$
  (and hence, together with `lem:relssrs` and `lem:resspspc`, $\mathrm{ss}(F) \le 3 \iff \mathrm{rs}(F) \le 3$ for all $F \in \mathcal{USAT}$).

*(Note: Conjecture `con:ss3` is completely self-contained and proved below with zero external theorems beyond the definitions in §3.1–3.2 of `1310.7627v2`. In particular, item 3 — that $\mathrm{ss}(F) = 3$ implies $\mathrm{whd}(F) = 2$ — follows separately from `con:improvesslb`, $\mathrm{whd}(F) + 1 \le \mathrm{ss}(F)$, settled in `targets/beyersdorff-1310.7627-semspace-whardness`, and is not needed here. The proof uses pure resolution with no weakening rule.)*

---

## 1. Conventions

Following `def:spaceres` (L2081–2092) and `def:spaceresprop` (and the equivalent Black-Pebbling formulation in L2215) of `arXiv:1310.7627v2`:
- A **clause** is a finite complement-free set of literals (we write $\bot := \emptyset$ and $\mathrm{res}_x(C, D) := (C \setminus \{x\}) \cup (D \setminus \{\bar x\})$ whenever $C \cap \bar D = \{x\}$).
- A **resolution $k$-sequence** for $F$ is a sequence $G_1, \dots, G_q$ of clause-sets with $G_1 = \emptyset$, $|G_i| \le k$ for all $i \in [q]$, and for each $i \ge 2$ either:
  - **(download)** $G_i = G_{i-1} \cup \{C\}$ for some $C \in F$, or
  - **(resolution/erasure)** $G_i \subseteq G_{i-1} \cup \{R\}$, where either no new clause is added ($G_i \subseteq G_{i-1}$) or $R = \mathrm{res}_x(C, D)$ for two clauses $C, D \in G_{i-1}$.
  *(Notice this matches L2215 verbatim: pebbles on the predecessors $C, D$ may be kept or deleted simultaneously with adding $R$.)*
  It is **complete** if $\bot \in G_q$.
- A **semantic $k$-sequence** replaces the resolution/erasure rule by $G_{i-1} \models G_i$ (meaning $G_{i-1} \models C$ for every $C \in G_i$); it is complete if $\bot \in F_p$ (equivalently $F_p \in \mathcal{USAT}$, by appending one inference step $F_{p+1} = \{\bot\}$).
- A clause-set $G$ **subsumes** a clause-set $H$ (written $G \sqsubseteq H$) if for every $C \in H$ there exists $C' \in G$ with $C' \subseteq C$. Note that $G \sqsubseteq H$ implies $G \models H$, and $G \sqsubseteq H$ with $\bot \in H$ implies $\bot \in G$.

---

## 2. Lemma 1: Prime Implicates of at Most $3$ Clauses

Let $G$ be a set of at most $3$ (non-tautological) clauses, and let $D \in \mathrm{prc}_0(G)$ be a prime implicate of $G$ (i.e., $G \models D$ and no proper subset $D' \subsetneq D$ satisfies $G \models D'$). Then $D$ has one of three forms:
- **Type 1:** $D = C_i$ for some $C_i \in G$.
- **Type 2:** $D = \mathrm{res}_x(C_i, C_j)$ for two distinct clauses $C_i, C_j \in G$ clashing uniquely on $x$.
- **Type 3a:** $|G| = 3$, and (writing $G = \{C_1, C_2, C_3\}$ with suitable ordering) there exist distinct variables $x, y$ (with literals of those variables) such that:
  1. $x \in C_1$, $\bar x \in C_2$, $\bar x \in C_3$, $y \in C_2$, $\bar y \in C_3$;
  2. $y, \bar y \notin C_1$;
  3. $C_1, C_2$ clash uniquely on $x$; $C_1, C_3$ clash uniquely on $x$; and $C_2, C_3$ clash uniquely on $y$;
  4. $D = (C_1 \setminus \{x\}) \cup (C_2 \setminus \{\bar x, y\}) \cup (C_3 \setminus \{\bar x, \bar y\})$, and
     $$D = \mathrm{res}_x\bigl(C_1,\; \mathrm{res}_y(C_2, C_3)\bigr) = \mathrm{res}_y\bigl(\mathrm{res}_x(C_1, C_2),\; \mathrm{res}_x(C_1, C_3)\bigr).$$
- **Type 3b:** $|G| = 3$, and (writing $G = \{C_1, C_2, C_3\}$ with suitable ordering) there exist distinct variables $x, y$ such that:
  1. $x \in C_1$, $y \in C_2$, $\bar x, \bar y \in C_3$;
  2. $y, \bar y \notin C_1$ and $x, \bar x \notin C_2$;
  3. $C_1, C_2$ do not clash; $C_1, C_3$ clash uniquely on $x$; and $C_2, C_3$ clash uniquely on $y$;
  4. $D = (C_1 \setminus \{x\}) \cup (C_2 \setminus \{y\}) \cup (C_3 \setminus \{\bar x, \bar y\})$, and
     $$D = \mathrm{res}_x\bigl(C_1,\; \mathrm{res}_y(C_2, C_3)\bigr) = \mathrm{res}_y\bigl(C_2,\; \mathrm{res}_x(C_1, C_3)\bigr).$$

Furthermore, **at most one** prime implicate of $G$ is of Type 3 (3a or 3b combined).

*Proof.* Since $G \models D$, the restriction $\varphi_D * G$ (setting every literal of $D$ to $0$) is unsatisfiable. Choose an inclusion-minimal subset $S \subseteq G$ such that $M := \varphi_D * S$ is unsatisfiable, and among all such $S$, take one of minimum size $|S| \in \{1, 2, 3\}$. Since removing any clause of $S$ leaves a satisfiable restriction, all clauses $C' = C \setminus D$ ($C \in S$) are distinct and form a minimally unsatisfiable clause-set $M \in \mathcal{MU}$ of size $|S|$:

- **$|S| = 1$ ($S = \{C_i\}$):** Then $C_i \setminus D = \bot$, so $C_i \subseteq D$. As $G \models C_i$ and $D \in \mathrm{prc}_0(G)$, $D = C_i$ (Type 1).
- **$|S| = 2$ ($S = \{C_i, C_j\}$):** Since $M = \{C'_i, C'_j\} \in \mathcal{MU}$ has size $2$, neither clause is $\bot$ ($|C'_i|, |C'_j| \ge 1$), and a union bound over assignments on $\mathrm{var}(M)$ gives $2^{-|C'_i|} + 2^{-|C'_j|} \ge 1$, forcing $|C'_i| = |C'_j| = 1$. Since $M$ is unsatisfiable, $M = \{\{x\}, \{\bar x\}\}$ for some literal $x$ (say $x \in C_i, \bar x \in C_j$). Then $E := (C_i \setminus \{x\}) \cup (C_j \setminus \{\bar x\}) \subseteq D$. As $D$ is non-tautological, $E$ is non-tautological, so $C_i$ and $C_j$ clash uniquely on $x$ and $E = \mathrm{res}_x(C_i, C_j)$. Since $G \models E \subseteq D$ and $D \in \mathrm{prc}_0(G)$, $D = E$ (Type 2).
- **$|S| = 3$ ($S = G = \{C_1, C_2, C_3\}$):** Here $M = \{C'_1, C'_2, C'_3\} \in \mathcal{MU}$ has size $3$.
  - No clause of $M$ is $\bot$ (else a size-$1$ subset is UNSAT), so $|C'_i| \ge 1$ for all $i \in \{1, 2, 3\}$.
  - Each clause $C'_i$ falsifies a $2^{-|C'_i|}$ fraction of all total assignments over $\mathrm{var}(M)$. Since $M$ is unsatisfiable, a union bound gives $\sum_{i=1}^3 2^{-|C'_i|} \ge 1$. As $3 \cdot \frac{1}{4} = \frac{3}{4} < 1$, some clause has length $1$; relabeling, say $C'_1 = \{x\}$.
  - Setting $x = 1$ satisfies $C'_1$ and leaves $\langle x \mapsto 1 \rangle * \{C'_2, C'_3\}$ unsatisfiable. Since $M \in \mathcal{MU}$, we have $x \notin C'_2 \cup C'_3$ (else $C'_1 \subsetneq C'_i$), and at least one of $C'_2, C'_3$ contains $\bar x$ (else $x$ is pure in $M$).
    - *Case A ($\bar x \in C'_2$ and $\bar x \in C'_3$):* Then $\{C'_2 \setminus \{\bar x\}, C'_3 \setminus \{\bar x\}\}$ is an unsatisfiable $2$-clause-set without $\bot$ (else $\{C'_1, C'_i\}$ is UNSAT), hence $\{\{y\}, \{\bar y\}\}$ for some literal $y$ with $\mathrm{var}(y) \neq \mathrm{var}(x)$. Thus $M = \{\{x\}, \{\bar x, y\}, \{\bar x, \bar y\}\}$, yielding **Type 3a**: $E := (C_1 \setminus \{x\}) \cup (C_2 \setminus \{\bar x, y\}) \cup (C_3 \setminus \{\bar x, \bar y\}) \subseteq D$, and $G \models E$ gives $D = E$ (non-tautological). Since $y \in C'_2 = C_2 \setminus D$ and $\bar y \in C'_3 = C_3 \setminus D$, we have $y, \bar y \notin D$; and since $C'_1 = C_1 \setminus D = \{x\}$, we have $y, \bar y \notin C_1$. Together with non-tautology of $E$, this yields (3) and hence existence and equality of the resolvents in (4): $R_{23} := \mathrm{res}_y(C_2, C_3)$, $R_{12} := \mathrm{res}_x(C_1, C_2)$, $R_{13} := \mathrm{res}_x(C_1, C_3)$, and $D = \mathrm{res}_x(C_1, R_{23}) = \mathrm{res}_y(R_{12}, R_{13})$.
    - *Case B (WLOG $\bar x \notin C'_2$ and $\bar x \in C'_3$):* Then $\{C'_2, C'_3 \setminus \{\bar x\}\}$ is an unsatisfiable $2$-clause-set without $\bot$, hence $\{\{y\}, \{\bar y\}\}$ for some literal $y$ with $\mathrm{var}(y) \neq \mathrm{var}(x)$. Thus $M = \{\{x\}, \{y\}, \{\bar x, \bar y\}\}$, yielding **Type 3b**: $E := (C_1 \setminus \{x\}) \cup (C_2 \setminus \{y\}) \cup (C_3 \setminus \{\bar x, \bar y\}) \subseteq D$, and $G \models E$ gives $D = E$ (non-tautological). Since $x \in C'_1 = C_1 \setminus D$ and $y \in C'_2 = C_2 \setminus D$, neither $x, \bar x, y, \bar y$ belongs to $D$ (since $D$ is non-tautological and $\varphi_D$ leaves $x, y$ unassigned); as $C_1 \setminus D = \{x\}$ and $C_2 \setminus D = \{y\}$, we get $y, \bar y \notin C_1$ and $x, \bar x \notin C_2$. Non-tautology of $E$ then yields (3) and (4): $R_{23} := \mathrm{res}_y(C_2, C_3)$, $R_{13} := \mathrm{res}_x(C_1, C_3)$, and $D = \mathrm{res}_x(C_1, R_{23}) = \mathrm{res}_y(C_2, R_{13})$.

  **Uniqueness of Type 3 (3a or 3b):** Suppose $D_1, D_2 \in \mathrm{prc}_0(G)$ are both of Type 3.
  - *Both Type 3a:* Say $D_1$ has $(C_1; x, y)$ and $D_2$ has $(C_j; u, w)$. If $j = 1$, then $u \in C_1, \bar u \in C_2$ forces $u = x$ (by unique clash of $C_1, C_2$), and $w \in C_2 \setminus \{\bar x\}, \bar w \in C_3 \setminus \{\bar x\}$ forces $\mathrm{var}(w) = \mathrm{var}(y)$ (by unique clash of $C_2, C_3$), so $D_2 = D_1$. If $j = 2$ (symm. $j = 3$), then $u \in C_2, \bar u \in C_1, C_3$ forces $u = \bar x$, giving $x \in C_3$, contradicting $\bar x \in C_3$.
  - *One Type 3a, one Type 3b:* Impossible, since in Type 3a all three pairs of clauses clash, whereas in Type 3b one pair ($C_1, C_2$) does not clash.
  - *Both Type 3b:* Say $D_1$ has non-clashing pair $(C_1, C_2)$ and literals $(x, y)$, and $D_2$ has non-clashing pair $(C_a, C_b)$ and literals $(u, w)$. Since $(C_1, C_3)$ and $(C_2, C_3)$ both clash, we must have $\{a, b\} = \{1, 2\}$. Then unique clashes on $(C_1, C_3)$ and $(C_2, C_3)$ force $u = x$ and $w = y$, so $D_2 = D_1$. $\blacksquare$

---

## 3. Lemma 2: Simulating One Contraction Step in Resolution Space $3$

Let $G$ be a set of at most $3$ non-tautological clauses, and let $H$ be any set of at most $2$ clauses such that $G \models H$. Then starting from memory $G$, there is a pure resolution $3$-sequence ending at a clause-set $G'$ with $|G'| \le |H| \le 2$ and $G' \sqsubseteq H$.

*Proof.* For each $C \in H$, since $G \models C$, choose a prime implicate $D_C \in \mathrm{prc}_0(G)$ with $D_C \subseteq C$. Let $F' := \{D_C : C \in H\}$; then $|F'| \le |H| \le 2$ and $F' \sqsubseteq H$. Since $\sqsubseteq$ is transitive, it suffices to reach $G' = F'$ (or $G' = \{\bot\}$ if $\bot \in F'$, since $\bot$ subsumes all of $F'$), giving $|G'| \le |F'| \le |H| \le 2$ and $G' \sqsubseteq F' \sqsubseteq H$, from $G$ in resolution space $3$.

- **Case $|F'| = 0$:** Erase all clauses in one step: $G \to \emptyset$.
- **Case $|F'| = 1$ ($F' = \{D\}$):** Apply Lemma 1 to $D$:
  - Type 1 ($D = C_i \in G$): $G \to \{C_i\}$.
  - Type 2 ($D = \mathrm{res}_x(C_i, C_j)$): $G \to \{D\}$.
  - Type 3a or 3b ($D = \mathrm{res}_x(C_1, R_{23})$): $G = \{C_1, C_2, C_3\} \to \{C_1, R_{23}\} \to \{D\}$ (sizes $3, 2, 1$).
- **Case $|F'| = 2$ ($F' = \{D_1, D_2\}$, $D_1 \neq D_2$):** Then $|G| \in \{2, 3\}$ (if $|G| \le 1$, then $G$ has at most $1$ prime implicate).
  - **Subcase $|G| = 2$ ($G = \{C_1, C_2\}$):** By Lemma 1, every prime implicate of $G$ is Type 1 or Type 2; since $\{C_1, C_2\}$ has at most one resolvent $R$, either $F' = \{C_1, C_2\}$ (stay at $G$) or WLOG $F' = \{C_1, R\}$ (one step: $\{C_1, C_2\} \to \{C_1, R\}$).
  - **Subcase $|G| = 3$ ($G = \{C_1, C_2, C_3\}$):** By Lemma 1, at most one of $D_1, D_2$ is of Type 3 (3a or 3b). Checking all remaining unordered pairs of types (every intermediate set has size $\le 3$):
    1. **Type 1 + Type 1** ($D_1 = C_i, D_2 = C_j$): $\{C_1, C_2, C_3\} \to \{C_i, C_j\}$ (size $2$).
    2. **Type 1 + Type 2** (WLOG $D_1 = C_1$, $D_2 = \mathrm{res}(C_i, C_j)$): $\{C_1, C_2, C_3\} \to \{C_1, D_2\}$ (size $2$).
    3. **Type 1 + Type 3a** (WLOG $D_2$ has parameters $(C_1; x, y)$ and $D_1 = C_k$):
       - If $k = 1$: $\{C_1, C_2, C_3\} \to \{C_1, R_{23}\} \to \{C_1, D_2\}$ (sizes $3, 2, 2$).
       - If $k = 2$ (symm. $k = 3$): $\{C_1, C_2, C_3\} \to \{C_1, C_2, R_{13}\} \to \{C_2, R_{12}, R_{13}\} \to \{C_2, D_2\}$ (sizes $3, 3, 3, 2$, by Lemma 1(4)).
    4. **Type 1 + Type 3b** (WLOG $D_2$ has $(C_1, C_2, C_3; x, y)$ and $D_1 = C_k$):
       - If $k = 1$: $\{C_1, C_2, C_3\} \to \{C_1, R_{23}\} \to \{C_1, D_2\}$ (sizes $3, 2, 2$).
       - If $k = 2$: $\{C_1, C_2, C_3\} \to \{C_2, R_{13}\} \to \{C_2, D_2\}$ (sizes $3, 2, 2$).
       - If $k = 3$: $\{C_1, C_2, C_3\} \to \{C_1, C_3, R_{23}\} \to \{C_3, D_2\}$ (sizes $3, 3, 2$).
    5. **Type 2 + Type 2** ($D_1 = \mathrm{res}(C_i, C_j)$, $D_2 = \mathrm{res}(C_a, C_b)$): Since any two clauses have at most one unique-clash resolvent and $D_1 \neq D_2$, $\{i, j\} \neq \{a, b\}$, so WLOG $\{i, j\} = \{1, 2\}$ and $\{a, b\} = \{1, 3\}$:
       $$\{C_1, C_2, C_3\} \to \{C_1, C_3, D_1\} \to \{D_1, D_2\}$$
       (sizes $3, 3, 2$).
    6. **Type 2 + Type 3a** (WLOG $D_2$ has $(C_1; x, y)$ and $D_1 = \mathrm{res}(C_i, C_j)$):
       - If $\{i, j\} = \{2, 3\}$: by Lemma 1(3), $D_1 = R_{23}$, and by Lemma 1(4), $D_2 = \mathrm{res}_x(C_1, D_1)$: $\{C_1, C_2, C_3\} \to \{C_1, D_1\} \to \{D_1, D_2\}$ (sizes $3, 2, 2$).
       - If $\{i, j\} = \{1, 2\}$ (symm. $\{1, 3\}$): by Lemma 1(3), $D_1 = R_{12}$, and by Lemma 1(4), $D_2 = \mathrm{res}_y(D_1, R_{13})$: $\{C_1, C_2, C_3\} \to \{C_1, C_3, D_1\} \to \{D_1, R_{13}\} \to \{D_1, D_2\}$ (sizes $3, 3, 2, 2$).
    7. **Type 2 + Type 3b** (WLOG $D_2$ has $(C_1, C_2, C_3; x, y)$ and $D_1 = \mathrm{res}(C_i, C_j)$): By Lemma 1(3), $(C_1, C_2)$ does not clash, so $\{i, j\} = \{2, 3\}$ (giving $D_1 = R_{23}$ and $D_2 = \mathrm{res}_x(C_1, D_1)$: $\{C_1, C_2, C_3\} \to \{C_1, D_1\} \to \{D_1, D_2\}$) or $\{i, j\} = \{1, 3\}$ (giving $D_1 = R_{13}$ and $D_2 = \mathrm{res}_y(C_2, D_1)$: $\{C_1, C_2, C_3\} \to \{C_2, D_1\} \to \{D_1, D_2\}$).

In every case we reach $F'$ (with $|F'| \le 2$) in at most $3$ pure resolution steps with memory size at most $3$. $\blacksquare$

---

## 4. Proof of Theorem (`con:ss3`)

Let $F \in \mathcal{USAT}$ satisfy $\mathrm{ss}(F) = 3$. By `lem:relssrs`, $\mathrm{rs}(F) \ge \mathrm{ss}(F) = 3$, so it suffices to show $\mathrm{rs}(F) \le 3$.

Let $F_1, \dots, F_p$ be a complete semantic $3$-sequence for $F$. We may assume without loss of generality that every clause in every $F_i$ is non-tautological (dropping tautological clauses preserves $F_i$ semantically and never increases $|F_i|$), that $F_1 = \emptyset$, and that $\bot \in F_p$.

We construct a complete resolution $3$-sequence for $F$ maintaining the invariant: after simulating $F_i$, our current memory state $G$ consists of non-tautological clauses, satisfies $|G| \le |F_i| \le 3$, and subsumes $F_i$ ($G \sqsubseteq F_i$).

- **Base ($i = 1$):** $F_1 = \emptyset$; start at $G = \emptyset$. Invariant holds.
- **Step ($F_{i-1} \to F_i$):**
  - *If $F_i = F_{i-1} \cup \{C\}$ for some $C \in F$ (axiom download):* If $C \in F_{i-1}$ or $C$ is tautological, do nothing. Otherwise $|G| \le |F_{i-1}| = |F_i| - 1 \le 2$, so download $C$ to obtain $G' := G \cup \{C\}$. Then $|G'| \le |G| + 1 \le |F_i| \le 3$, and $G' \sqsubseteq F_i$. (Note: if $C$ is already subsumed by $G$, then $G$ already subsumes $F_i$ and we need not even download $C$.)
  - *If $F_{i-1} \models F_i$ (semantic inference):* Since $G \sqsubseteq F_{i-1}$, we have $G \models F_{i-1} \models F_i$.
    - If $|F_i| \le 2$, apply Lemma 2 directly to $(G, F_i)$ to reach $G'$ with $|G'| \le |F_i| \le 2$ and $G' \sqsubseteq F_i$ in resolution space $3$.
    - If $|F_i| = 3$: if $\bot \in F_i$, then $G \models \{\bot\}$, so apply Lemma 2 to $(G, \{\bot\})$ to reach $G' = \{\bot\}$ and terminate! Otherwise, if $i = p$ then $\bot \in F_p$ already applied; if $i < p$, then since $|F_i| = 3$, the next step $F_i \to F_{i+1}$ cannot add a new axiom (else $|F_{i+1}| = 4$), so either $F_{i+1} = F_i$ (redundant download) or $F_i \models F_{i+1}$ (consecutive inference). Merging consecutive inference steps (and redundant downloads) by transitivity of $\models$ yields $F_{i-1} \models F_j$ where either $\bot \in F_j$ or $|F_j| \le 2$, handled immediately by Lemma 2!

At step $p$ we have $\bot \in F_p$, so our invariant $G \sqsubseteq F_p$ forces $\bot \in G$ (as the only subset of $\bot$ is $\bot$). Therefore $\mathrm{rs}(F) \le 3$, and hence $\mathrm{rs}(F) = 3$. $\blacksquare$

*(Note: In fact, if one checks whether `F_i` can contain two tautologies or redundant downloads at `|F_i| = 3`, skipping redundant/tautological steps immediately keeps the merge clean: if $F_{i-1} \models F_i$, skip forward to the first $j \ge i$ with either $\bot \in F_j$ or $|F_j| \le 2$; since every step $r \in [i, j-1]$ with $|F_r| = 3$ and $\bot \notin F_r$ satisfies $F_r \models F_{r+1}$, transitivity gives $G \models F_{i-1} \models F_j$!)*

---

## 5. Exact Verification

[`verify.py`](verify.py) (stdlib-only, zero `float`, zero `ast.Div`, zero `ast.FloorDiv`, zero `random`) checks:
1. AST hygiene (`0 float`, `0 ast.Div`, `0 ast.FloorDiv`, `0 random`).
2. Constructive implementation of **Lemma 1** (exact Type 1/2/3 classification and uniqueness of Type 3) and **Lemma 2** (exact 0–3 step pure resolution $3$-sequence verifying every transition matches `def:spaceresprop`, peak size $\le 3$, final size $\le |H|$, and final $G' \sqsubseteq H$) on **all** handcrafted edge cases (including Type 1+3 $k=1,2,3$, Type 2+3 $\{2,3\}$ and $\{1,2\}$ and $\{1,3\}$, Type 2+2, `$y \in C_1$` subsumption, `$\bar y \in C_1$` subsumption, redundant $G$, UNSAT $G$ of sizes $1,2,3$) AND a deterministic suite of clash-rich $3$-clause sets (generated via a pure integer LCG, zero `random`).
3. End-to-end simulation of complete semantic $3$-sequences into complete pure resolution $3$-sequences on `PHP^3_2`, `A_2`, a `2`-CNF contradiction cycle, and a formula exercising a genuine Type 1+3 ($k=2$) and Type 2+3 ($\{1,2\}$) contraction step!
