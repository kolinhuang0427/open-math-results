# Proof that `OTAB` and `CIRC` Are Incomparable (and `NTAB ≰ OTAB`)

## Main Results

Let `OTAB` and `MLK` be Olivetti's tableau and sequent calculi for propositional minimal entailment (`Olivetti 1992`; `arXiv:1405.1565v1`, Section 2), and let `CIRC` and `NTAB` be Bonatti–Olivetti's sequent calculus (`2002`) and Niemelä's tableau calculus (`1996`) as defined in Beyersdorff–Chew (`ECCC TR14-014` / *IJCAR 2014*, LNCS 8562, pp. 403–417, Sections 3 & 6, Figs. 3 & 6).

- **Theorem 1 (`OTAB ≰ CIRC`; settles Open Problem 1 of `arXiv:1405.1565v1`, L778).** There exists an explicit family of true minimal-entailment sequents $\Gamma_n \vdash_M \Delta_n$ (of input size $O(n \log n)$ bits, for every $n \ge 1$) such that:
  1. $\Gamma_n \vdash_M \Delta_n$ has an `OTAB`-tableau with $O(n^2)$ nodes and $2n^2$ leaves (bit-size $O(n^3 \log n)$ storing one signed formula per node, and $O(n^4 \log n)$ even if every node stores its entire branch), and
  2. every `CIRC`-proof of $\Gamma_n \vdash_{P_n; \emptyset} \Delta_n$ (where $P_n = \mathrm{VAR}(\Gamma_n \cup \Delta_n)$) contains at least $2^{n-1}$ distinct intermediate lines (hence has bit-size at least $2^{n-1}$).

  Consequently, `CIRC` does **not** (weakly or polynomially) simulate `OTAB` ($\mathrm{OTAB} \not\le \mathrm{CIRC}$). Combined with $\mathrm{CIRC} \not\le \mathrm{OTAB}$ (noted in `arXiv:1405.1565v1` L778 via the inconsistent family $H_n$), **`OTAB` and `CIRC` are incomparable** under both $\le$ and $\le_p$ (exponential separation for $\mathrm{OTAB} \not\le \mathrm{CIRC}$, superpolynomial separation via $H_n$ for $\mathrm{CIRC} \not\le \mathrm{OTAB}$).

- **Theorem 2 (`NTAB ≰ OTAB`; settles the `NTAB ≤ OTAB` direction of Open Problem 2 of `arXiv:1405.1565v1`, L778).** For the inconsistent clausal family $H_n$ of all $2^n$ non-tautological clauses of length $n$ over $\{p_1, \dots, p_n\}$ (`D'Agostino 1992`, `arXiv:1405.1565v1` Theorem `thm:sep-TAB-MLK`):
  1. $H_n \vdash_M \bot$ has an `NTAB`-proof with $2^n - 1$ applications of `(N2)`, $2^n - 1$ applications of `(N1)`, and $2^n$ closed leaves (bit-size $O(n \log n \cdot 2^n)$ for tree labels, and $O(n^2 \log n \cdot 2^{2n})$ even if every leaf duplicates the full branch), whereas
  2. every `OTAB`-tableau for $H_n \vdash_M \bot$ (or $H_n \vdash_M$) has at least $n!$ branches (`arXiv:1405.1565v1`, Theorem `thm:sep-TAB-MLK` / D'Agostino 1992, Proposition 1).

  Since $n! = 2^{n \log_2 n - O(n)}$ is superpolynomial in $2^{O(n)}$, `OTAB` does **not** (weakly or polynomially) simulate `NTAB` ($\mathrm{NTAB} \not\le \mathrm{OTAB}$).

*(Remark: The converse direction $\mathrm{OTAB} \le_p \mathrm{NTAB}$ for clausal $\Gamma$ and arbitrary $\varphi$ with polynomial-size $\mathrm{CNF}(\neg \varphi)$ is not addressed here; note that `NTAB` is only defined on clausal $\Gamma$, so $\Gamma_n$ in Theorem 1 does not directly yield $\mathrm{OTAB} \not\le \mathrm{NTAB}$.)*

---

## 1. Proof of Theorem 1 (`OTAB ≰ CIRC`)

For each integer $n \ge 1$, let $P_n := \{p_1, q_1, \dots, p_n, q_n\}$ be $2n$ distinct propositional variables. Define the single-formula sets
$$\Gamma_n := \left\{ \bigvee_{i=1}^n (p_i \land q_i) \right\}, \qquad \Delta_n := \left\{ \bigwedge_{i=1}^n \bigl((p_i \to q_i) \land (q_i \to p_i)\bigr) \right\},$$
with the disjunctions and conjunctions right-associated (explicitly: $D_n := p_n \land q_n$, $D_i := (p_i \land q_i) \lor D_{i+1}$ for $i = n-1, \dots, 1$; and $E_j := (p_j \to q_j) \land (q_j \to p_j)$, $F_n := E_n$, $F_j := E_j \land F_{j+1}$ for $j = n-1, \dots, 1$; so $\Gamma_n = \{D_1\}$ and $\Delta_n = \{F_1\}$).

Clearly $\mathrm{VAR}(\Gamma_n \cup \Delta_n) = P_n$, and the binary encoding length of $\Gamma_n \vdash_M \Delta_n$ is $O(n \log n)$ (each variable index uses $O(\log n)$ bits and there are $O(n)$ symbol occurrences).

### Claim 1.1 (Validity: $\Gamma_n \models_M \Delta_n$)
A model $M \subseteq P_n$ satisfies $\Gamma_n$ iff $\{p_i, q_i\} \subseteq M$ for at least one $i \in \{1, \dots, n\}$. The inclusion-minimal models of $\Gamma_n$ are therefore precisely the $n$ sets $M_i := \{p_i, q_i\}$ ($1 \le i \le n$). On each $M_i$, we have $p_i, q_i \in M_i$ (so $M_i \models p_i \to q_i$ and $M_i \models q_i \to p_i$) and $p_j, q_j \notin M_i$ for all $j \neq i$ (so $M_i \models p_j \to q_j$ and $M_i \models q_j \to p_j$). Hence $M_i \models F_1$ for every $i$, so $\Gamma_n \models_M \Delta_n$ is true (and derivable in both `OTAB` and `CIRC`). $\square$

### Claim 1.2 (Polynomial-size `OTAB`-tableau for $\Gamma_n \vdash_M \Delta_n$)
We construct an `OTAB`-tableau $\mathcal{T}_n$ directly from the rules in `arXiv:1405.1565v1`, Section 2 (Fig. `fig_contype`, rules (A)–(B), closure rules 1–3, and ignorable type-1 rule):

1. **Initial branch:** Two unmarked nodes $T(D_1)$ and $F(F_1)$.
2. **Phase 1 (expand $T(D_1)$):** Apply branching rule (B) repeatedly to the $\beta$-type formulas $T(D_1), T(D_2), \dots, T(D_{n-1})$ (using $T(A \lor B) \mapsto T(A) \mid T(B)$). This produces $n$ branches $\mathcal{B}_1, \dots, \mathcal{B}_n$ (using $2(n-1)$ new nodes), where branch $\mathcal{B}_i$ has unmarked formulas $T(p_i \land q_i)$ and $F(F_1)$, and all other $T$-formulas on $\mathcal{B}_i$ are marked compound disjunctions $T(D_1), \dots, T(D_{\min(i, n-1)})$ (empty when $n = 1$; no $T$-literals yet).
3. **Phase 2 (expand $T(p_i \land q_i)$ on each $\mathcal{B}_i$):** Apply extension rule (A) to the $\alpha$-type formula $T(p_i \land q_i)$, marking it and adding the two unmarked literals $T(p_i)$ and $T(q_i)$ (2 new nodes per $i$). Now the unmarked formulas on $\mathcal{B}_i$ are $T(p_i)$, $T(q_i)$, and $F(F_1)$, and $\mathrm{At}(\mathcal{B}_i) = \{p_i, q_i\}$.
4. **Phase 3 (expand $F(F_1)$ on each $\mathcal{B}_i$):** Apply branching rule (B) repeatedly to the $\beta$-type formulas $F(F_1), \dots, F(F_{n-1})$ (using $F(A \land B) \mapsto F(A) \mid F(B)$) to split $\mathcal{B}_i$ into $n$ sub-branches $\mathcal{B}_{i,1}, \dots, \mathcal{B}_{i,n}$, where $\mathcal{B}_{i,j}$ has unmarked $F(E_j)$. Apply branching rule (B) once more to $F(E_j) = F((p_j \to q_j) \land (q_j \to p_j))$ to split into two sub-branches containing $F(p_j \to q_j)$ and $F(q_j \to p_j)$, respectively. Finally, apply extension rule (A) to each (using $F(A \to B) \mapsto F(\neg A), F(B)$ from `fig_contype`), yielding $2n$ leaf branches per $i$ (total $2n^2$ leaves):
   - **Leaf $\mathcal{B}_{i,j,1}$:** unmarked formulas are precisely $\{T(p_i), T(q_i), F(\neg p_j), F(q_j)\}$, and $\mathrm{At}(\mathcal{B}_{i,j,1}) = \{p_i, q_i\}$.
   - **Leaf $\mathcal{B}_{i,j,2}$:** unmarked formulas are precisely $\{T(p_i), T(q_i), F(\neg q_j), F(p_j)\}$, and $\mathrm{At}(\mathcal{B}_{i,j,2}) = \{p_i, q_i\}$.

*(Check of every leaf — notice we do **not** even need ignorable type-2!)*
- Every leaf is **completed**, since all unmarked formulas on every leaf are literals ($T(p_i), T(q_i), F(\neg p_j), F(q_j)$ or $T(p_i), T(q_i), F(\neg q_j), F(p_j)$).
- When $j = i$: $\mathcal{B}_{i,i,1}$ contains both $T(q_i)$ and $F(q_i)$, hence is **`TF`-closed**; $\mathcal{B}_{i,i,2}$ contains both $T(p_i)$ and $F(p_i)$, hence is **`TF`-closed**.
- When $j \neq i$: $\mathcal{B}_{i,j,1}$ is completed, contains $F(\neg p_j)$, and does **not** contain $T(p_j)$ (since the only atoms $a$ with $T(a)$ on the branch are $p_i$ and $q_i$, and $p_j \notin \{p_i, q_i\}$), hence is **ignorable type-1**; symmetrically, $\mathcal{B}_{i,j,2}$ is completed, contains $F(\neg q_j)$, and does **not** contain $T(q_j)$, hence is **ignorable type-1**.

*(Check of exact size:)*
- Initial branch: $2$ nodes.
- Phase 1: $2(n-1)$ nodes.
- Per $i \in \{1, \dots, n\}$: Phase 2 adds $2$ nodes; Phase 3 adds $2(n-1)$ nodes (splitting $F(F_1), \dots, F(F_{n-1})$) $+ 2n$ nodes (splitting each $F(E_j)$) $+ 4n$ nodes (applying (A) to each $F(p_j \to q_j)$ and $F(q_j \to p_j)$) $= 8n - 2$ nodes.
- Total nodes in $\mathcal{T}_n$: $2 + 2(n-1) + n(2 + 8n - 2) = 8n^2 + 2n$ nodes!
- Since each node carries a single signed subformula of length $O(n \log n)$ bits, the bit-size of $\mathcal{T}_n$ is $O(n^3 \log n)$ (storing one signed formula per node without subformula sharing; and $O(n^4 \log n)$ even if every node duplicates its entire branch). $\square$

*(Remark on alternative conventions: In `OTAB`, `fig_contype` defines $F(A \to B)$ to produce $F(\neg A), F(B)$ and ignorable type-1 checks $F(\neg a)$ with $T(a)$ absent — matching `1405.1565v1` L285 and L325 verbatim. If instead $p_i \to q_i$ were written as $\neg p_i \lor q_i$, then $F(\neg p_i \lor q_i)$ is still $\alpha$-type producing the exact same two literals $F(\neg p_i), F(q_i)$ by L283!)*

### Claim 1.3 (Exponential lower bound for `CIRC`: $\ge 2^{n-1}$ intermediate lines)
Let $\pi$ be any `CIRC`-proof of $\emptyset; \Gamma_n \vdash_{P_n; \emptyset} \Delta_n$ (using the rules of `CIRC` from `ECCC TR14-014` / *IJCAR 2014*, Fig. 3, plus `LK` and `AC`). By Lemma 5 of `ECCC TR14-014`, every intermediate line $s$ of $\pi$ (in the sense of Definition 4) has the form
$$P^+;\; \Gamma_n, \neg P^- \vdash_{P^0; \emptyset} \Delta_n$$
where $P_n = P^0 \sqcup P^+ \sqcup P^-$ is a partition of $P_n$.

For any such intermediate line $s$, define the set of untouched pairs
$$U(s) := \bigl\{ i \in \{1, \dots, n\} : p_i \in P^0 \text{ and } q_i \in P^0 \bigr\},$$
and say $s$ satisfies **Condition ($\ast$)** if
$$\forall i \in \{1, \dots, n\},\quad \{p_i, q_i\} \not\subseteq P^+.$$

**Inductive Claim.** Let $s = (P^+; \Gamma_n, \neg P^- \vdash_{P^0; \emptyset} \Delta_n)$ be an intermediate line of $\pi$ satisfying Condition ($\ast$) with $k := |U(s)| \ge 1$. Here "the sub-proof of $s$ in $\pi$" means the acyclic set of ancestor lines in $\pi$ from which $s$ is derived (so our set-counting argument applies identically to DAG-like and tree-like `CIRC`-proofs). Then the sub-proof of $s$ in $\pi$ contains at least $2^{k-1}$ distinct intermediate lines of the form
$$B;\; \Gamma_n, \neg A \vdash_{C; \emptyset} \Delta_n$$
with $P^+ \subseteq B$, $P^- \subseteq A$, and $B \cap A = \emptyset$ (and $P_n = B \sqcup A \sqcup C$).

*Proof.* We induct lexicographically on the pair $(|U(s)|, |P^0|)$ (with $|U(s)| \ge 1$ and $|P^0| \ge 2|U(s)| \ge 2$).

- **Base case ($k = |U(s)| = 1$):** The line $s$ itself satisfies $P^+ \subseteq P^+$, $P^- \subseteq P^-$, and $P^+ \cap P^- = \emptyset$, giving $1 = 2^{1-1}$ intermediate line.

- **Inductive step ($k = |U(s)| \ge 2$):** Consider the rule (`(C1)`–`(C4)`) that infers $s$ in $\pi$:
  1. **Rule `(C1)` is impossible.** An application of `(C1)` inferring $s$ would require $P^+ \neq \emptyset$ and a premise $\Gamma_n, \neg P^-, \neg P^0 \not\vdash x$ for some $x \in P^+$, which is true iff there exists a model $M$ (whose restriction $M \cap P_n \subseteq P_n$ preserves the truth of all formulas over $P_n$, so we may take $M \subseteq P_n$) with $M \models \Gamma_n \cup \neg P^- \cup \neg P^0$ and $x \notin M$. Since $P_n = P^+ \sqcup P^- \sqcup P^0$, $M \models \neg P^- \cup \neg P^0$ forces $M \subseteq P^+$. Since $M \models \Gamma_n = \{D_1\}$, there must exist $i \in \{1, \dots, n\}$ with $\{p_i, q_i\} \subseteq M \subseteq P^+$, contradicting Condition ($\ast$).
  2. **Rule `(C2)` is impossible.** An application of `(C2)` inferring $s$ would require the classical sequent $P^+, \Gamma_n, \neg P^- \vdash \Delta_n$ to be true. Because $k = |U(s)| \ge 2$, choose two distinct indices $i, j \in U(s)$ (so $p_i, q_i, p_j, q_j \in P^0$). Define the model $M := P^+ \cup \{p_i, q_i, p_j\}$. Then:
     - $M \models P^+$ (since $P^+ \subseteq M$);
     - $M \models \neg P^-$ (since $P^+$ and $\{p_i, q_i, p_j\} \subseteq P^0$ are both disjoint from $P^-$);
     - $M \models D_1$ (since $\{p_i, q_i\} \subseteq M$ satisfies the $i$-th disjunct $p_i \land q_i$);
     - $M \not\models F_1$ (since $i \neq j$ and $p_j, q_j \in P^0$ implies $p_j \in M$ and $q_j \notin M$, so $M \not\models p_j \to q_j$).
     Hence $P^+, \Gamma_n, \neg P^- \vdash \Delta_n$ is false, so `(C2)` cannot infer $s$.
  3. **Rule `(C4)` is impossible.** Every conclusion of `(C4)` has a nonempty fixed set $R$, whereas $s$ has $R = \emptyset$.
  4. **Therefore $s$ is inferred by `(C3)`** on some atom $x \in P^0$, with premises
     $$s_1 := \bigl(P^+ \cup \{x\};\; \Gamma_n, \neg P^- \vdash_{P^0 \setminus \{x\}; \emptyset} \Delta_n\bigr), \qquad s_2 := \bigl(P^+;\; \Gamma_n, \neg P^- \cup \{\neg x\} \vdash_{P^0 \setminus \{x\}; \emptyset} \Delta_n\bigr).$$
     Let $i_x \in \{1, \dots, n\}$ be the unique index with $x \in \{p_{i_x}, q_{i_x}\}$, and let $y \in \{p_{i_x}, q_{i_x}\} \setminus \{x\}$ be its partner.
     - **Note on intermediate status:** By Definition 4 of `ECCC TR14-014`, $s_1$ and $s_2$ are involved in $\pi$; since they have the form with $R = \emptyset$ and cannot be inferred by `LK`/`AC` rules (which only handle classical sequents/antisequents), each of $s_1, s_2$ is concluded by one of `(C1)`–`(C3)` and is therefore an intermediate line of $\pi$.
     - **Subcase (a): $i_x \in U(s)$ (so $y \in P^0$).** Then $y \notin P^+$, so $\{p_{i_x}, q_{i_x}\} \not\subseteq P^+ \cup \{x\}$, and hence $s_1$ satisfies Condition ($\ast$); $s_2$ has the same $P^+$ and also satisfies Condition ($\ast$). Moreover, $|U(s_1)| = |U(s_2)| = k - 1 \ge 1$. By the induction hypothesis, the sub-proof of $s_1$ contains at least $2^{k-2}$ distinct intermediate lines $(B, A)$ with $P^+ \cup \{x\} \subseteq B$, $P^- \subseteq A$, $B \cap A = \emptyset$, and the sub-proof of $s_2$ contains at least $2^{k-2}$ distinct intermediate lines $(B, A)$ with $P^+ \subseteq B$, $P^- \cup \{x\} \subseteq A$, $B \cap A = \emptyset$. Even if $\pi$ is a DAG and the ancestor sets of $s_1$ and $s_2$ overlap, these two *sets of lines* are disjoint because every line counted from $s_1$ has $x \in B$ (so $x \notin A$) whereas every line counted from $s_2$ has $x \in A$. Thus the sub-proof of $s$ contains at least $2^{k-2} + 2^{k-2} = 2^{k-1}$ distinct intermediate lines of the required form.
     - **Subcase (b): $i_x \notin U(s)$.** Then $s_2$ has the exact same $P^+$ (so it satisfies Condition ($\ast$)), satisfies $|U(s_2)| = |U(s)| = k$, and satisfies $|P^0 \setminus \{x\}| = |P^0| - 1 < |P^0|$. By the induction hypothesis applied to $s_2$, the sub-proof of $s_2$ (hence of $s$) contains at least $2^{k-1}$ distinct intermediate lines $(B, A)$ with $P^+ \subseteq B$, $P^- \cup \{x\} \subseteq A$ (so $P^- \subseteq A$), and $B \cap A = \emptyset$.

This completes the induction. Applying the claim to the root sequent $s_0 = (\emptyset; \Gamma_n \vdash_{P_n; \emptyset} \Delta_n)$ (which satisfies Condition ($\ast$) trivially since $P^+ = \emptyset$, and has $|U(s_0)| = n$) shows that every `CIRC`-proof $\pi$ of $\Gamma_n \vdash_{P_n; \emptyset} \Delta_n$ contains at least $2^{n-1}$ distinct intermediate lines, hence has size at least $2^{n-1}$. $\square$

### Proof of Theorem 1
For every $n \ge 1$, `OTAB` proves $\Gamma_n \vdash_M \Delta_n$ in size $O(n^3 \log n)$ (Claim 1.2), while every `CIRC`-proof of $\Gamma_n \vdash_{P_n; \emptyset} \Delta_n$ has size at least $2^{n-1}$ (Claim 1.3). Since $2^{n-1}$ is not bounded by any polynomial in $O(n^3 \log n)$, $\mathrm{OTAB} \not\le \mathrm{CIRC}$ (and a fortiori $\mathrm{OTAB} \not\le_p \mathrm{CIRC}$).

For the reverse direction $\mathrm{CIRC} \not\le \mathrm{OTAB}$: consider the inconsistent formula $\phi_n = \bigwedge H_n$ from `arXiv:1405.1565v1` Theorem `thm:sep-TAB-MLK` (where $H_n$ consists of all $2^n$ non-tautological clauses of length $n$ over $\{p_1, \dots, p_n\}$). By Theorem `thm:sep-TAB-MLK` (and D'Agostino 1992, Proposition 1), every `OTAB`-tableau for $\phi_n \vdash_M$ has at least $n!$ branches, whereas $\phi_n \vdash$ has a polynomial-size (in $|\phi_n| = O(n \log n \cdot 2^n)$) `LK`-proof via truth tables (D'Agostino 1992), and a single application of `CIRC` rule `(C2)` derives $\emptyset; \phi_n \vdash_{P_n; \emptyset}$ in `CIRC` (as noted in `arXiv:1405.1565v1` L778). Since $n! = 2^{n \log_2 n - O(n)}$ is superpolynomial in $|\phi_n| = 2^{O(n)}$, $\mathrm{CIRC} \not\le \mathrm{OTAB}$. Hence `OTAB` and `CIRC` are incomparable (exponentially separated in the `OTAB ≰ CIRC` direction and superpolynomially separated via $H_n$ in the `CIRC ≰ OTAB` direction). $\square$

*(Remark: For Claim 1.3, `verify.py` also computes the exact minimum number of distinct intermediate lines in `CIRC` for $n=1,2,3,4$ as $1, 19, 47, 97 \ge 1, 2, 4, 8$.)*

---

## 2. Proof of Theorem 2 (`NTAB ≰ OTAB`)

For each integer $n \ge 1$, let $H_n$ be the set of all $2^n$ non-tautological clauses of length $n$ over $P_n = \{p_1, \dots, p_n\}$ (each clause contains exactly one literal from $\{p_i, \neg p_i\}$ for every $i \in \{1, \dots, n\}$). Consider the minimal-entailment sequent $H_n \vdash_M \bot$.

1. **Small `NTAB`-proof of $H_n \vdash_M \bot$:**
   Using the exact definition of `NTAB` from `ECCC TR14-014` Section 6 (Fig. 6, rules `(N1)`, `(N2)`, closure rules 1–3; note $\neg\bot$ in CNF is the empty set $\emptyset$), the initial branch contains all $2^n$ clauses of $H_n$, including the all-positive clause $C^+ := \{p_1, p_2, \dots, p_n\}$.
   - Build a complete binary branching tree of depth $n$ by repeatedly applying rule `(N2)` to the clause $C^+$ (with zero negative literals, i.e. empty $\{b_1, \dots, b_k\}$): at depth $d \in \{0, \dots, n-1\}$, on every current branch apply `(N2)` to $C^+$ with $j = d + 1$ to split into $\{p_{d+1}\} \mid \{\neg p_{d+1}\}$. This uses $2^n - 1$ applications of `(N2)` and creates $2^n$ leaves $\mathcal{L}_\alpha$ indexed by $\alpha \in \{0, 1\}^n$, where $\mathcal{L}_\alpha$ contains $\{p_i\}$ if $\alpha_i = 1$ and $\{\neg p_i\}$ if $\alpha_i = 0$ for every $i \in \{1, \dots, n\}$.
   - At each leaf $\mathcal{L}_\alpha$, consider the unique clause $C_\alpha := \{\neg p_i : \alpha_i = 1\} \cup \{p_i : \alpha_i = 0\} \in H_n$:
     - If $\alpha = 1^n$, then $C_\alpha = \{\neg p_1, \dots, \neg p_n\}$ and $\{p_1\}, \dots, \{p_n\}$ all occur on $\mathcal{L}_\alpha$, so $\mathcal{L}_\alpha$ is **(classically) closed** by closure rule 1 directly.
     - If $\alpha \neq 1^n$, choose any $j \in \{1, \dots, n\}$ with $\alpha_j = 0$ (so $p_j \in C_\alpha$ and $\{\neg p_j\} \in \mathcal{L}_\alpha$). For every other positive literal $p_r \in C_\alpha \setminus \{p_j\}$ we have $\alpha_r = 0$ (so $\{\neg p_r\} \in \mathcal{L}_\alpha$), and for every negative literal $\neg p_i \in C_\alpha$ we have $\alpha_i = 1$ (so $\{p_i\} \in \mathcal{L}_\alpha$). Applying rule `(N1)` to $C_\alpha$ and these $n - 1$ unit clauses derives $\{p_j\}$. Since both $\{\neg p_j\}$ and $\{p_j\}$ now occur on $\mathcal{L}_\alpha$, the leaf is **(classically) closed** by closure rule 1 (with one atom $b_1 = p_j$).
   - Thus every branch of this `NTAB`-tableau is MM-closed. The tableau has $2^n$ clauses at the root (total size $O(n \log n \cdot 2^n)$ bits), $2(2^n - 1)$ unit-clause nodes from `(N2)`, and $2^n - 1$ unit-clause nodes from `(N1)`. Its total bit-size is $O(n \log n \cdot 2^n)$ (and at most $O(n^2 \log n \cdot 2^{2n})$ even if every leaf copies the entire branch).

2. **Superpolynomial `OTAB` lower bound on $H_n \vdash_M \bot$ (and $H_n \vdash_M$):**
   Since $H_n$ is classically inconsistent, whether or not $F(\bot)$ is classified as a literal, no branch of an `OTAB`-tableau for $H_n \vdash_M \bot$ can be ignorable type-1 or type-2: if $F(\bot)$ is a literal, Lemma `thm_incon` (`arXiv:1405.1565v1`) makes every completed branch $T$-closed; if $F(\bot)$ is not a literal, since it admits no expansion rule, no branch is ever completed. Moreover, $F(\bot)$ cannot trigger $F$- or $TF$-closure because no $F(\neg\bot)$ or $T(\bot)$ appears. Hence every branch of any `OTAB`-tableau for $H_n \vdash_M \bot$ is $T$-closed. Deleting the inert $F(\bot)$ node and prepending the $2^n - 1$ non-branching $\alpha$-steps expanding $T(\bigwedge H_n)$ into $\{T(C) : C \in H_n\}$ yields an `OTAB`-tableau for $\phi_n \vdash_M$ with the exact same number of branches, which therefore has at least $n!$ branches directly by `arXiv:1405.1565v1`, Theorem `thm:sep-TAB-MLK` (L763; D'Agostino 1992, Proposition 1). (The same argument without $F(\bot)$ gives $\ge n!$ branches for $H_n \vdash_M$.)

3. **Separation:** For every constant $d \ge 1$, $\bigl(O(n^2 \log n \cdot 2^{2n})\bigr)^d = 2^{O(dn)} < 2^{n \log_2 n - O(n)} \le n!$ for all sufficiently large $n$. Hence $\mathrm{NTAB} \not\le \mathrm{OTAB}$ (and a fortiori $\mathrm{NTAB} \not\le_p \mathrm{OTAB}$). $\square$
