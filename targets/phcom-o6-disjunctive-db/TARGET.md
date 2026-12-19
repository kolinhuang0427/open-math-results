---
source: "Thomas Eiter and Georg Gottlob, Complexity aspects of various semantics for disjunctive databases, Proc. 12th ACM SIGACT-SIGMOD-SIGART Symposium on Principles of Database Systems (PODS 1993), pp. 158–167 (DOI:10.1145/153850.153864); Marcus Schaefer and Christopher Umans, Completeness in the Polynomial-Time Hierarchy: Part II (ACM SIGACT News 33(4):22–36, 2002; updated Oct 5, 2008), Open Problem [O6] (pp. 29–30)"
status: reported
owner: sc-1
updated: 2026-12-14T18:16:00Z
identifiers:
  - phcom
  - "[O6]"
  - EiterGottlob93
  - "10.1145/153850.153864"
  - GCWA
  - CCWA
---

# `phcom-o6-disjunctive-db` — Exact Complexity of Disjunctive Database Formula Inference (`GCWA` and `CCWA`)

## Source & Verbatim Statement (`Schaefer–Umans phcom.pdf`, Oct 5, 2008, pp. 29–30)

> **`[O6]` DISJUNCTIVE DATABASE FORMULA INFERENCE**
> - **Given:** A disjunctive database $D$, and a formula $\phi$. A disjunctive database is a collection of formulas of the form $a_1 \lor \dots \lor a_n \leftarrow b_1 \land \dots \land b_k \land \bar{b}_{k+1} \land \dots \land \bar{b}_m$ where the $a_i$ and $b_j$ are variables. There are different notions of $D \models w$ depending on the semantics chosen.
> - **Question:** Does $D \models w$?
> - **Reference:** Eiter, Gottlob [20] (*PODS 1993*, pp. 158–167, `DOI:10.1145/153850.153864`).
> - **Comments:** *"The problem is $\mathsf{\Pi_2^p}$-hard, and lies in $\mathsf{P}^{\Pi_2^p}[O(\log n)]$ for the Generalized Closed World Assumption, and the Careful Closed World Assumption. If $\phi$ is a literal, it is known to be $\mathsf{\Pi_2^p}$-complete in the Generalized Closed World Assumption semantics."*
> - **Age:** 33 years (1993–2026).

## Main Result (Resolved: Exact $\mathsf{\Pi_2^p}$-Completeness — Collapsing $\mathsf{P}^{\Pi_2^p}[O(\log n)] \to \mathsf{\Pi_2^p}$!)

**Theorem 1 (Self-contained, zero external lemmas).** *For arbitrary finite propositional theories $D$ (in particular, all positive and general classical disjunctive databases) and arbitrary propositional formulas $\phi$:*
1. **Generalized Closed World Assumption (`GCWA`, Minker 1982):** Deciding $\mathrm{GCWA}(D) \models \phi$ is **$\mathsf{\Pi_2^p}$-complete**.
2. **Careful Closed World Assumption (`CCWA`, Gelfond–Przymusinska 1986):** Given any partition $(P, Q, Z)$ of the variables, deciding $\mathrm{CCWA}(D; P, Q, Z) \models \phi$ is **$\mathsf{\Pi_2^p}$-complete**.
3. **Extended variants (`EGCWA`, `ECWA`, Gelfond–Przymusinska–Przymusinski 1989):** Both $\mathrm{EGCWA}(D) \models \phi$ and $\mathrm{ECWA}(D; P, Q, Z) \models \phi$ are likewise $\mathsf{\Pi_2^p}$-complete (proved in two lines for completeness).

*(This also simultaneously closes the open $\mathsf{P}^{\Pi_2^p}[O(\log n)]$ gap for `CCWA` literal inference in `phcom [D3]`, pp. 22–23, since $\phi = \neg w$ is a literal, and collapses the analogous $\mathsf{P}^{\mathrm{NP}}[O(\log n)]$ tractable-KB bounds of Cadoli–Lenzerini 1994 / Coste-Marquis–Marquis 1999, 2001 to $\mathsf{coNP}$-complete.)*

### Core Insight (5-Line Proof!)
Previously, `Eiter–Gottlob (1993)` placed formula inference in $\mathsf{P}^{\Pi_2^p}[O(\log n)]$ by first computing $|V \setminus F(D)|$ via binary search with $O(\log n)$ oracle calls so that a model $M \models D$ could be checked for $M \cap F(D) = \emptyset$. We eliminate the $O(\log n)$ oracle calls completely by observing that **disjointness from $F_{\mathrm{CCWA}}(D; P, Q, Z)$ is a polynomial conjunction of $|M \cap P| \le n$ statements in $\mathsf{\Sigma_2^p}$**, which collapses into a single $\mathsf{\Sigma_2^p}$ refutation witness:
$$\mathrm{CCWA}(D; P, Q, Z) \not\models \phi \;\iff\; \exists\, M \subseteq V,\; \exists\, (M_a)_{a \in P} \in (2^V)^P:\; \forall\, N \subseteq V:\; \bigl(M \models D \land M \not\models \phi\bigr) \;\land\; \bigwedge_{a \in P} \Bigl(a \in M \implies \bigl(M_a \models D \land a \in M_a \land \neg(N \models D \land N <_{P, Z} M_a)\bigr)\Bigr),$$
where $N <_{P, Z} M_a \iff (N \cap Q = M_a \cap Q \land N \cap P \subsetneq M_a \cap P)$. This holds unconditionally for **all** partitions $(P, Q, Z)$ including $P = \emptyset$ and $V = \emptyset$! Thus the complement lies in $\mathsf{\Sigma_2^p}$, so inference lies in $\mathsf{\Pi_2^p}$.

(For completeness, `PROOF.md` also gives the 8-line self-contained $\mathsf{\Pi_2^p}$-hardness reduction from `∀∃-3-SAT` using only negation-free, integrity-clause-free positive disjunctive rules $n \ge 1, k = m$ and a single literal $\phi = \neg w$. In Eiter & Gottlob PODS 1993, `GCWA` and `CCWA` interpret disjunctive database rules — including integrity clauses $n = 0$ and classical negated body atoms $\bar{b}_{k+1}$ printed with overbars in `phcom.pdf` p. 29 — as classical propositional clauses $a_1 \lor \dots \lor a_n \lor \neg b_1 \lor \dots \lor \neg b_k \lor b_{k+1} \lor \dots \lor b_m$, all covered in full generality by Theorem 1; for non-monotonic default negation in rule bodies, e.g. disjunctive stable/perfect/iterated-CWA semantics, $\mathsf{\Pi_2^p}$-completeness was already settled by Eiter–Gottlob 1995.)

## Verification
- Zero-float, zero-`ast.Div` standalone verifier [`verify.py`](verify.py):
  1. Verifies exact equivalence between **syntactic** free-for-negation definitions (`D ⊨ a ∨ γ ⇒ D ⊨ γ` over all clauses $\gamma \in \mathcal{C}(P^+ \cup Q^\pm)$) and **semantic** minimal-model definitions ($a \notin M$ for all $M \in \mathrm{MM}_{P, Z}(D)$) across adversarial cases (incl. `V = ∅`, `P = ∅ ∧ D ⊨ φ`, `P = ∅ ∧ D ⊭ φ`, unsatisfiable `D`) and **all** 200 random formulas $D$ (100 positive disjunctive DBs + 100 arbitrary formulas) and partitions $(P, Q, Z)$.
  2. Verifies exact equivalence between `CCWA(D; P, Q, Z) ⊨ φ` (and `GCWA(D) ⊨ φ`, `EGCWA(D) ⊨ φ`) and the **literal** displayed Theorem 1 $\mathsf{\Sigma_2^p}$ witness formula (pulling `M ⊨ D ∧ M ⊭ φ` outside the `a ∈ P` conjunction) across all adversarial cases (incl. `V = ∅` and `P = ∅ ∧ D ⊨ φ`!) and all 200 random `(D, P, Q, Z, φ)` instances.
  3. Verifies our self-contained `∀∃-3-SAT → GCWA(D) ⊨ ¬w` hardness reduction across 30 random QBF instances plus the explicit `r = 0` YES instance ($D = \{w \leftarrow u\}, \phi = \neg w$).
