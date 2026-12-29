---
source: "arXiv:cs/0112002v1; J. Logic and Computation 19(1):217-242 (2009), doi:10.1093/logcom/exn025"
status: reported
reported_utc: 2026-12-29T04:38:44Z
owner: scout-1
updated: 2026-12-23T01:25:00Z
identifiers: ["arXiv:cs/0112002", "arXiv:cs/0112002v1", "doi:10.1093/logcom/exn025"]
---

# Non-Recursive Enumerability ($\Pi_1^0$-Completeness) of $\mathrm{NPSA}(1)$ Program Schemes (Stewart 2001/2009)

## Primary Source

- Iain A. Stewart, *"Program schemes with binary write-once arrays and the complexity classes they capture"*, `arXiv:cs/0112002v1` (2001-12-03, `FullVersionRewrite.tex`, 1,843 lines).
- Journal version: *"Logical and Complexity-theoretic Aspects of Models of Computation with Restricted Access to Arrays"*, *Journal of Logic and Computation* 19(1):217–242, February 2009 (CrossRef verified: `doi:10.1093/logcom/exn025`, `volume: 19`, `issue: 1`, `page: 217-242`, `published-print: 2009-02-01`, `is-referenced-by-count: 1`).
- Age: **25.0 years** from arXiv v1 (2001-12-03 to 2026-12-23); **17.9 years** from journal publication (2009-02-01).
- Cached source: `tools/.arxiv_cache/eprint/cs_0112002.src` (gzipped tarball containing `FullVersionRewrite.tex`).
- Note on distinct existing target: `targets/stewart-cs0112002-npsb-npsa-hierarchy/` concerns Section 7 (properness of the NPSB/NPSA hierarchies), NOT the Section 4 recursive-enumerability question below.

## Exact Verbatim Statement (`FullVersionRewrite.tex`, Section *Program schemes*, lines 539–541)

```latex
Second, as the definition of our class of program
schemes $\mbox{NPSA}(1)$ stands, we do not know whether the
program schemes in this class can be recursively enumerated.
```

### Exact Definition of $\mathrm{NPSA}(1)$ (`FullVersionRewrite.tex`, lines 453–526)

A program scheme $\rho \in \mathrm{NPSA}(1)$ over signature $\sigma$ with variables $\{x_1, \dots, x_k\}$ ($k \ge 1$) has first instruction `input(x_1, ..., x_l)`, last instruction `output(x_1, ..., x_l)` ($1 \le l \le k$, free variables $x_{l+1}, \dots, x_k$ never written or guessed), and interior instructions from:
- `x_i := y` ($y$ a variable, constant of $\sigma$, or special constant `0` or `max`),
- `x_i := A[y_1, ..., y_d]` or `A[y_1, ..., y_d] := y_0` ($A$ an array symbol of dimension $d$),
- `guess x_i` (nondeterministically assigns an element of $|{\cal A}|$ to $x_i$),
- `while φ do α_1; ...; α_q od` ($\varphi$ quantifier-free $\mathrm{FO}(\sigma \cup \{0, \max\})$ with free variables in $\{x_1, \dots, x_k\}$, nesting allowed).

Semantics: `0` and `max` are interpreted as two arbitrary distinct elements of $|{\cal A}|$; all input-output variables and array elements are initially `0`; ${\cal A}' \models \rho$ iff some computation reaches `output` with all input-output variables equal to `max`. Invariance requirement (lines 521–526): a program scheme $\rho$ belongs to $\mathrm{NPSA}(1)$ iff for every finite $\sigma$-structure ${\cal A}$ (and expansion ${\cal A}'$ assigning values to free variables), ${\cal A}'$ is accepted when `0` and `max` are given two distinct values from $|{\cal A}|$ iff it is accepted for every pair of distinct values from $|{\cal A}|$.

## Settlement Summary

- **Verdict:** **NO — $\mathrm{NPSA}(1)$ is NOT recursively enumerable**; in fact, it is **$\Pi_1^0$-complete (co-RE-complete)** (both as a class over all finite signatures and over any fixed signature $\sigma$ containing at least one non-equality symbol, e.g., a single unary relation symbol $\sigma = \{U\}$).
- Upper bound ($\Pi_1^0$): for any fixed finite ${\cal A}'$ and distinct $(a, b) \in |{\cal A}|^2$, the configuration space is finite, so acceptance is decidable by BFS; universal quantification over all finite ${\cal A}'$ and pairs $(a, b), (c, d)$ puts $\mathrm{NPSA}(1)$ in $\Pi_1^0$.
- Lower bound ($\Pi_1^0$-hard): computable reduction $M \mapsto \rho_M$ from $\overline{\mathrm{HALT}}$ (`M` does not enter `q_acc` on blank tape) using only 1D arrays, `guess`, `while`, all variables declared as input-output (`l = k`, `t = 0`), and $\sigma = \{U\}$, proving $\rho_M \in \mathrm{NPSA}(1) \iff M$ never accepts.
- (Remark: over the empty signature $\sigma = \emptyset$, the $t = 0$ free-variable slice is trivially invariant and hence decidable, while allowing $t \ge 1$ free variables already yields $\Pi_1^0$-completeness by replacing $\neg U(0)$ with $0 \neq x_k$.)
- Details: [PROOF.md](PROOF.md) and exact zero-import AST/BFS verifier [verify.py](verify.py).

## Gate 1 Novelty Receipt (`2026-12-23T01:18Z`)

- `ls targets`: unique slug `stewart-cs0112002-npsa1-re` (distinct from `stewart-cs0112002-npsb-npsa-hierarchy`).
- `tools/novelty_grep.py`: `0` hits across `457` files.
- `tools/isitsolved_watch.py query --no-fail`: `IIS-C-2416` is the separate hierarchy target `stewart-cs0112002-npsb-npsa-hierarchy`; `0` hits for `exn025` or recursive enumerability of `NPSA(1)`.
- CrossRef (`10.1093/logcom/exn025`): `200`, `is-referenced-by-count: 1`, `volume: 19`, `issue: 1`, `page: 217-242`, `published-print: 2009-02-01`.
- OpenCitations v2 (`doi:10.1093/logcom/exn025`): `200`, `1` citer (`doi:10.1007/s00236-009-0103-x`, Arratia & Stewart, *Acta Informatica* 46(7):509–531, 2009, deep pushdown stacks — does not address recursive enumerability of `NPSA(1)`).
- Semantic Scholar (`ARXIV:cs/0112002` + `DOI:10.1093/logcom/exn025`): `200`, `1` citer each (`10.3233/FI-2009-0050`, Stewart, *Fundamenta Informaticae* 2009, queues/recursive spectrum/zero-one laws — web-checked, does not settle `NPSA(1)` RE; and published version).
- HAL (`0` hits), GitHub repos (`0` hits), DataCite (timeout), `search_web` checks for `"NPSA(1)"` + `"recursively enumerated"` / `"co-RE"` / `"Pi_1"` / `"undecidable"`: none settles the question.
