# Proof: Finite vs. Infinite Alphabet Axiomatizability of Final-Ready Simulation ($\sqsubseteq_{fRS}$ and $\equiv_{fRS}$) over $\mathrm{BCCSP}(\mathrm{Act})$

Target: David de Frutos Escrig, Carlos Gregorio Rodríguez, Miguel Palomino, and David Romero Hernández, *Unifying the Linear Time-Branching Time Spectrum of Strong Process Semantics*, *Logical Methods in Computer Science* **9**(2:11):1–74, 2013 (`arXiv:1304.6574`, `doi:10.2168/LMCS-9(2:11)2013`), conjecture in §4.4, VoR p. 36.

## Summary of Result

Under the paper's stated notion of completeness (ground-completeness on closed terms in $\mathrm{BCCSP}(\mathrm{Act})$, §2, VoR p. 11), the conjecture splits cleanly by the cardinality of the action alphabet $\mathrm{Act}$:

- **Theorem 1 (Finite $\mathrm{Act}$ — Conjecture FALSE):** For every finite alphabet $\mathrm{Act}$, both the preorder $\sqsubseteq_{fRS}$ and the equivalence $\equiv_{fRS}$ admit explicit **finite, unconditional, sound, and ground-complete** axiomatizations over $\mathrm{BCCSP}(\mathrm{Act})$:
  - $\mathcal{A}_{fRS}$ for $\sqsubseteq_{fRS}$ has $4 + |\mathrm{Act}| + |\mathrm{Act}|^2 + |\mathrm{Act}|(2^{|\mathrm{Act}|}-1)$ axioms (e.g. $16$ axioms for $|\mathrm{Act}| = 2$).
  - $\mathcal{E}_{fRS}$ for $\equiv_{fRS}$ has $4 + 2|\mathrm{Act}|^2 + |\mathrm{Act}|(2^{|\mathrm{Act}|}-1)$ equations (e.g. $18$ equations for $|\mathrm{Act}| = 2$).
- **Theorem 2 (Infinite $\mathrm{Act}$ — Conjecture TRUE):** For every infinite alphabet $\mathrm{Act}$, neither $\sqsubseteq_{fRS}$ nor $\equiv_{fRS}$ admits a finite unconditional ground-complete axiomatization over $\mathrm{BCCSP}(\mathrm{Act})$ (not even allowing finite-arity action-polymorphic axiom schemes).

*(Remark: for $\mathrm{Act} = \emptyset$, the sole closed term up to `(B1)–(B4)` is $\mathbf{0}$, so `(B1)–(B4)` alone suffice.)*

---

## Preliminaries and Exact Recursive Characterization

Recall from §2 Def. 2.1 (pp. 9–11), §4.1 Defs. 4.1–4.2 (p. 23), and §4.4 Defs. 4.45–4.46, Def. 4.50, Thm. 4.51 (pp. 34–36):
- $\mathrm{BCCSP}(\mathrm{Act})$ terms are built from $\mathbf{0}$, prefix $ap$ ($a \in \mathrm{Act}$), and binary choice $p + q$, with transitions $ap \xrightarrow{a} p$ and $p \xrightarrow{a} p' \implies p + q \xrightarrow{a} p'$ and $q + p \xrightarrow{a} p'$. Write $I(p) = \{a \in \mathrm{Act} \mid p \xrightarrow{a}\}$, and for $a \in \mathrm{Act}$ write $p|_a$ for the sum of all $a$-summands of $p$ (or $\mathbf{0}$ if $a \notin I(p)$).
- $\mathrm{BGO}_I(p) = \{\langle I(p), S \rangle \mid S \subseteq \{(a, \mathrm{bgo}) \mid \mathrm{bgo} \in \mathrm{BGO}_I(p'),\, p \xrightarrow{a} p'\}\}$ (finite non-empty trees; note `S` is finite).
- A relation $R \subseteq \mathrm{BGO}_I \times \mathrm{BCCSP}(\mathrm{Act})$ is a *final-ready simulation* if:
  1. $(\langle A, \emptyset \rangle, q) \in R \implies I(q) = A$;
  2. $(\langle A, \{(a_i, \mathrm{bgo}_i) \mid i \in J\} \rangle, q) \in R$ (with $J \neq \emptyset$) $\implies \forall i \in J\,\exists q \xrightarrow{a_i} q_i$ such that $(\mathrm{bgo}_i, q_i) \in R$.
- $p \sqsubseteq_{fRS} q$ iff for every $\mathrm{bgo} \in \mathrm{BGO}_I(p)$ there exists a final-ready simulation $R$ with $(\mathrm{bgo}, q) \in R$. Write $p \equiv_{fRS} q$ iff $p \sqsubseteq_{fRS} q$ and $q \sqsubseteq_{fRS} p$.

For $\mathrm{bgo} \in \mathrm{BGO}_I$ and $q \in \mathrm{BCCSP}(\mathrm{Act})$, write $\mathrm{bgo} \in \mathrm{Match}(q)$ iff there exists a final-ready simulation $R$ with $(\mathrm{bgo}, q) \in R$. Equivalently, by structural induction on $\mathrm{bgo}$:
- $\langle A, \emptyset \rangle \in \mathrm{Match}(q) \iff I(q) = A$;
- $\langle A, S \rangle \in \mathrm{Match}(q)$ (for $S \neq \emptyset$) $\iff \forall (a, \mathrm{bgo}') \in S\,\exists q \xrightarrow{a} q'$ with $\mathrm{bgo}' \in \mathrm{Match}(q')$.

*(Indeed, if such witnesses exist recursively, the union of the corresponding final-ready simulations plus $\{(\langle A, S\rangle, q)\}$ is a final-ready simulation; conversely, any final-ready simulation containing $(\langle A, S\rangle, q)$ directly witnesses the recursive clause.)*

Define the auxiliary relation $p \sqsubseteq^{\circ}_{fRS} q$ on closed terms by:
$$p \sqsubseteq^{\circ}_{fRS} q \;:\iff\; \forall (p \xrightarrow{a} p')\,\forall \mathrm{bgo}' \in \mathrm{BGO}_I(p')\,\exists (q \xrightarrow{a} q'):\, \mathrm{bgo}' \in \mathrm{Match}(q').$$

### Lemma 1 (Exact Recursive Characterization)
For all closed $p, q \in \mathrm{BCCSP}(\mathrm{Act})$:
1. $p \sqsubseteq_{fRS} q \iff I(p) = I(q) \;\land\; p \sqsubseteq^{\circ}_{fRS} q$.
2. $p \sqsubseteq^{\circ}_{fRS} q \iff \forall (p \xrightarrow{a} p')\,\bigl[(\exists q \xrightarrow{a} q':\, I(q') = I(p')) \;\land\; (\exists q \xrightarrow{a} q':\, p' \sqsubseteq^{\circ}_{fRS} q')\bigr]$.

**Proof.**
**(1)** Suppose $p \sqsubseteq_{fRS} q$. Applying $\mathrm{Match}(q)$ to $\langle I(p), \emptyset \rangle \in \mathrm{BGO}_I(p)$ gives $I(q) = I(p)$. For any $p \xrightarrow{a} p'$ and $\mathrm{bgo}' \in \mathrm{BGO}_I(p')$, applying $\mathrm{Match}(q)$ to $\langle I(p), \{(a, \mathrm{bgo}')\} \rangle \in \mathrm{BGO}_I(p)$ yields $q \xrightarrow{a} q'$ with $\mathrm{bgo}' \in \mathrm{Match}(q')$. Hence $p \sqsubseteq^{\circ}_{fRS} q$.

Conversely, suppose $I(p) = I(q)$ and $p \sqsubseteq^{\circ}_{fRS} q$. Let $\langle I(p), S \rangle \in \mathrm{BGO}_I(p)$. If $S = \emptyset$, then $I(q) = I(p)$ gives $\langle I(p), \emptyset \rangle \in \mathrm{Match}(q)$. If $S \neq \emptyset$, then for each $(a, \mathrm{bgo}') \in S$ there is $p \xrightarrow{a} p'$ with $\mathrm{bgo}' \in \mathrm{BGO}_I(p')$, so $p \sqsubseteq^{\circ}_{fRS} q$ yields $q \xrightarrow{a} q'$ with $\mathrm{bgo}' \in \mathrm{Match}(q')$. Hence $\langle I(p), S \rangle \in \mathrm{Match}(q)$.

**(2)** Fix any transition $p \xrightarrow{a} p'$.
- ($\Rightarrow$) Applying the definition of $p \sqsubseteq^{\circ}_{fRS} q$ to $\langle I(p'), \emptyset \rangle \in \mathrm{BGO}_I(p')$ gives $q \xrightarrow{a} q'$ with $I(q') = I(p')$. Next, applying $p \sqsubseteq^{\circ}_{fRS} q$ to the *universal* finite observation tree $U(p') \in \mathrm{BGO}_I(p')$, defined recursively by
  $$U(r) := \langle I(r),\, \{(c, \mathrm{bgo}) \mid r \xrightarrow{c} r',\, \mathrm{bgo} \in \mathrm{BGO}_I(r')\} \rangle,$$
  yields the desired witness. Specifically, $\mathrm{BGO}_I(r)$ is finite for every closed $r \in \mathrm{BCCSP}(\mathrm{Act})$ by induction on $\mathrm{depth}(r)$ (for depth $0$, $\mathrm{BGO}_I(\mathbf{0}) = \{\langle \emptyset, \emptyset \rangle\}$; for depth $d \ge 1$, $r$ has finitely many transitions $r \xrightarrow{c} r'$ of depth $\le d - 1$, so the set of candidate pairs $(c, \mathrm{bgo})$ is finite, and its power set is finite). Hence $U(p') \in \mathrm{BGO}_I(p')$ is a valid finite branching general observation.
  Applying $p \sqsubseteq^{\circ}_{fRS} q$ to $U(p')$ gives a **single** $q \xrightarrow{a} q'$ with $U(p') \in \mathrm{Match}(q')$.
  - If $p'$ has no transitions, $p' \sqsubseteq^{\circ}_{fRS} q'$ holds vacuously.
  - If $p'$ has at least one transition, the child set of $U(p')$ is non-empty, so by definition of $\mathrm{Match}(q')$, for *every* $p' \xrightarrow{c} p''$ and *every* $\mathrm{bgo}'' \in \mathrm{BGO}_I(p'')$, there exists $q' \xrightarrow{c} q''$ with $\mathrm{bgo}'' \in \mathrm{Match}(q'')$. That is literally $p' \sqsubseteq^{\circ}_{fRS} q'$!
- ($\Leftarrow$) Fix $p \xrightarrow{a} p'$ and $\mathrm{bgo}' = \langle I(p'), S' \rangle \in \mathrm{BGO}_I(p')$.
  - If $S' = \emptyset$, choose $q \xrightarrow{a} q_1$ with $I(q_1) = I(p')$; then $\mathrm{bgo}' \in \mathrm{Match}(q_1)$.
  - If $S' \neq \emptyset$, choose $q \xrightarrow{a} q_2$ with $p' \sqsubseteq^{\circ}_{fRS} q_2$. For each $(c, \mathrm{bgo}'') \in S'$, there is $p' \xrightarrow{c} p''$ with $\mathrm{bgo}'' \in \mathrm{BGO}_I(p'')$, so $p' \sqsubseteq^{\circ}_{fRS} q_2$ gives $q_2 \xrightarrow{c} q''$ with $\mathrm{bgo}'' \in \mathrm{Match}(q'')$. Thus $\mathrm{bgo}' \in \mathrm{Match}(q_2)$. $\square$

### Corollary 1 (Immediate Consequences)
1. **Reflexivity and transitivity:** Both $\sqsubseteq^{\circ}_{fRS}$ and $\sqsubseteq_{fRS}$ are preorders, proved by induction on $\mathrm{depth}(p)$ using Lemma 1. Reflexivity is immediate. For transitivity, suppose $p \sqsubseteq^{\circ}_{fRS} q$ and $q \sqsubseteq^{\circ}_{fRS} r$, and let $p \xrightarrow{a} p'$. Lemma 1(2) on $p \sqsubseteq^{\circ}_{fRS} q$ gives $q \xrightarrow{a} q_1$ with $I(q_1) = I(p')$ and $q \xrightarrow{a} q_2$ with $p' \sqsubseteq^{\circ}_{fRS} q_2$; Lemma 1(2) on $q \sqsubseteq^{\circ}_{fRS} r$ then gives $r \xrightarrow{a} r_1$ with $I(r_1) = I(q_1) = I(p')$ and $r \xrightarrow{a} r_2$ with $q_2 \sqsubseteq^{\circ}_{fRS} r_2$. By the induction hypothesis on $p'$ (since $\mathrm{depth}(p') < \mathrm{depth}(p)$), $p' \sqsubseteq^{\circ}_{fRS} r_2$. Hence $p \sqsubseteq^{\circ}_{fRS} r$, and combining with $I(p) = I(q) = I(r)$ gives transitivity of $\sqsubseteq_{fRS}$.
2. **Precongruence:** If $p \sqsubseteq_{fRS} q$ then $ap \sqsubseteq_{fRS} aq$ (by Lemma 1, since $I(p) = I(q)$ and $p \sqsubseteq^{\circ}_{fRS} q$) and $p + r \sqsubseteq_{fRS} q + r$ (since $I(p+r) = I(p)\cup I(r) = I(q)\cup I(r) = I(q+r)$, and every transition of $p$ is matched in $q \subseteq q+r$ and every transition of $r$ matches itself).
3. **Action projection:** For $a(p')$ and $q$ with $a \in I(q)$, $a(p') \sqsubseteq_{fRS} q|_a \iff (\exists q \xrightarrow{a} q_1:\, I(q_1) = I(p')) \land (\exists q \xrightarrow{a} q_2:\, p' \sqsubseteq^{\circ}_{fRS} q_2)$.

*(Note: Lemma 1 also confirms $p \sqsubseteq_{fRS} q \implies p + q \equiv_{fRS} q$ because $I(p) = I(q)$ gives $I(p+q) = I(q)$.)*

---

## Theorem 1: Finite Unconditional Ground-Complete Axiomatizations for Finite $\mathrm{Act}$

Fix any finite non-empty alphabet $\mathrm{Act}$.

### Part A: Preorder $\sqsubseteq_{fRS}$

Define the finite unconditional inequational axiom system $\mathcal{A}_{fRS}$ (where each equation $t \simeq u$ stands for $t \preceq u$ and $u \preceq t$):
- `(B1)` $x + y \simeq y + x$
- `(B2)` $(x + y) + z \simeq x + (y + z)$
- `(B3)` $x + x \simeq x$
- `(B4)` $x + \mathbf{0} \simeq x$
- `(RS)` $ax \preceq ax + ay$ for each $a \in \mathrm{Act}$
- `(F1)` $a(x + cy) \preceq a(x + cy + z) + a(x + cw)$ for each $a, c \in \mathrm{Act}$
- `(F2_A)` $a\bigl(\sum_{c \in A} cy_c\bigr) \preceq a\bigl(\sum_{c \in A} cy_c + z\bigr) + a\bigl(\sum_{c \in A} cw_c\bigr)$ for each $a \in \mathrm{Act}$ and each non-empty subset $A \subseteq \mathrm{Act}$.

The total number of axioms (counting each equation as two inequations if preferred, or as one equation) is finite: $4 + |\mathrm{Act}| + |\mathrm{Act}|^2 + |\mathrm{Act}|(2^{|\mathrm{Act}|}-1)$ (for $|\mathrm{Act}| = 2$, $16$ axioms).

**Soundness of $\mathcal{A}_{fRS}$.**
- `(B1)–(B4)` are sound for bisimilarity and hence for $\equiv_{fRS}$.
- `(RS)`: For any closed $p, r$, $I(ap) = \{a\} = I(ap + ar)$, and $ap \xrightarrow{a} p$ is matched by $ap + ar \xrightarrow{a} p$ (both $I(p) = I(p)$ and $p \sqsubseteq^{\circ}_{fRS} p$). By Lemma 1, $ap \sqsubseteq_{fRS} ap + ar$.
- `(F1)`: For any closed $p, r, s, t$ and $a, c \in \mathrm{Act}$, let $L = a(p + cr)$ and $R = a(p + cr + s) + a(p + ct)$. Then $I(L) = \{a\} = I(R)$. For the unique transition $L \xrightarrow{a} p + cr$:
  - $R \xrightarrow{a} p + ct$ satisfies $I(p + ct) = I(p) \cup \{c\} = I(p + cr)$;
  - $R \xrightarrow{a} p + cr + s$ satisfies $p + cr \sqsubseteq^{\circ}_{fRS} p + cr + s$ (every transition of $p + cr$ is a transition of $p + cr + s$, and both $I(p') = I(p')$ and $p' \sqsubseteq^{\circ}_{fRS} p'$ hold).
  By Lemma 1, $L \sqsubseteq_{fRS} R$.
- `(F2_A)`: For any closed $r_c, t_c$ ($c \in A$), $s$, and $a \in \mathrm{Act}$, $\emptyset \neq A \subseteq \mathrm{Act}$, let $P = \sum_{c \in A} cr_c$ and $W = \sum_{c \in A} ct_c$. Then $I(aP) = \{a\} = I(a(P + s) + aW)$. For the unique transition $aP \xrightarrow{a} P$:
  - $a(P + s) + aW \xrightarrow{a} W$ satisfies $I(W) = A = I(P)$;
  - $a(P + s) + aW \xrightarrow{a} P + s$ satisfies $P \sqsubseteq^{\circ}_{fRS} P + s$ (every transition of $P$ is a transition of $P + s$).
  By Lemma 1, $aP \sqsubseteq_{fRS} a(P + s) + aW$.

**Ground-completeness of $\mathcal{A}_{fRS}$.**
We prove by induction on $\mathrm{depth}(p)$ (maximum length of a transition sequence from $p$) that for all closed $p, q \in \mathrm{BCCSP}(\mathrm{Act})$,
$$p \sqsubseteq_{fRS} q \implies \mathcal{A}_{fRS} \vdash p \preceq q.$$

- **Base case ($\mathrm{depth}(p) = 0$):** By `(B1)–(B4)`, $p \simeq \mathbf{0}$. Since $I(q) = I(p) = \emptyset$, $q$ has no transitions, so by `(B1)–(B4)`, $q \simeq \mathbf{0}$. Hence $\mathcal{A}_{fRS} \vdash p \preceq q$.

- **Inductive step ($\mathrm{depth}(p) \ge 1$):** Using `(B1)–(B4)`, write $p \simeq \sum_{a \in I(p)} \sum_{i=1}^{m_a} a p_{a,i}$ (with $m_a \ge 1$). Since $I(p) = I(q)$, write $q \simeq \sum_{a \in I(p)} q|_a$, where each $q|_a$ is a non-empty sum of $a$-prefixed terms. It suffices (by congruence of `+` and `(B3)`) to prove $\mathcal{A}_{fRS} \vdash a p_{a,i} \preceq q|_a$ for every $a \in I(p)$ and every $i \in \{1, \dots, m_a\}$.

  Fix $a$ and $p' := p_{a,i}$. By Lemma 1, there exist $q|_a \xrightarrow{a} q_1$ and $q|_a \xrightarrow{a} q_2$ such that $I(q_1) = I(p')$ and $p' \sqsubseteq^{\circ}_{fRS} q_2$.
  - **Subcase 1 ($p' \simeq \mathbf{0}$):** Then $I(q_1) = I(p') = \emptyset$, so $q_1 \simeq \mathbf{0}$ by `(B1)–(B4)`. Thus $ap' \simeq aq_1$, and `(RS)` (with `(B1)–(B4)`) yields $aq_1 \preceq q|_a$.
  - **Subcase 2 ($I(p') =: A \neq \emptyset$):**
    1. By definition of $p' \sqsubseteq^{\circ}_{fRS} q_2$, for every transition $p' \xrightarrow{c} p''$ (so $c \in A$), we have $c p'' \sqsubseteq_{fRS} q_2|_c$ (Corollary 1(3)). Since $\mathrm{depth}(c p'') \le \mathrm{depth}(p') < \mathrm{depth}(a p') \le \mathrm{depth}(p)$, the induction hypothesis gives $\mathcal{A}_{fRS} \vdash c p'' \preceq q_2|_c$.
    2. Note that $A \subseteq I(q_2)$ (since for every $c \in A$ there is at least one $p' \xrightarrow{c} p''$, so $q_2|_c$ is non-empty). Let $r := \sum_{c \in A} q_2|_c$ (so $I(r) = A$) and let $y := \sum_{c \in I(q_2) \setminus A} q_2|_c$ (possibly $\mathbf{0}$). By `(B1)–(B4)`, $q_2 \simeq r + y$. Summing the IH derivations over all summands of $p'$ (using congruence of `+` and `(B3)` on each $q_2|_c$) yields $\mathcal{A}_{fRS} \vdash p' \preceq r$, and hence by prefix congruence:
       $$\mathcal{A}_{fRS} \vdash a p' \preceq a r. \tag{1}$$
    3. For each $c \in A$, pick one $c$-summand $c y_c$ of $r$, and set $r_0 := \sum_{c \in A} c y_c$. Let $s_1, \dots, s_t$ ($t \ge 0$, each $s_k = c_k u_k$ with $c_k \in A$) be the remaining summands of $r$, so $r \simeq r_0 + s_1 + \dots + s_t$. We prove by induction on $k \in \{0, \dots, t\}$ that
       $$\mathcal{A}_{fRS} \vdash a(r_0 + s_1 + \dots + s_k) \preceq a q_2 + a r_0. \tag{2}$$
       - For $k = 0$: `a r_0 ⪯ a q_2 + a r_0` by `(RS)` and `(B1)`.
       - For $k \ge 1$: Since $c_k \in A$, $r_0$ contains the summand $c_k y_{c_k}$. Set $x := r_0 + s_1 + \dots + s_{k-1}$ (which satisfies $x \simeq x + c_k y_{c_k}$ by `(B1)–(B3)`), $z := s_{k+1} + \dots + s_t + y$ (so $x + c_k u_k + z \simeq r + y \simeq q_2$), and $w := y_{c_k}$ (so $x + c_k w \simeq x$ by `(B1)–(B3)`). Applying `(F1)` to $a(x + c_k u_k)$ yields
         $$\mathcal{A}_{fRS} \vdash a(r_0 + s_1 + \dots + s_k) \preceq a q_2 + a(r_0 + s_1 + \dots + s_{k-1}).$$
         Combining with the inner IH on $k - 1$ via congruence of `+`, transitivity, and `(B3)` ($a q_2 + a q_2 \simeq a q_2$) gives (2). Setting $k = t$ yields $\mathcal{A}_{fRS} \vdash a r \preceq a q_2 + a r_0$.
    4. Since $I(q_1) = A$, for each $c \in A$ pick one $c$-summand $c w_c$ of $q_1$, and set $w_0 := \sum_{c \in A} c w_c$. Applying `(F2_A)` to $a r_0$ with $z := s_1 + \dots + s_t + y$ (so $r_0 + z \simeq r + y \simeq q_2$) gives
       $$\mathcal{A}_{fRS} \vdash a r_0 \preceq a q_2 + a w_0. \tag{3}$$
    5. Because $q_1$ contains every summand of $w_0$ and every additional summand of $q_1$ has initial action $c \in A = I(w_0)$, repeated application of `(RS)` (with `(B1)–(B4)`) yields $\mathcal{A}_{fRS} \vdash w_0 \preceq q_1$, and hence by prefix congruence $\mathcal{A}_{fRS} \vdash a w_0 \preceq a q_1$.
    6. Chaining (1), (2) at $k = t$, (3), and $a w_0 \preceq a q_1$ (using congruence of `+`, transitivity, and `(B3)`) yields
       $$\mathcal{A}_{fRS} \vdash a p' \preceq a q_2 + a q_1.$$
    7. Finally, since $a q_2$ and $a q_1$ are summands of $q|_a$ (possibly equal, in which case `(B3)` gives $a q_2 + a q_1 \simeq a q_2$), `(RS)` with `(B1)–(B4)` yields $\mathcal{A}_{fRS} \vdash a q_2 + a q_1 \preceq q|_a$.

This completes the induction for $\mathcal{A}_{fRS}$. $\square$

### Part B: Equivalence $\equiv_{fRS}$

Define the finite unconditional equational axiom system $\mathcal{E}_{fRS}$:
- `(B1)–(B4)` as above;
- `(RS_eq)` $a(x + cy + cz) + a(x + cy) \simeq a(x + cy + cz)$ for each $a, c \in \mathrm{Act}$;
- `(F1_eq)` $a(x + cy + z) + a(x + cw) + a(x + cy) \simeq a(x + cy + z) + a(x + cw)$ for each $a, c \in \mathrm{Act}$;
- `(F2_{A,eq})` $a\bigl(\sum_{c\in A} cy_c + z\bigr) + a\bigl(\sum_{c\in A} cw_c\bigr) + a\bigl(\sum_{c\in A} cy_c\bigr) \simeq a\bigl(\sum_{c\in A} cy_c + z\bigr) + a\bigl(\sum_{c\in A} cw_c\bigr)$ for each $a \in \mathrm{Act}$ and non-empty $A \subseteq \mathrm{Act}$.

Total number of equations: $4 + 2|\mathrm{Act}|^2 + |\mathrm{Act}|(2^{|\mathrm{Act}|}-1)$ (for $|\mathrm{Act}| = 2$, $18$ equations).

**Soundness of $\mathcal{E}_{fRS}$.** Each axiom has the form $R + L \simeq R$ where $L \sqsubseteq_{fRS} R$ (by the soundness of `(RS)`, `(F1)`, `(F2_A)` above; for `(RS_eq)`, $I(x+cy) = I(x)\cup\{c\} = I(x+cy+cz)$ and $x+cy \sqsubseteq^{\circ}_{fRS} x+cy+cz$ directly gives $a(x+cy) \sqsubseteq_{fRS} a(x+cy+cz)$). Since $L \sqsubseteq_{fRS} R$ implies $I(L) = I(R)$, we have $R + L \equiv_{fRS} R$.

**Ground-completeness of $\mathcal{E}_{fRS}$.** Define $u \preceq_{\mathcal{E}} v :\iff \mathcal{E}_{fRS} \vdash u + v \simeq v$.
- By `(B1)–(B3)`, $\preceq_{\mathcal{E}}$ is reflexive, transitive ($u+w \simeq u+(v+w) \simeq (u+v)+w \simeq v+w \simeq w$), a precongruence for `+`, satisfies $u \preceq_{\mathcal{E}} u + v$ unconditionally for all $u, v$, and satisfies `(RS_eq)`'s consequence: **for any closed $r, s$ with $I(s) \subseteq I(r)$ and any $a \in \mathrm{Act}$, $\mathcal{E}_{fRS} \vdash a r \preceq_{\mathcal{E}} a(r + s)$** (proof by induction on the number of summands $m$ of $s$: for $m = 0$ use `(B3)–(B4)`; for $s = s' + c u$ with $c \in I(r) \subseteq I(r+s')$, write $r + s' \simeq x + cv$, apply `(RS_eq)` to get $a(r+s) \simeq a(r+s) + a(r+s')$, add $a r$ to both sides, apply the IH $ar + a(r+s') \simeq a(r+s')$, and apply `(RS_eq)` backwards).
- Notice also that `(F1_eq)` and `(F2_{A,eq})` literally state `(F1)` and `(F2_A)` with $\preceq_{\mathcal{E}}$ in place of $\preceq$.
- Repeating the exact induction from Part A shows that $p \sqsubseteq_{fRS} q \implies \mathcal{E}_{fRS} \vdash p \preceq_{\mathcal{E}} q$ (the only place Part A used prefix congruence on $u \preceq v$ was in steps 2 and 5: in step 2, $p' \preceq_{\mathcal{E}} r$ gives $p' + r \simeq r$, hence $a(p' + r) \simeq a r$ by prefix congruence, and since $I(r) = A = I(p')$, the $I(s) \subseteq I(r)$ lemma yields $a p' \preceq_{\mathcal{E}} a(p' + r) \simeq a r$; in step 5, $I(q_1) = A = I(w_0)$ and $q_1 \simeq w_0 + s$ with $I(s) \subseteq A$, so the same lemma directly yields $a w_0 \preceq_{\mathcal{E}} a q_1$; in step 7 and the base/root sums, $u \preceq_{\mathcal{E}} u + v$ holds unconditionally).
- Finally, if $p \equiv_{fRS} q$, then $p \sqsubseteq_{fRS} q$ and $q \sqsubseteq_{fRS} p$, so $\mathcal{E}_{fRS} \vdash p + q \simeq q$ and $\mathcal{E}_{fRS} \vdash q + p \simeq p$. By `(B1)` and transitivity, $\mathcal{E}_{fRS} \vdash p \simeq q$. $\square$

---

## Theorem 2: No Finite Unconditional Ground-Complete Axiomatization for Infinite $\mathrm{Act}$

Suppose $\mathrm{Act}$ is infinite. Let $E$ be any finite set of unconditional inequations $t \preceq u$ (or equations $t \simeq u$, closed under symmetry so each equation contributes both $t \preceq u$ and $u \preceq t$) over $\mathrm{BCCSP}(\mathrm{Act})$ that is ground-sound for $\sqsubseteq_{fRS}$ (resp. $\equiv_{fRS}$). We even allow $E$ to consist of finitely many finite-arity *action-polymorphic* axiom schemes (in which action variables range over $\mathrm{Act}$).

Let $K \in \mathbb{N}$ be the maximum number of distinct action symbols (concrete actions plus action variables) occurring in any single axiom $t \preceq u$ in $E$. Set $k := K + 1$, and pick $k + 2$ pairwise distinct actions $a, b, a_1, \dots, a_k \in \mathrm{Act}$. Define:
$$M_k := \sum_{i=1}^k a_i b\mathbf{0}, \qquad p_k := a M_k, \qquad q_k := a(M_k + a\mathbf{0}) + a\Bigl(\sum_{i=1}^k a_i \mathbf{0}\Bigr).$$

### Step 1: Validity and Structure Under $q_k$
- $p_k \sqsubseteq_{fRS} q_k$ holds by soundness of `(F2_A)` with $A = \{a_1, \dots, a_k\}$, $z = a\mathbf{0}$, $w_{a_i} = \mathbf{0}$; hence also $p_k + q_k \equiv_{fRS} q_k$.
- **Claim (Rigidity under $q_k$):** If $r'$ is any closed term with $I(r') = \{a_1, \dots, a_k\}$ and $a r' \sqsubseteq_{fRS} q_k$, then either $r' \equiv_{fRS} M_k$ or $r' \equiv_{fRS} \sum_{i=1}^k a_i \mathbf{0}$.
  *Proof:* By Lemma 1, since $a r' \xrightarrow{a} r'$, there is a summand $s \in \{M_k + a\mathbf{0},\, \sum_{i=1}^k a_i \mathbf{0}\}$ of $q_k$ with $r' \sqsubseteq^{\circ}_{fRS} s$.
  - If $s = M_k + a\mathbf{0}$: for every transition $r' \xrightarrow{a_i} r''$ ($i \in \{1,\dots,k\}$), Lemma 1 gives $I(r'') = I(b\mathbf{0}) = \{b\}$ and $r'' \sqsubseteq^{\circ}_{fRS} b\mathbf{0}$, so $r'' \equiv_{fRS} b\mathbf{0}$. Since $I(r') = \{a_1,\dots,a_k\}$, every $a_i$ has at least one such transition, hence $r' \equiv_{fRS} M_k$.
  - If $s = \sum_{i=1}^k a_i \mathbf{0}$: for every transition $r' \xrightarrow{a_i} r''$, Lemma 1 gives $I(r'') = I(\mathbf{0}) = \emptyset$, so $r'' \equiv_{fRS} \mathbf{0}$, hence $r' \equiv_{fRS} \sum_{i=1}^k a_i \mathbf{0}$. $\square$

### Step 2: The Invariant $\mathcal{M}_k$
For any closed term $r \in \mathrm{BCCSP}(\mathrm{Act})$, define:
$$\mathcal{M}_k(r) \;:\iff\; \exists (r \xrightarrow{a} r') \text{ such that } r' \equiv_{fRS} M_k.$$
- $\mathcal{M}_k(p_k)$ and $\mathcal{M}_k(p_k + q_k)$ are **TRUE** (witnessed by $M_k$).
- $\mathcal{M}_k(q_k)$ is **FALSE** ($M_k + a\mathbf{0}$ has $I = \{a, a_1, \dots, a_k\} \neq \{a_1, \dots, a_k\}$, and $\sum_{i=1}^k a_i\mathbf{0}$ has no $a_1 b$ trace).

### Step 3: No Proof Step Can Destroy $\mathcal{M}_k$
Suppose for contradiction that $E \vdash p_k \preceq q_k$ (or $E \vdash p_k + q_k \simeq q_k$). Assuming substitutions and symmetry are applied first (§2, VoR pp. 10–11), every intermediate term $r$ in the derivation chain satisfies $r \sqsubseteq_{fRS} q_k$ (by soundness of $E$ and transitivity of $\sqsubseteq_{fRS}$). Since $p_k, q_k$ are closed, we may ground any free process variables in the derivation (e.g., substituting $\mathbf{0}$) and decompose any parallel choice-congruence step $t + t' \preceq u + u'$ into two single-hole steps $t + t' \preceq u + t' \preceq u + u'$, so every intermediate term is closed and every step applies a single ground axiom instance inside a single-hole context $C[\cdot]$. Consider the first step $r_1 \preceq r_2$ in the chain such that $\mathcal{M}_k(r_1)$ holds and $\mathcal{M}_k(r_2)$ fails (with $r_1 \sqsubseteq_{fRS} q_k$ and $r_2 \sqsubseteq_{fRS} q_k$).

Let $C[\cdot]$ be the single-hole BCCSP context in which the axiom instance $\sigma(t_0) \preceq \sigma(u_0)$ (where $t_0 \preceq u_0$ is obtained from an axiom of $E$ by instantiating any action variables to concrete actions in $\mathrm{Act}$) is applied:
- First peel outer choice summands (`r_1 = p_1 + s ⪯ q_1 + s = r_2`): since $\neg\mathcal{M}_k(r_2)$, we must have $\neg\mathcal{M}_k(s)$, so $\mathcal{M}_k(p_1)$ holds and $\neg\mathcal{M}_k(q_1)$ holds. In particular, $a \in I(p_1) \subseteq I(r_1) = I(q_k) = \{a\}$, so $I(p_1) = \{a\}$, and by soundness of $t_0 \preceq u_0$ (and precongruence), $I(q_1) = I(p_1) = \{a\}$. Since every $a$-summand of $p_1$ (resp. $q_1$) is an $a$-summand of $r_1$ (resp. $r_2$), it follows that $p_1 \sqsubseteq_{fRS} q_k$ and $q_1 \sqsubseteq_{fRS} q_k$. Iterating removes all outer choice summands until the hole is no longer under $+$.
- Next, the remaining context $C[\cdot]$ cannot begin with a prefix guard $c(C'[\cdot])$: if $p_1 = c p'_1 \preceq c q'_1 = q_1$ (where $p'_1 := C'[\sigma(t_0)] \sqsubseteq_{fRS} C'[\sigma(u_0)] =: q'_1$ by precongruence) with $\mathcal{M}_k(p_1)$, then $c = a$ and $p'_1 \equiv_{fRS} M_k$; since $p'_1 \sqsubseteq_{fRS} q'_1$ and $a q'_1 \sqsubseteq_{fRS} q_k$, we have $I(q'_1) = I(p'_1) = \{a_1,\dots,a_k\}$ and $q'_1$ cannot be $\equiv_{fRS} \sum_{i=1}^k a_i \mathbf{0}$ (since $p'_1 \sqsubseteq_{fRS} q'_1$), so by the Rigidity Claim $q'_1 \equiv_{fRS} M_k$, contradicting $\neg\mathcal{M}_k(q_1)$.

Hence $C[\cdot] = [\cdot]$ and we obtain a **root** axiom instance $\sigma(t_0) \preceq \sigma(u_0)$ such that:
  1. $t_0 \preceq u_0$ is ground-sound for $\sqsubseteq_{fRS}$ and contains at most $K = k - 1$ distinct actions;
  2. $\mathcal{M}_k(\sigma(t_0))$ holds, $\mathcal{M}_k(\sigma(u_0))$ fails, and every $a$-summand $a u'$ of $\sigma(u_0)$ satisfies $a u' \sqsubseteq_{fRS} q_k$.

Now pick a transition $\sigma(t_0) \xrightarrow{a} r'$ with $r' \equiv_{fRS} M_k$. It originates from a top-level summand of $t_0$ (written up to `(B1)–(B4)` as a finite sum of process variables and prefixed terms):

- **Case 1 (variable summand $x$ of $t_0$):** Then $\sigma(x) \xrightarrow{a} r'$, so $\mathcal{M}_k(\sigma(x))$ holds. Pick a fresh action $c_x \in \mathrm{Act} \setminus (\mathrm{act}(t_0) \cup \mathrm{act}(u_0))$ (possible as $\mathrm{Act}$ is infinite), and define $\tau(x) := c_x \mathbf{0}$ and $\tau(v) := \mathbf{0}$ for all $v \neq x$. By soundness of $t_0 \preceq u_0$, $I(\tau(t_0)) = I(\tau(u_0))$. Since $c_x \in I(\tau(t_0))$ and $c_x$ does not appear in $u_0$, $x$ must be a top-level summand of $u_0$. Thus $\sigma(u_0) \xrightarrow{a} r'$, contradicting $\neg\mathcal{M}_k(\sigma(u_0))$.

- **Case 2 (prefixed summand $a t'$ of $t_0$):** Then $\sigma(t') = r' \equiv_{fRS} M_k$. Let $A_0 \subseteq \mathrm{Act}$ be the set of initial actions of prefixed top-level summands of $t'$, and let $V_0$ be the set of process variables occurring as top-level summands of $t'$. Note that
  $$\{a_1, \dots, a_k\} = I(M_k) = I(\sigma(t')) = A_0 \cup \bigcup_{v \in V_0} I(\sigma(v)).$$
  Since $|A_0| \le |\mathrm{act}(t_0)| \le K = k - 1 < k$, we must have $V_0 \neq \emptyset$ and there exists some $x \in V_0$ and some $i^* \in \{1, \dots, k\}$ with $a_{i^*} \in I(\sigma(x))$. Because $\sigma(x)$ is a summand of $\sigma(t') \equiv_{fRS} M_k$, Lemma 1 gives a transition $\sigma(x) \xrightarrow{a_{i^*}} d$ with $d \equiv_{fRS} b\mathbf{0}$ (in particular $d \not\equiv_{fRS} \mathbf{0}$).

  Now pick pairwise distinct fresh actions $\{c_v : v \in \mathrm{Var}(t_0) \cup \mathrm{Var}(u_0)\} \subseteq \mathrm{Act} \setminus (\mathrm{act}(t_0) \cup \mathrm{act}(u_0) \cup \{a, a_1, \dots, a_k\})$ (possible since $\mathrm{Act}$ is infinite and $t_0, u_0$ are finite). Define $\tau(v) := c_v \mathbf{0}$ for every $v \in \mathrm{Var}(t_0) \cup \mathrm{Var}(u_0)$. Then:
  - $\tau(t_0) \xrightarrow{a} \tau(t')$ with $I(\tau(t')) = A_0 \cup \{c_v : v \in V_0\}$.
  - By soundness of $t_0 \preceq u_0$ and Lemma 1, there exists $\tau(u_0) \xrightarrow{a} u_1'$ with $I(u_1') = A_0 \cup \{c_v : v \in V_0\}$.
  - Since $a \notin \{c_v\}$, this transition must arise from a prefixed top-level summand $a u_1$ of $u_0$ with $u_1' = \tau(u_1)$.
  - Because the fresh actions $c_v$ are pairwise distinct and disjoint from $\mathrm{act}(u_0)$, the equality $I(\tau(u_1)) = A_0 \cup \{c_v : v \in V_0\}$ forces **both** that the set of initial actions of prefixed top-level summands of $u_1$ is exactly $A_0$, **and** that the set of top-level variable summands of $u_1$ is exactly $V_0$!
  - Therefore $I(\sigma(u_1)) = A_0 \cup \bigcup_{v \in V_0} I(\sigma(v)) = I(\sigma(t')) = \{a_1, \dots, a_k\}$.
  - Moreover, since $x \in V_0$ is a top-level summand of $u_1$, we have $\sigma(u_1) \xrightarrow{a_{i^*}} d$. Because $\sigma(t') \equiv_{fRS} M_k$, Lemma 1 gives $I(d) = I(b\mathbf{0}) = \{b\} \neq \emptyset$, ruling out $\sigma(u_1) \equiv_{fRS} \sum_{i=1}^k a_i \mathbf{0}$.
  - Since $a \sigma(u_1)$ is a summand of $\sigma(u_0)$, we have $a \sigma(u_1) \sqsubseteq_{fRS} q_k$. By the Rigidity Claim (Step 1), $\sigma(u_1) \equiv_{fRS} M_k$, contradicting $\neg\mathcal{M}_k(\sigma(u_0))$.

Both cases yield a contradiction. Hence neither $\sqsubseteq_{fRS}$ nor $\equiv_{fRS}$ is finitely axiomatizable by unconditional axioms when $\mathrm{Act}$ is infinite. $\square$
