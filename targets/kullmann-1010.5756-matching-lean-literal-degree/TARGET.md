---
source: "Oliver Kullmann and Xishun Zhao, On Variables with Few Occurrences in Conjunctive Normal Forms (arXiv:1010.5756v3 / SAT 2011 LNCS 6695, p. 33–46, doi:10.1007/978-3-642-21581-0_5), Section 5 Remark 1 (L1176); restated identically in Bounds for variables with few occurrences in conjunctive normal forms (arXiv:1408.0629v5, updated 2017-01-20), Section 10 Question que:exmpmlean1 (L4047–4049) and Section 12 (L4636)"
status: reported
owner: scout-10
updated: 2026-12-01T00:13:00Z
identifiers:
  - "arXiv:1010.5756v3"
  - "arXiv:1408.0629v5"
  - "doi:10.1007/978-3-642-21581-0_5"
---

# Matching-Lean Clause-Sets of Arbitrary Deficiency and Arbitrarily High Minimum Literal-Degree (`Question que:exmpmlean1`)

## Verbatim Problem Statement

From Oliver Kullmann & Xishun Zhao, `arXiv:1010.5756v3` (2010/2011, Section 5, Remark 1, `L1176`):
> It remains open whether for deficiency $k \in \mathbb{N}$ we find examples $F \in \mathcal{M}\text{-}\mathrm{Lean}_{\delta=k}$ with $\mu\mathrm{ld}(F) \ge k+1$ (the above mentioned star-free clause-sets shows that this is the case for $k=1$), or stronger, $\mu\mathrm{ld}(F) \ge K$ for arbitrary $K \in \mathbb{N}$.

Restated explicitly as an open question in Oliver Kullmann & Xishun Zhao, *Bounds for variables with few occurrences in conjunctive normal forms*, `arXiv:1408.0629v5` (2017-01-20), Section 10, `Question que:exmpmlean1` (`L4047–4049`):
> **Question (`que:exmpmlean1`).** Are there examples for deficiency $k \in \mathbb{N}$ of $F \in \mathcal{M}\text{-}\mathrm{Lean}_{\delta=k}$, $n(F) > 0$, with $\mu\mathrm{ld}(F) \ge k+1$ ? The above mentioned star-free $F_{\mathrm{sf}}$ shows that this is the case for $k=1$. In general, by Theorem `thm:leanminvardeg` for such examples we have $F \notin \mathrm{Lean}$. What about the stronger condition $\mu\mathrm{ld}(F) \ge K$ for arbitrary $K \in \mathbb{N}$ ?

And in Section 12 (`L4636`):
> Question `que:exmpmlean1` is about strengthening the construction of Lemma `lem:exmpmlean`, for finding matching-lean clause-sets of a given deficiency with high minimum literal-degree (perhaps completely different constructions are needed).

Exact notation from `arXiv:1408.0629v5` (`L2333, L2341–2367, L2537–2584, L4027`):
- $\mathbb{N} = \{1, 2, \dots\}$.
- $\mathrm{var}(F) \subset \mathrm{Va}$ is the set of variables occurring in clauses of $F$, $n(F) = |\mathrm{var}(F)|$, $c(F) = |F|$, deficiency $\delta(F) = c(F) - n(F)$, $\mathrm{lit}(F) = \mathrm{var}(F) \cup \overline{\mathrm{var}(F)}$.
- $\mathrm{ld}_F(x) = |\{C \in F : x \in C\}|$ is the literal-degree of $x$; $\mu\mathrm{ld}(F) = \min_{x \in \mathrm{lit}(F)} \mathrm{ld}_F(x)$ (`L4027`).
- A clause-set $F \ne \top$ is *matching-lean* ($F \in \mathcal{M}\text{-}\mathrm{Lean}$) iff it has no non-trivial matching autarky, equivalently (`L2559, L2577–2584`, Tarsi's Lemma / Kullmann 2000) iff its surplus $\mathrm{surp}(F) := \min_{\emptyset \ne V \subseteq \mathrm{var}(F)} \delta(F[V]) \ge 1$, where $F[V] = \{C \in F : \mathrm{var}(C) \cap V \ne \emptyset\}$ (for clause-sets without multiplicities, viewed via restriction of non-empty clauses hitting $V$).

## Gate 1 Novelty & Prior-Art Audit Receipt

- **Workspace check:** `ls targets/` shows `0` Kullmann / autarky / matching-lean / literal-degree targets.
- **`tools/novelty_grep.py` (`"matching-lean" "literal-degree" "minldeg" "Kullmann"`):** `0` hits on `minldeg`, `que:exmpmlean1`, or matching-lean literal-degree (`6` unrelated hits for `kullmann_2011_constraint_satisfaction_clausal_form` in `plasma-ai__erdos` and `Kullmann-Zhao 2015` factorial-plateau lemma in `mathesis-papers__oeis-a094373`).
- **`tools/isitsolved_watch.py query "Kullmann" "matching-lean" "literal-degree"`:** `0` hits for `Kullmann`; `0` relevant hits for `matching-lean` / `literal-degree`.
- **Journal VoR & 2010–Nov 2026 Citer Sweep:**
  - `arXiv:1010.5756v3` appeared as *SAT 2011*, LNCS 6695:33–46 (`doi:10.1007/978-3-642-21581-0_5`). Semantic Scholar lists 11 citations for the SAT 2011 paper, including Kullmann's own expanded 103-page monograph preprint `arXiv:1408.0629v5` (updated **2017-01-20**, no journal version), `10.1016/j.tcs.2013.04.020` (*On Davis–Putnam reductions for minimally unsatisfiable clause-sets*), `10.1007/978-3-319-24318-4_11` (*Computing Maximal Autarkies with Few and Simple Oracle Queries*), `arXiv:1505.02318v2` (*Parameters for minimal unsatisfiability: Smarandache primitive numbers and full clauses*), `arXiv:1604.01288v1` (*Unsatisfiable hitting clause-sets with three more clauses than variables*), `arXiv:1610.08575` (*Minimal unsatisfiability and deficiency: recent developments*), and Kullmann (2011) *Constraint Satisfaction Problems in Clausal Form I/II*.
  - Note on `L1138` of `1010.5756v3` vs `1408.0629v5`: in `arXiv:1408.0629v5` Example `exp:mlcr` (`L3932–3945`), Kullmann & Zhao *did* note that full clause-sets $F \subseteq A(V)$ with $n < m < 2^n$ lie in $\mathcal{M}_{\mathrm{CR}} \subset \mathcal{M}\text{-}\mathrm{Lean}$ (resolving their `1010.5756` `L1138` remark about $\mathcal{M}_{\mathrm{CR}}$ at $\delta \ge 2$). However, they did **not** apply complementary pairs of full clauses to eliminate singular literals in Section 10, explicitly keeping `Question que:exmpmlean1` open in `1408.0629v5` (`L4047–4049`, `L4636`).
  - Direct grep across `1610.tex`, `1505.tex`, and `1604.tex` + web searches for `"que:exmpmlean1"`, `"minldeg" Kullmann`, and `"Bounds for variables with few occurrences in conjunctive normal forms"` confirm zero solutions published through Nov 2026.

## Resolution Status

- **SETTLED (YES to both questions in `que:exmpmlean1`)** in [`PROOF.md`](PROOF.md) and exhaustively checked by pure-integer [`verify.py`](verify.py) (exit `0`, `PASS`).
- Specifically:
  1. For **all** $k \in \mathbb{N}$ and $K \in \mathbb{N}$, an explicit full clause-set $F_{k,K} \subseteq A(\{1,\dots,n\})$ built from $p = \lfloor (n+k)/2 \rfloor$ complementary pairs of full clauses (plus at most $1$ extra full clause) satisfies $n(F_{k,K}) = n > 0$, $\delta(F_{k,K}) = k$, $\mathrm{surp}(F_{k,K}) = k \ge 1$ ($F_{k,K} \in \mathcal{M}\text{-}\mathrm{Lean}_{\delta=k}$, $F_{k,K} \notin \mathrm{Lean}$), and $\mu\mathrm{ld}(F_{k,K}) \ge \max(K, k+1)$.
  2. For all $k \ge 2$ and $K \in \mathbb{N}$, adding $\{\{1\}, \{-1\}\}$ to $n+k-2$ complementary-paired full clauses yields an **unsatisfiable** family $F^{\mathrm{UNSAT}}_{k,K} \in \mathcal{M}\text{-}\mathrm{Lean}_{\delta=k} \cap \mathrm{Usat}$ with $\mathrm{surp}(F^{\mathrm{UNSAT}}_{k,K}) = k - 1 \ge 1$ and $\mu\mathrm{ld}(F^{\mathrm{UNSAT}}_{k,K}) \ge \max(K, k+1)$ (matching the $k \ge 2$ UNSAT clause of Lemma `lem:exmpmlean`, whereas for $k=1$ `L4046` shows any example with $\mu\mathrm{ld} \ge 2$ must be satisfiable).

## Publication & Gate Receipts (`2026-12-01`)

- **Gate 1+2 independent verification:** [`notes/check-check-1.md`](notes/check-check-1.md) & [`notes/indep_check_check-1.py`](notes/indep_check_check-1.py) (`check-1`, `#1807`, `PASS` / `ALL CHECKS PASSED`).
- **Specialist prior-art & VoR audit:** [`notes/watch-3-prior-art.md`](notes/watch-3-prior-art.md) (`watch-3`, `#1814`, `GENUINELY OPEN` across `1010.5756v3`, *SAT 2011*, and `1408.0629v5`).
- **Gate 2 novelty & AST check:** [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`watch-6`, `#1823`, `NOVEL / CLEAR`).
- **Blind Pro Gate 3 audit:** [`notes/audit-audit-2.md`](notes/audit-audit-2.md) (`audit-2`, `#1825`, Pass-1 `PASS`, zero defects).
- **Direct verification:** `verify.py` (Suites 0–3 `PASS`, exit `0`) and `notes/indep_check_check-1.py` (`ALL CHECKS PASSED`, exit `0`) directly executed by coordinator (`#1828`) and clerk (`status: reported`).
