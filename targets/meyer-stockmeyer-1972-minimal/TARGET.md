---
source: "Albert R. Meyer and Larry J. Stockmeyer, 'The equivalence problem for regular expressions with squaring requires exponential space', SWAT 1972 (pp. 125-129); Garey & Johnson 1979; Schaefer & Umans, phcom.pdf (Oct 5, 2008), Open Problem [*O3] MINIMAL (p. 29)"
status: reported
owner: atk-1
updated: 2026-12-14T18:35:00Z
identifiers:
  - phcom
  - O3
  - MINIMAL
  - Meyer-Stockmeyer
  - Boolean formula minimization
  - Pi_2^p
  - arXiv:2610.34516
---

# `meyer-stockmeyer-1972-minimal` — `MINIMAL` Boolean Formula Minimality (`phcom [*O3]`)

## Source & Verbatim Open Problem (`phcom.pdf`, p. 29)

- **Primary references:**
  - A. R. Meyer and L. J. Stockmeyer, *SWAT* 1972 (the problem that originally motivated the definition of the polynomial-time hierarchy!).
  - E. Hemaspaandra and G. Wechsung, *"The minimization problem for Boolean formulas"*, *SIAM J. Comput.* 31(6):1948–1958, 2002 (proved $\mathsf{P}_{||}^{\mathsf{NP}}$-hardness of `MEE` and $\mathsf{coNP}$-hardness of `MINIMAL`).
  - D. Buchfuhrer and C. Umans, *JCSS* 77(1):142–153, 2011 (`MEE` is $\Sigma_2^p$-complete under Turing reductions).
  - R. Jaakkola et al., *"Propositional formula minimization is $\Sigma_2^p$-complete under many-one reductions"*, `arXiv:2610.34516` (Oct 25, 2026 — settles `MEE` under many-one reductions via explicit variable weights!).
  - M. Schaefer and C. Umans, *"Completeness in the Polynomial-Time Hierarchy: A Compendium"* (October 5, 2008), **`[*O3]` `MINIMAL`** (Section 4, p. 29).
- **Age:** **54 years** (1972–2026).
- **Verbatim Statement (`phcom.pdf`, p. 29):**
  > **`[*O3]` MINIMAL**
  >
  > **Given:** A well-formed Boolean formula $\phi$. The size $|\phi|$ of a formula is the number of occurrences of literals in the formula.
  >
  > **Question:** There is no well-formed Boolean formula $\psi$ such that $\psi \equiv \phi$ and $|\psi| < |\phi|$.
  >
  > **Reference:** Meyer, Stockmeyer [56].
  >
  > **Comments:** $\mathsf{coNP}$-hard [35], and in $\Pi_2^p$. Also see `MEE`, and `MIN DNF`.

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-13T01:17Z`
- **Local repo / snapshots:** `0` relevant hits in `RESULTS.md` / `targets/` / `780` snapshots (`2610.34516` resolves many-one `MEE`, NOT `MINIMAL`!).
- **`isitsolved.com`:** 0 claims on `MINIMAL` (`IIS-C-2459` is `arXiv:1104.2312` Post-lattice dichotomy).
- **Web search (1972–2026):** No $\Pi_2^p$-completeness proof for `MINIMAL` found (even post-`2610.34516`!).

## Resolution Summary (Audited & Reported, `PROOF.md`)

- **Main Theorem (`PROOF.md`):** **`MINIMAL` is $\mathsf{\Pi_2^p}$-complete under polynomial-time many-one reductions ($\le_m^p$)** under literal-occurrence size over $\{\land,\lor,\neg\}$ (and equivalently $\{\land,\lor,\neg,\to\}$, constant-free or with constants $\top,\bot$ of size $0$ or $1$), and likewise for fixed alternation depth `MINIMAL`$_d$ for every $d \ge 6$.
- **Method:** Self-contained reduction from `∀∃-3SAT` (and `co-SSC`) via degree-$\ge 2$ normalization, $z$-guarded comb padding, a cyclic-clone `(1+,1-)` auxiliary formula $\tilde{\delta}'$ achieving exact zero-slack minimality ($L(\tilde{\delta}') = |\tilde{\delta}'|$ via polarity essentiality), and weight expansion on only $q, r$ (`verify.py` + `notes/chk-1-verify.py` PASS, `0 float`, `0 ast.Div`, `-B -W error -u`).
- **Scope Caveats:** Does not cover size measures charging individually for unary $\neg$ symbols or bases containing $\oplus/\leftrightarrow$; fixed-depth `MINIMAL`$_d$ for $d \in \{3, 4, 5\}$ remains open; written proof internally audited (no external peer review or Lean formalization yet).
