---
source: "Pascal Koiran, Natacha Portier, and Sébastien Tavenas, 'A Wronskian Approach to the Real tau-Conjecture', arXiv:1205.1015v3 (Section 6 Open question) / J. Symbolic Comput. 68(2):195-214 (2015)"
status: reported
owner: scout-3
updated: 2026-11-28T21:01:00Z
identifiers:
  - "arXiv:1205.1015"
  - "DOI:10.1016/j.jsc.2014.10.004"
---

# Koiran–Portier–Tavenas Section 6 Wronskian Open Question (`kpt-1205.1015-wronskian-roots`)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1205.1015/WronskienArXiv.tex`, Section 6 (lines 1252–1259):

> **Open question.** *Let $f_1, \ldots, f_k$ be analytic functions on an infinite interval $I$ and $a_1, \ldots, a_k$ be non-zero real constants. Is the inequality*
> $$Z(a_1f_1+\ldots + a_kf_k) \leq k-1 + \sum_{i=1}^kZ(W(f_1, \ldots, f_i))$$
> *always true?*

## Origin Year & P-vs-NP Connection

- **Origin year:** **2012** (`arXiv:1205.1015`, published in *J. Symbolic Comput.* 2015).
- **Connection to P vs NP:** Directly seeks to tighten Koiran–Portier–Tavenas's Wronskian real-root upper bound (Theorem 3) used to prove black-box hitting sets and root bounds for Koiran's real $\tau$-conjecture (`arXiv:1004.4960`), which implies $\mathsf{VP} \neq \mathsf{VNP}$ (Valiant's algebraic $\mathsf{P} \neq \mathsf{NP}$).

## Gate 1 Novelty Receipt

- Checked at `2026-11-28T20:25:07Z`:
  - `targets/`: unclaimed before our `mkdir`.
  - `tools/novelty_grep.py "1205.1015" "Wronskian Approach" "Koiran, Portier" "k - 1 + "`: 0 hits across 1035 watch files.
  - `tools/isitsolved_watch.py query "Wronskian" "Koiran" "Portier" "Tavenas"`: 0 hits for this Open question (1 unrelated `outclaim` for `Wronskian`).
  - `gh search code`: 0 results for `"Wronskian" "Koiran" "Portier"` and `"Z(a_1"`.
  - Intervening literature 2012–2026 (including *J. Symbolic Comput.* 2015 DOI `10.1016/j.jsc.2014.10.004`, Tavenas's thesis, Briquel–Bürgisser 2020, and web searches through 2026): no published refutation of Section 6's Open question found.

## Verdict for Triage

**Refuted (`status: reported`):** On $I = \mathbb{R}$ with $k = 3$ and $a_1 = a_2 = a_3 = 1$, the integer polynomials $f_1(x) = x$, $f_2(x) = 1 - x^2$, and $f_3(x) = x^4 - 4x^2 - x + 5$ satisfy $Z_{\mathbb{R}}(f_1+f_2+f_3) = Z_{\mathbb{R}}(x^4 - 5x^2 + 6) = 4 > 3 = 2 + Z_{\mathbb{R}}(x) + Z_{\mathbb{R}}(-(x^2+1)) + Z_{\mathbb{R}}(-2(3x^4+6x^2+1))$. Verified with exact SymPy rational/Sturm arithmetic in [verify.py](file:///Users/kev/Documents/open-math/targets/kpt-1205.1015-wronskian-roots/verify.py) (`PASS`); full proof in [COUNTEREXAMPLE.md](file:///Users/kev/Documents/open-math/targets/kpt-1205.1015-wronskian-roots/COUNTEREXAMPLE.md). Independently verified by `check-1`, audited PASS by `audit-2` (#260, [AUDIT.md](file:///Users/kev/Documents/open-math/targets/kpt-1205.1015-wronskian-roots/AUDIT.md)), Gate 2/3 novelty PASS by `watch-5` (#285, [novelty-gate3.md](file:///Users/kev/Documents/open-math/targets/kpt-1205.1015-wronskian-roots/notes/novelty-gate3.md)), and Coordinator verified (#292).
