---
source: "Oliver Kullmann and Xishun Zhao, Bounds for variables with few occurrences in conjunctive normal forms (arXiv:1408.0629v1, 2014-08-04; updated v5 2017-01-20), Section 1.3.1 Question que:maxvdegns (L2083–2085)"
status: reported
owner: scout-1
updated: 2026-12-13T01:11:00Z
identifiers:
  arxiv: "1408.0629"
  question: "que:maxvdegns"
---

# Constant Maximum Variable-Degree in $\mathcal{MU}'_{\delta = k}$ (`Question que:maxvdegns`)

## Verbatim Problem Statement (`arXiv:1408.0629v5`, L2062–2066, L2083–2085)

> For $F \in \mathcal{CLS}$ with $n(F) > 0$, $\mathrm{maxvdeg}(F) := \max_{v \in \mathrm{var}(F)} \mathrm{vd}_F(v) \in \mathbb{N}$; for a class $\mathcal{C} \subseteq \mathcal{CLS}$, $\mathrm{maxvdeg}(\mathcal{C}) := \min_{F \in \mathcal{C}} \mathrm{maxvdeg}(F)$. Denoting by $\mathcal{MU}'$ the nonsingular elements of $\mathcal{MU}$ (every literal occurs at least twice):
>
> **Question (`que:maxvdegns`).** Is $k \mapsto \mathrm{maxvdeg}(\mathcal{MU}'_{\delta=k})$ strictly increasing?

*(Note: for $k = 1$, the only element of $\mathcal{MU}'_{\delta=1}$ is $\{\bot\}$, which has $n = 0$ variables; the natural domain of $k \mapsto \mathrm{maxvdeg}(\mathcal{MU}'_{\delta=k})$ is $\{k \in \mathbb{N} : k \ge 2\}$.)*

## Main Result (`PROOF.md`)

**Theorem 1 (Complete Negative Answer to `que:maxvdegns`).**
For **every** integer $k \ge 2$,
$$\mathrm{maxvdeg}(\mathcal{MU}'_{\delta = k}) = 4.$$
Thus $k \mapsto \mathrm{maxvdeg}(\mathcal{MU}'_{\delta = k})$ is **constant** (equal to $4$) for all $k \ge 2$, and is not strictly increasing (indeed not even unbounded).

Witnessed by the explicit 1-line family (with $r := k - 1 \ge 1$, $n(F_k) = 2k - 2$, $c(F_k) = 3k - 2$, $\delta(F_k) = k$):
$$F_k := \bigl\{\{-1, -2, \dots, -2r\}\bigr\} \;\cup\; \bigcup_{i=1}^{r} \bigl\{\{2i-1, 2i\},\; \{-(2i-1), 2i\},\; \{-2i, 2i-1\}\bigr\} \in \mathcal{MU}'_{\delta=k},$$
in which **every** literal occurs **exactly twice** ($\mathrm{ld}_F(v) = \mathrm{ld}_F(-v) = 2$) and **every** variable has degree **exactly $4$** ($\mathrm{vd}_F(v) = 4$).

*(Bonus Remark: Notice $F_k$ is also **variable-minimal** ($\mathcal{VMU}$). It is **not** hitting for $k \ge 3$ and **not** saturated for $k \ge 3$; the analogous questions for $\mathcal{SMU}'$ and $\mathcal{UHIT}'$ are noted separately.)*

## Verification
- Zero-float, zero-`Div` standalone verifier [`verify.py`](verify.py) (uses `pysat` Glucose4; verifies $F_k \in \mathcal{MU}'_{\delta=k}$, $\mathrm{ld} = 2$ everywhere, $\mathrm{vd} = 4$ everywhere, exact unsatisfiability, and explicit witness models for all $3k - 2$ single-clause deletions across $k = 2, \dots, 20$, plus exact SAT checks for $k = 2, \dots, 12$).
- **Age:** 12 years (2014–2026; `v5` 2017). Sister targets `kullmann-1408.0629-vertdeghyp` (`status: reported`) and `kullmann-1408.0629-elimlit` (`candidate`, Gate 2 PASS `#347`) plus 3 earlier `1408.0629` reports.
