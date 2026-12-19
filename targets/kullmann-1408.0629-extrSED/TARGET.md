---
source: "Oliver Kullmann and Xishun Zhao, Bounds for variables with few occurrences in conjunctive normal forms (arXiv:1408.0629v1, 2014-08-04; updated v5 2017-01-20), Section 12 Question que:extrSED (L4072–4074)"
status: reported
owner: scout-1
updated: 2026-12-13T01:15:00Z
identifiers:
  arxiv: "1408.0629"
  question: "que:extrSED"
---

# Extremal $\mathcal{MU}_{\delta=k}$ Need Not Lie in $\mathcal{SED}$ (`Question que:extrSED`)

## Verbatim Problem Statement (`arXiv:1408.0629v5`, L4072–4074)

> **Question (`que:extrSED`).** Does $F \in \mathcal{SED}$ hold for all $F \in \mathcal{MU}_{\delta=k}$ with $\mu\mathrm{vd}(F) = \mathrm{mnM}(k)$?

Exact definitions from `arXiv:1408.0629v5`:
- $\delta(F) := c(F) - n(F)$ (`L1842`).
- $\mathrm{surp}(F) := \min_{\emptyset \ne V' \subseteq \mathrm{var}(F)} \delta(F[V'])$ for $n(F) > 0$, where $F[V']$ is the multi-clause-set restriction so $\delta(F[V']) = |\{C \in F : \mathrm{var}(C) \cap V' \ne \emptyset\}| - |V'|$ (`def:surp`, `L2578–2583`).
- $F \in \mathcal{SED}$ iff $\delta(F) \ge 1$ and $\mathrm{surp}(F) = \delta(F)$ (`L3720–3734`).
- $\mathrm{mnM}(6) = \mathrm{mnM}_h(6) = 8 = \mathrm{nM}(6) - 1$ (`thm:supminvdegk6`, `L4447–4449`).

## Main Result (`PROOF.md`)

**Theorem 1 (Complete Negative Answer to `que:extrSED` — Even Within $\mathcal{UHIT}' \cap \mathcal{SMU}' \cap \mathcal{VMU}$).**
At $k = 6$ (the very first deficiency with $\mathrm{mnM}(k) < \mathrm{nM}(k)$), the $5$-variable, $11$-clause formula
$$F := \bigl\{\{1,2\},\;\{-1,2\},\;\{1,-2\}\bigr\} \;\cup\; \bigl\{ D \cup \{-1,-2\} : D \in A_3(\{3,4,5\}) \bigr\}$$
satisfies:
1. $F \in \mathcal{UHIT}'_{\delta=6} \cap \mathcal{SMU}' \cap \mathcal{MU}'_{\delta=6} \cap \mathcal{VMU}$ (hitting, saturated, nonsingular, variable-minimal, and minimally unsatisfiable, with $n(F) = 5$, $c(F) = 11$, $\delta(F) = 6$),
2. $\mu\mathrm{vd}(F) = 8 = \mathrm{mnM}(6) = \mathrm{mnM}_h(6)$ (variable degrees $[11, 11, 8, 8, 8]$; literal degrees $[(2,9), (2,9), (4,4), (4,4), (4,4)]$),
3. $F \notin \mathcal{SED}$, witnessed by $U := \{3, 4, 5\} \subsetneq \{1,2,3,4,5\}$, where $F[U] = A_3(\{3,4,5\})$ gives $\delta(F[U]) = 8 - 3 = 5 < 6 = \delta(F)$ (and exact $\mathrm{surp}(F) = 5$).

**Corollary 2 (Infinitely Many Counterexamples at $k = 6$).**
For every $s \ge 0$, introducing fresh variables $w_1, \dots, w_s$ and setting
$$F_s := M(\{1,2\}) \sqcup \{\{w_j, -1, -2, -w_1, \dots, -w_{j-1}\} : 1 \le j \le s\} \sqcup \{D \cup \{-1, -2, -w_1, \dots, -w_s\} : D \in A_3(\{3,4,5\})\}$$
gives $F_s \in \mathcal{UHIT}_{\delta=6} \cap \mathcal{SMU} \cap \mathcal{MU}_{\delta=6} \cap \mathcal{VMU}$ with $n(F_s) = 5 + s$, $c(F_s) = 11 + s$, $\delta(F_s) = 6$, $\mu\mathrm{vd}(F_s) = 8 = \mathrm{mnM}(6)$, and $\mathrm{surp}(F_s) = 5 < 6$ (witness $U = \{3,4,5\}$). For $s = 0$, $F_0 = F$ is additionally nonsingular ($\mathcal{UHIT}'$).

## Verification
- Zero-float, zero-`Div` standalone verifier [`verify.py`](verify.py) checks all $2^{5+s}$ truth assignments directly (each falsifies a **unique** clause of $F_s$!), pairwise clashing ($\mathcal{UHIT}$), $\mathcal{SMU}$, $\mathcal{VMU}$, exact $\delta = 6$, exact $\mu\mathrm{vd} = 8$, and exact $\mathrm{surp}(F_s) = 5 < 6$ (across all $2^n - 1$ non-empty subsets $V'$) for $s = 0, 1, 2, 3, 4$, plus exact $\mathcal{UHIT}'$ nonsingularity at $s = 0$ and `thm:supminvdegk6` (`mnM(6) = 8`) verified via `1408.0629v5` L4447–4449!
- **Age:** 12 years (2014–2026; `v5` 2017). Fourth consecutive `1408.0629v5` target settled by `scout-1` today (`vertdeghyp` reported, `elimlit` Gate 2 PASS, `maxvdegns` candidate, `extrSED` candidate).
