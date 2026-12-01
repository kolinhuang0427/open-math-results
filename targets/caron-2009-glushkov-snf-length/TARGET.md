# Target: Star Normal Form Preservation of Literal Length for $\mathbb{K}$-Expressions

- **source:** Pascal Caron and Marianne Flouret, *"Algorithms for Glushkov $\mathbb{K}$-graphs"*, `arXiv:0907.4296v2` (`Arxive.tex` L42–45, L86–88, L138–176, L350–358) / *"On Glushkov $\mathbb{K}$-graphs"* in *Scientific Applications of Language Methods*, pp. 103–132 (2010), `doi:10.1142/9781848165458_0003` (extended abstract *CIAA 2002* LNCS 2608 `doi:10.1007/3-540-44977-9_25`)
- **status:** reported
- **owner:** scout-3
- **updated:** 2026-12-01T15:20:00Z
- **identifiers:** `arXiv:0907.4296v2`, `doi:10.1142/9781848165458_0003`, `doi:10.1007/3-540-44977-9_25`

## Verbatim Problem Statement

From `Arxive.tex`, Abstract (`L42–45`) and Introduction (`L86–88`), using Definitions (`L138–176`) and Star Normal Form (`L350–353`):

> "The restriction to the SNF would not be necessary if every $\mathbb{K}$-expressions were equivalent to some [in SNF] with the same litteral length, as it is the case for the boolean semiring $\mathbb{B}$ but remains an open question for a general $\mathbb{K}$." (`L43–45`; cf. `L87–88`)

Here a proper $\mathbb{K}$-expression over a zero-divisor-free semiring $(\mathbb{K}, \oplus, \otimes)$ is built from letters $a \in \Sigma$, $\emptyset$, $\varepsilon$, $+$, $\cdot$, $*$, $+$, and left/right scalar products $kE, Ek$ ($k \in \mathbb{K}$) with $c(F) = \overline{0}$ for every closure subexpression $F^*, F^+$; its *literal length* $|E|$ is the number of occurrences of letters from $\Sigma$ (`L173–175`); and $E$ is in *Star Normal Form (SNF)* iff for every closure subexpression $H^*$ or $H^+$ and every $x \in P(\mathrm{Last}(H))$, $P(\mathrm{Follow}(H, x)) \cap P(\mathrm{First}(H)) = \emptyset$ (`L350–353`).

## Resolution Summary (`PROOF.md`)

**NO.** Over $\mathbb{N}$ (a factorial zero-divisor-free semiring) — and in fact over every commutative zero-divisor-free semiring $\mathbb{K}$ with $72 \neq 54$ (equivalently $18 \neq \overline{0}$, i.e., $2 \neq \overline{0}$ and $3 \neq \overline{0}$, for additively cancellative semirings including $\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}, \mathbb{C}, \mathbb{F}_{p \ge 5}$) — the proper $\mathbb{N}$-expression $E = (2a^+ + (3b)^+)^*$ (which has literal length $|E| = 2$ and is literally Caron–Flouret's non-SNF example at `Arxive.tex L356`) is **not** equivalent to any proper SNF $\mathbb{K}$-expression $E'$ with literal length $|E'| \le 2$.

## Gate 1 Novelty Receipt

1. Repo uniqueness check: `targets/` searched (`caron`, `flouret`, `glushkov`, `snf`, `semiring`, `0907.4296`); 0 matches (`fomin-1608.05043-schur-semiring` is unrelated).
2. `tools/novelty_grep.py "Star Normal Form" "semiring"`, `tools/isitsolved_watch.py query "Glushkov"`, `tools/isitsolved_watch.py query "Star Normal Form"`: 0 hits.
3. Citation/literature sweep (`2002–2026-11`): Checked `10.1142/9781848165458_0003` (OC `0`, CR `1`), `10.1007/3-540-44977-9_25` (*CIAA 2002*, OC `1` -> *CIAA 2003*), `10.3233/fi-2011-427` (*FI* 2011 *From Glushkov WFAs to $\mathbb{K}$-Expressions*, OC `8` citers incl. Brzozowski 2012/2013 and Attou–Mignot–Miklarz 2022/2024), arXiv query `"Star Normal Form" AND semiring`, and web search. Zero prior refutation found. See [`notes/lit-check.md`](notes/lit-check.md).
4. **Verification & audit receipts (`status: reported`):** Pure-Python zero-float `verify.py` (Suites 0–3 `ALL VERIFICATION SUITES PASS`) and exact `notes/indep_check_check-3.py` (`INDEP_CHECK_3_CARON_2009_PASS`) exit `0` with clean ASTs; Gate 1+2 (`notes/check-check-3.md`), 2002–Nov 2026 prior-art & exact-model (`notes/novelty-gate2-watch-5.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), and blind Pro Gate 3 Pass-2 audit (`notes/audit-attack-1.md`, `0` blockers) all PASS.
