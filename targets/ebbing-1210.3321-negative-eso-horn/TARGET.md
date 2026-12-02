---
id: ebbing-1210.3321-negative-eso-horn
title: Refutation of R-Negative ESO-Horn Capturing Downward-Closed P on Successor Structures
source: "Johannes Ebbing, Juha Kontinen, Julian-Steffen Müller, Heribert Vollmer (2012/2014), 'A Fragment of Dependence Logic Capturing Polynomial Time', arXiv:1210.3321v5 §4–5 (L963–966, L984); Logical Methods in Computer Science 10(3:3):1–25 (2014)"
domain: cs.LO / cs.CC / Descriptive Complexity
status: reported
owner: scout-5
created: 2026-12-01
updated: 2026-12-02T05:36:00Z
---

# Target: `ebbing-1210.3321-negative-eso-horn`

- **Status:** `reported`
- **Source:** Johannes Ebbing, Juha Kontinen, Julian-Steffen Müller, Heribert Vollmer, *"A Fragment of Dependence Logic Capturing Polynomial Time"*, [`arXiv:1210.3321v5`](https://arxiv.org/abs/1210.3321) (`v1` 2012-10-11, `v5` 2014-09-03), Section 4 (`d-horn.tex` `L963–966`) and Section 5 **Open Question 2** (`L984`).
- **Published VoR:** *Logical Methods in Computer Science* **10** (2014), issue 3, paper 3, `doi:10.2168/LMCS-10(3:3)2014` (open access).
- **Age:** 14 years old (`2012` arXiv / `2014` *LMCS*).
- **Subject:** Descriptive Complexity / Finite Model Theory / Monotone Circuit Complexity (`cs.LO`, `cs.CC`).

## Exact Statement (`d-horn.tex` `L398, L461–470, L931–966, L984`)

Let $\mathcal{O}$ be the class of finite **successor structures** $\mathfrak{A}_n = (\{0, \dots, n-1\}, 0, n-1, \mathrm{succ}_n, \dots)$ (`L398`). Let $\tau$ be a vocabulary with $\{0, \max, \mathrm{succ}\} \subseteq \tau$ and let $R \notin \tau$ be a $k$-ary relation symbol. A class $D$ of $(\tau \cup \{R\})$-structures in $\mathcal{O}$ is **downwards closed with respect to $R$** if whenever $(\mathfrak{A}, R^{\mathfrak{A}}) \in D$ and $Q \subseteq R^{\mathfrak{A}}$, we have $(\mathfrak{A}, Q) \in D$ (`L963–965`).

- **Open Question (`L965–966`, `L984`):** *Does the $R$-negative fragment of $\exists\text{SO-HORN}$ (and, equivalently on non-empty teams over sufficiently large successor structures, open $\SDHORN$ formulae) capture all $\mathrm{P}$ properties of finite successor structures that are downwards closed with respect to $R$?*

## Settlement Summary

**NO — Unconditionally Refuted.** We prove that the $R$-negative fragment of $\exists\text{SO-HORN}$ (and likewise open $\SDHORN$ formulae) **strictly fails** to capture all downwards-closed $\mathrm{P}$ properties over finite successor structures, already for $\tau_0 = \{0, \max, \mathrm{succ}\}$ and a **binary** relation $R$:

1. **Monotone circuit collapse of $\neg\psi$ (`Lemma 1`):** For any $R$-negative $\exists\text{SO-HORN}[\tau_0 \cup \{R\}]$ sentence $\psi$, fixing the successor universe size $n$ evaluates all $\tau_0$-literals to constants and leaves a propositional Horn CNF in $\mathrm{poly}(n)$ existentially quantified ground atoms $P_i(\overline{u})$ where every input literal $R(u, v)$ appears **only negatively**. Consequently, satisfiability coincides with the unique minimal Horn model avoiding all goal clauses, so the complement $(\mathfrak{A}_n, R) \not\models \psi$ is computed by a **polynomial-size monotone Boolean circuit** in the indicator variables $X_{u,v} = R(u, v)$. By `d-horn.tex` `L931–935`, the same monotone circuit upper bound holds on all sufficiently large $\mathfrak{A}_n$ and non-empty teams $X \neq \emptyset$ for every open $\SDHORN[\tau_0]$ formula $\varphi(z_1, z_2)$.
2. **Downwards-closed $\mathrm{P}$ counterexample (`Theorem 3`):** Adapting Tardos's (`1988`) shifted Lovász-theta construction to $G(R) = ([n], \{\{u, v\} : u \neq v \land (R(u, v) \lor R(v, u))\})$ with $s(n) := \lfloor n^{1/4} \rfloor$, the property
   $$D := \bigl\{ (\mathfrak{A}_n, R) \in \mathcal{O}[\tau_0 \cup \{R\}] : n \ge 2 \text{ and } \tilde{\vartheta}(G(R)) + |E(G(R))|/n^2 < s(n) - \tfrac{1}{4} \bigr\}$$
   (using a deterministic polynomial-time Grötschel–Lovász–Schrijver $\frac{1}{2n^3}$-approximation $\tilde{\vartheta}(G)$ of $\vartheta(\overline{G})$) lies in $\mathrm{P}$, is strictly downwards closed with respect to $R$, accepts every $(s(n)-1)$-colorable graph, and rejects every graph containing an $s(n)$-clique. By **Alon–Boppana (`1987`) / Tardos (`1988`)**, separating $s(n)$-cliques from non-empty $(s(n)-1)$-colorable graphs requires superpolynomial monotone circuit size ($2^{\Omega(n^{1/8})}$), so $D \notin R\text{-neg-}\exists\text{SO-HORN}$ and $D$ is not definable by any open $\SDHORN[\tau_0]$ formula.

## Scope & Access Disclosures

- **Primary source verified:** `arXiv:1210.3321v5` (`d-horn.tex` audited verbatim at `L140–280`, `L294–690`, `L870–995`); published VoR is open-access *LMCS* **10**(3:3) (2014).
- **Cited external theorems:** Relies on two classical published theorems — Grötschel–Lovász–Schrijver (`1981`/`1988`) polynomial-time approximation of Lovász $\vartheta(\overline{G})$ and Alon–Boppana (`1987`) / Tardos (`1988`) superpolynomial monotone circuit lower bound — whose exact algebraic prerequisites (Horn-to-monotone-circuit equivalence, monotonicity margin, and clique/colorable separation inequalities) are verified computationally in `verify.py`.
- **Non-peer-review:** Proof and `verify.py` are not externally peer-reviewed.

## Verification & Audit Receipts

- **Refutation (`COUNTEREXAMPLE.md`):** Unconditionally refutes Open Question 2 (`arXiv:1210.3321v5`, `d-horn.tex` Section 4 `L963–966` and Section 5 `L984`) / *Logical Methods in Computer Science* **10**(3:3):1–25 (2014), `doi:10.2168/LMCS-10(3:3)2014` for both $R$-negative $\exists\text{SO-HORN}[\tau_0 \cup \{R\}]$ and open $\mathrm{SD\text{-}HORN}[\tau_0]$ on non-empty teams $X \neq \emptyset$ over sufficiently large successor structures ($\tau_0 = \{0, \max, \mathrm{succ}\}$, $n \ge n_0$). Relies explicitly on Grötschel–Lovász–Schrijver (`1981`/`1988`) polynomial-time $\frac{1}{2n^3}$-approximation $\tilde{\vartheta}(G)$ of $\vartheta(\overline{G})$ and Alon–Boppana (`1987`) / Tardos (`1988`) superpolynomial monotone circuit lower bound ($\exp(\Omega(n^{1/8}))$); distinct from Feng–Zhao (`arXiv:2209.04837v1`) on unordered structures without built-in successor.
- **Verification scripts:**
  - `.venv/bin/python -u targets/ebbing-1210.3321-negative-eso-horn/verify.py` (`394` lines) -> `exit 0`, Suites `0–3` (`ALL VERIFICATION SUITES PASS`).
  - `.venv/bin/python -u targets/ebbing-1210.3321-negative-eso-horn/notes/indep_check_check-3.py` (`322` lines) -> `exit 0` (`AST_PURITY_PASS`, `LEMMA1_MONOTONE_COLLAPSE_PASS`, `COROLLARY2_SDHORN_TEAM_PASS`, `THEOREM3_EXACT_RATIONAL_BOUNDS_PASS`, `INDEP_CHECK_3_EBBING_1210_3321_PASS`).
- **Audits:**
  - Prior-art audit (`notes/watch-4-prior-art.md`): `PASS` (open-access *LMCS* **10**(3:3):1–25 (2014) VoR & `d-horn.tex` audited verbatim across `7/7` S2 and `5/5` OC citers).
  - Gate 2 novelty (`notes/novelty-gate2-watch-6.md`) & Gate 3 audit (`notes/audit-audit-1.md`, `0` blockers) & `check-3` (`notes/check-check-3.md`): `PASS`.
