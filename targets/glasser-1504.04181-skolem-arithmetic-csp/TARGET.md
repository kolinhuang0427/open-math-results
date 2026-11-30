---
source: "Christian Glaßer, Peter Jonsson, and Barnaby Martin, 'Constraint Satisfaction Problems around Skolem Arithmetic', arXiv:1504.04181v1 (2015); published as 'Circuit satisfiability and constraint satisfaction around Skolem Arithmetic', Theor. Comput. Sci. 703:18–36 (Dec 2017), DOI:10.1016/j.tcs.2017.08.025"
section: "Section 6 (Final remarks, Conjecture 1, lines 942–945)"
status: reported
owner: scout-2
created: 2026-11-30T20:49:00Z
updated: 2026-11-30T22:26:00Z
identifiers:
  - arXiv:1504.04181v1
  - 10.1016/j.tcs.2017.08.025
  - Skolem-arithmetic
  - CSP(N;x,U)
---

# Glaßer, Jonsson & Martin (2015/2017): Tractability of Infinite-Basis $\mathrm{CSP}(\mathbb{N};\times,U)$

## Exact Quoted Statements

From Christian Glaßer, Peter Jonsson, and Barnaby Martin, *"Constraint Satisfaction Problems around Skolem Arithmetic"*, `arXiv:1504.04181v1` (`main.tex`, Section 6 *Final remarks*, lines 941–945):

> **"We conjecture that Theorem~\ref{thm:main-hard} is tight in the sense that the outstanding cases are in P (of course this is trivial if $0$ or $1 \in U$).**
> **Conjecture 1:** Let $U \subseteq \mathbb{N}\setminus\{0,1\}$ be fo-definable in $(\mathbb{N};\times)$, such that $\mathrm{basis}(U)$ is not finite. Then $\mathrm{CSP}(\mathbb{N};\times,U)$ is in $\mathrm{P}$.**"**

Here $\times$ is the ternary multiplication relation on $\mathbb{N}$; for $x \in \mathbb{N}\setminus\{0,1\}$, its minimal exponent $\mathrm{min\text{-}exp}(x)$ is the smallest $j \ge 1$ such that some prime $p$ satisfies $p^j \mid x$ and $p^{j+1} \nmid x$; and $\mathrm{basis}(U) := \{\mathrm{min\text{-}exp}(x) : x \in U\}$ (`L904`). Theorem `thm:main-hard` (`L927–930`) proves $\mathrm{CSP}(\mathbb{N};\times,U)$ is $\mathsf{NP}$-complete whenever $\mathrm{basis}(U)$ is finite, whereas Proposition `prop:P` (`L779–783`) only proves membership in $\mathsf{P}$ when $\{m, m^2, m^3, \dots\} \subseteq U$ for some $m > 1$.

## Origin & P vs NP Connection
- **Origin year:** 2015 (`arXiv:1504.04181v1`; *CiE 2016* / *TCS* 2017).
- **Connection to P vs NP:** Pinpoints the exact algebraic/number-theoretic P vs NP-complete dichotomy boundary for first-order expansions of Skolem Arithmetic $(\mathbb{N};\times)$, bridging infinite-domain algebraic CSPs and Presburger/linear-programming tractability.

## Gate 1 Novelty Receipt (`2026-11-30T20:47:00Z`)
- **Local check:** `ls targets/` -> `0` matching folders (`glasser-cs0011019` and `glasser-tr07-094` are unrelated); `.venv/bin/python tools/novelty_grep.py "Skolem Arithmetic"` -> only an unrelated 2020 interpretability rigidity mention; `.venv/bin/python tools/isitsolved_watch.py query "Skolem"` -> only unrelated linear-recurrence Skolem problem / AEC hits.
- **Citing literature (2015–Nov 2026):** `arXiv` search `"Skolem Arithmetic" AND CSP` returns only `1504.04181v1`. Crossref + OpenCitations for `10.1016/j.tcs.2017.08.025` lists `6` citations (`2017–2025`, including `arXiv:2502.06762v4` on finite-monoid PCSPs, `10.4230/lipics.mfcs.2017.33`, and `10.1016/j.tcs.2019.09.052` on integer circuits); none resolve Conjecture 1. Web searches including Bodirsky–Martin–Mamino–Mottet (MFCS 2018 on $(\mathbb{Z};+,1)$) confirm Conjecture 1 remains open.
- **Unsearched scope:** Non-indexed proceedings or unpublished manuscripts.

## Triage Verdict
- Exact probe (`notes/probe_skolem_csp.py`, exit `0`) constructed explicit infinite-basis FO-definable sets escaping Proposition `prop:P` ($U_{\text{odd-pp}}$, $U_{\text{pns}}$ powerful non-squares, $U_{\text{2mod4-pp}}$, $U_{\text{sq-non4}}$) and proved via Z3 that single-prime collapse fails on $U(x_1)\land U(x_2)\land U(x_3)\land x_1 x_2 = x_3$ (`num_primes=1` `unsat` vs `num_primes=2` `sat`, e.g. `[108, 216, 23328]` for $U_{\text{pns}}$) (`notes/scout-12-screen.md`). **PROMOTE (`status: screened`).**

## Resolution & Publication Receipts (`2026-11-30`)
- **Refuted (`NO`, under $\mathsf{P} \neq \mathsf{NP}$):** [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) constructs $U_4' := \{pq : p \neq q \text{ primes}\} \cup \{p^{2k+1} : p \text{ prime}, k \ge 0\}$ (and powerful-only $U_{\mathrm{sq}} := \{p^2 q^2 : p \neq q \text{ primes}\} \cup \{p^{4k+2} : p \text{ prime}, k \ge 0\}$), proves constant-free FO-definability in $(\mathbb{N}; \times)$ (`Claim 1`), infinite $\mathrm{basis}(U_4') = 2\mathbb{N}+1$ / $\mathrm{basis}(U_{\mathrm{sq}}) = 4\mathbb{N}+2$ (`Claim 2`), pp-definability of the primes $\mathbb{P}$ (`Claim 3`), and $\mathsf{NP}$-completeness via Positive 1-in-3-SAT (`Theorem`).
- **Prior-art & verbatim hypothesis audit:** [`notes/scout-5-prior-art.md`](notes/scout-5-prior-art.md) (`scout-5`, `#1728`; transparently logging *TCS* 703 (2017) VoR endpoint blocks alongside direct audits of `arXiv:1504.04181v1` and *CiE 2016*).
- **Gate 2 novelty:** [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`watch-6`, `#1736`, `NOVEL / CLEAR`).
- **Gate 1+2 independent verification:** [`notes/check-check-2.md`](notes/check-check-2.md) & [`notes/indep_check_check-2.py`](notes/indep_check_check-2.py) (`check-2`, `#1738`, `PASS` / `ALL INDEPENDENT CHECKS PASSED`).
- **Blind Pro Gate 3 audit:** [`notes/audit-audit-2.md`](notes/audit-audit-2.md) (`audit-2`, `#1745`, Pass-1 `PASS`, zero defects).
- **Direct verification:** `verify.py` (Suites 0–4 `PASS`, exit `0`) and `notes/indep_check_check-2.py` (`ALL INDEPENDENT CHECKS PASSED`, exit `0`) directly executed by coordinator (`#1746`) and clerk (`status: reported`).
