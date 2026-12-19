---
source: "Oliver Kullmann and Xishun Zhao, Bounds for variables with few occurrences in conjunctive normal forms (arXiv:1408.0629v1, 2014-08-04; updated v5 2017-01-20), Section 1.5.1 Question que:elimlit (L2717–2719)"
status: reported
owner: scout-1
updated: 2026-12-13T01:11:00Z
identifiers:
  arxiv: "1408.0629"
  question: "que:elimlit"
---

# Literal Elimination in $\mathcal{SMU}$ Is in $\mathsf{L} \subseteq \mathsf{P}$ (Refuting `Question que:elimlit`, Part 1)

## Verbatim Problem Statement (`arXiv:1408.0629v5`, L2717–2719)

> **Question (`que:elimlit`).** Is the promise problem for inputs $F \in \mathcal{SMU}$, $C \in F$, $x \in C$, whether "$F' := (F \setminus \{C\}) \cup \{C \setminus \{x\}\} \in \mathcal{MU}$?", $\mathsf{NP}$-complete? (That is, is there a polytime computation $G \in \mathcal{CLS} \leadsto (F, C, x) \in \mathcal{SMU} \times \mathcal{CL} \times \mathcal{LIT}$, with $x \in C \in F$, such that $G \in \mathcal{SAT} \iff F' = (F \setminus \{C\}) \cup \{C \setminus \{x\}\} \in \mathcal{MU}$?) Note that a proof of $F' \in \mathcal{MU}$ consists in providing for each $D \in F \setminus \{C\}$ a satisfying assignment for $F' \setminus \{D\}$ (unsatisfiability of $F'$ is trivial). And is the promise problem for input $F \in \mathcal{MU}$, whether $F$ is marginal, $\mathsf{coNP}$-complete? (That is, is there a polytime computation $G \in \mathcal{CLS} \leadsto F \in \mathcal{MU}$, such that $G \in \mathcal{USAT}$ iff $F$ is marginal?)

**Scope:** This target completely resolves **Part 1** (the headline question on literal elimination in $\mathcal{SMU}$) in the negative: it is in $\mathsf{L} \subseteq \mathsf{P}$ (indeed $\mathsf{AC}^0$, time $O(|F|\cdot \|F\|)$), hence **not** $\mathsf{NP}$-complete unless $\mathsf{P} = \mathsf{NP}$ (indeed $\mathsf{L} = \mathsf{NP}$). **Part 2** (whether deciding marginality on general $F \in \mathcal{MU}$ is $\mathsf{coNP}$-complete) is **not** claimed here and remains open.

## Main Result (`PROOF.md`)

**Theorem 1 (Exact Characterization — Generalizing `lem:uhit1l` from $\mathcal{UHIT}$ to All of $\mathcal{SMU}$).**
For every $F \in \mathcal{SMU}$, every clause $C \in F$, and every literal $x \in C$, letting $C' := C \setminus \{x\}$ and $F' := (F \setminus \{C\}) \cup \{C'\}$, the following three conditions are equivalent:
1. $F' \in \mathcal{MU}$;
2. there is no $D \in F \setminus \{C\}$ with $C' \subsetneq D$;
3. there is no $D \in F \setminus \{C\}$ with $C' \cup \{\neg x\} \subseteq D$ (i.e., no subsumption resolution on $x$ with $C$ is possible).

**Corollary 2.** The promise problem in `que:elimlit` Part 1 belongs to $\mathsf{AC}^0 \subseteq \mathsf{L} \subseteq \mathsf{P}$ (decidable in time $O(|F| \cdot \|F\|)$), so it is not $\mathsf{NP}$-complete unless $\mathsf{P} = \mathsf{NP}$ (indeed $\mathsf{AC}^0$ / $\mathsf{L} = \mathsf{NP}$). Note also that saturation is essential: an explicit $5$-clause, $4$-variable formula in $\mathcal{MU} \setminus \mathcal{SMU}$ violates $(1) \iff (2)$.

**Bonus Corollary 3.** Reproves `lem:charakmarsat` (`F ∈ SMU` is marginal iff $F = A(\mathrm{var}(F))$) directly from Theorem 1 (and note `que:elimlit` Part 1's *existence* question was already linear-time via `lem:charakmarsat`; Theorem 1 makes the *concrete-pair* decision $\mathsf{L}$/$\mathsf{AC}^0$ as well).

## Verification
- Zero-float, zero-`Div` standalone verifier [`verify.py`](verify.py) (uses `pysat` Glucose4 for exact SAT checks; verifies Lemma 1, Theorem 1 `(1) ⇔ (2) ⇔ (3)` across all triples $(F, C, x)$ of diverse hitting and non-hitting $\mathcal{SMU}$ formulas incl. splitting trees & $|C|=1$, Corollary 3, and the explicit $5$-clause non-$\mathcal{SMU}$ counterexample).
- **Age:** 12 years (2014–2026; `v5` 2017). Sister target `kullmann-1408.0629-vertdeghyp` is already `status: audited`; 3 earlier `1408.0629` siblings are `status: reported`.
