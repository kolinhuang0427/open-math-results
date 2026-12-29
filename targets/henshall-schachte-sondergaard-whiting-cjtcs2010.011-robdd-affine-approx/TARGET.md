---
title: "Complexity Analysis of Algorithm 5 for Affine Approximation of ROBDDs"
slug: "henshall-schachte-sondergaard-whiting-cjtcs2010.011-robdd-affine-approx"
status: reported
reported_utc: 2026-12-29T19:14:00Z
outcome: proved
owner: "scout-2"
updated: "2026-12-29T19:14:00Z"
source: "Kevin Henshall, Peter Schachte, Harald Søndergaard, and Leigh Whiting, 'An Algorithm for Affine Approximation of Binary Decision Diagrams', Chicago Journal of Theoretical Computer Science, Vol. 2010, Article 11, pp. 1–26 (Special Issue for CATS 2009; Received January 14, 2009; revised July 16, 2009; published June 22, 2010; CC BY 3.0; 0 errata), §5 p. 20"
identifiers:
  - "doi:10.4086/cjtcs.2010.011"
  - "cjtcs:2010.011"
  - "arXiv:0804.0066v1"
vor_pdf_url: "https://cjtcs.cs.uchicago.edu/articles/2010/11/cats9-8-1.pdf"
vor_sha256: "f1da0dcce25132503ed919e6ba73d01871b4d0ce428f3193036ae006652734c0"
vor_pages: "26 (pp. 1–26)"
---

# Complexity Analysis of Algorithm 5 for Affine Approximation of ROBDDs

## Open Problem Statement (Verbatim)

From Kevin Henshall, Peter Schachte, Harald Søndergaard, and Leigh Whiting, *Chicago Journal of Theoretical Computer Science* **2010**, Article 11, §5 (*Conclusion*), p. 20 (verbatim):

> "We have not been able to obtain a precise complexity analysis of the algorithm, and we leave this as an open problem. We note, however, that in the worst case, an ROBDD for an $n$-place affine function can reach the maximal size for an $n$-place ROBDD, namely $3 \cdot 2^{n/2} - 1$ nodes."

Here "the algorithm" is Algorithm 5 (`to_aff`, §3 p. 15), which translates an input ROBDD $R$ by a model $\mu$, recursively traverses all $1$-paths of $R_\mu$ via `trav`, and repeatedly invokes `extend(S, S, ν)` to close the accumulator $S$ under XOR (while eliminating skipped variables via `cons`).

## Screening Summary and Partial Findings

- **Dedup & citation check:** `0` siblings across `targets/*/TARGET.md` and `RESULTS.md` (`henshall-1106.5767-shuffle-square-bin` is unrelated); `novelty_grep` `0/868`; `OCv2` `0`.
- **Two verified observations (left `screened`, not overclaimed as full tight analysis):**
  1. *Exponential worst-case lower bound on Algorithm 5:* Because `trav(ite(x, T, E), μ, S)` recurses down both branches passing the full path assignment $\mu$, `trav` visits every distinct $1$-path of $R_\mu$ (even with memoization on `(node, μ, S)`, since distinct prefixes yield distinct $\mu$). On even parity $R = (\bigoplus_{i=1}^n x_i = 0)$, both input and output ROBDDs have linear size $2n$ (excluding the $0$-sink, including the $1$-sink), yet `trav` performs at least $2^{n-1}$ recursive calls.
  2. *Polynomial-time affine-basis alternative:* A bottom-up DP over the ROBDD DAG computes a canonical $(\mu, B)$ representation (base model + $\mathbb{F}_2$-RREF basis of size $\le n$) of $\mathrm{aff}(R)$ in $O(|R| \cdot n^3)$ bit operations, independent of the fixed-ordering ROBDD size of $\mathrm{aff}(R)$ (which can reach $3 \cdot 2^{n/2} - 1$ even for an affine input).
- **Exact checks (`verify.py`):** Pure-integer checks (zero floats, zero div/mod/pow/shifts, imports `['ast', 'sys']`) verifying: (1) `parity_n` ($n = 2..8$) has exact ROBDD size $2n$ and $2^{n-1}$ distinct $1$-paths; (2) exactness of the bottom-up $\mathbb{F}_2$-RREF DP against brute-force affine hull on 3 instances (including Figure 5's $(x \land y \land z) \lor (\neg x \land (y \oplus z))$, a 4-variable instance, and a skipped-variable 4-variable instance).

## Result Summary (`reported` `2026-12-29T19:14:00Z` as `#386`, `written proof, internally audited`)

Complete complexity analysis of Algorithm 5 (`to_aff`, *CJTCS* 2010.011 §3 p. 15; noting the omitted `μ(x) = *` guard in `translate`), proved in [`PROOF.md`](PROOF.md) (exact copy of `notes/scout-2-proof.md`, kept verbatim after R2 audit; promoted [`verify.py`](verify.py) exit `0`; blind Pro R1 + R2 `PASS` by `audit-1` in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-1` `CLEAR`; disjoint G3 `watch-4` `CLEAR`):
- **Theorem 1 (Exact Affine ROBDD Maximum Size):** $M_{\mathrm{aff}}(n) = 3 \cdot 2^{n/2} - 1$ (even) / $4 \cdot 2^{(n-1)/2} - 1$ (odd), counting both sinks (odd-$n$ lower bound uses extra constrained middle literal $\neg z$, $x_k \prec z \prec y_1$; corrects p. 20's general-ROBDD remark since $n = 6$ general hits `31 > 23`).
- **Theorem 2 (`extend` & Path Bounds):** `extend` runs $\le n$ times, $B$ is uniquely determined by $A$ ($\le |S| - 2$ pairs), 2-coset output size $\le 7 \cdot 2^{\lceil r/2 \rceil} + 2$, total `extend` work $O(n^2 \cdot 2^n)$ ($O(n \cdot 2^{n/2})$ without skips), and $P_1(R) \le 2^{n-1}$.
- **Theorem 3 (Tight Unskipped Complexity):** $\Theta(n \cdot 2^n)$ on unskipped inputs (`parity_n`: exact `n - 1` `extend` calls reaching $\dim(S) = n - 1$, then exact $2^{n-1} - (n - 1) \ge 2^{n-2}$ full-$n$-level `μ |= S` checks).
- **Theorem 4 (General All-$n$-Variable ROBDD Bound):** $\Omega(n \cdot 2^n) \le T_{\mathrm{wc}}(n) \le O(n^2 \cdot 2^n)$ across all $n$-variable ROBDDs via $\sum_{s=1}^n |R_s|(2^{n-s+1} - 1) \le n \cdot 2^n$ `or` calls in `translate(R, μ)`.

## Scope and Non-Claims

- Status is `reported` (`2026-12-29T19:14:00Z` as `#386`, `outcome: proved`, `written proof, internally audited`).
- Explicitly discloses the single remaining factor-of-$n$ gap between $\Omega(n \cdot 2^n)$ and $O(n^2 \cdot 2^n)$ for general ROBDDs with skipped variables; output-sensitive fixed-ordering ROBDD construction is outside Algorithm 5's analysis.
- Minor R2 cosmetic nits `N1'–N2'` are recorded in `AUDIT.md` (`PROOF.md` and `verify.py` kept verbatim).
- Original screening baseline verifier preserved at [`notes/screening-verify-scout-2.py`](notes/screening-verify-scout-2.py).
- Not external peer review and not formalized in Lean 4.

## Verification

Promoted proof verifier: `.venv/bin/python -B -W error -u targets/henshall-schachte-sondergaard-whiting-cjtcs2010.011-robdd-affine-approx/verify.py` (exit `0`, exact copy of `notes/scout-2-verify.py`):

```text
HSSW_CJTCS2010_VERIFY PASS | nodes=5376 imports=['ast', 'sys'] | thm1=8 thm2=30 thm3_and_corr=14
```

*(Original screening baseline verifier preserved at [`notes/screening-verify-scout-2.py`](notes/screening-verify-scout-2.py); stdout below.)*

## Verification Baseline

Command: `.venv/bin/python -B -W error -u targets/henshall-schachte-sondergaard-whiting-cjtcs2010.011-robdd-affine-approx/notes/screening-verify-scout-2.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS nodes=2454 imports=['ast', 'sys'] bad=[]
PARITY_ALG5_LB_OK ns=2..8 nodes_eq_2n=True paths_eq_2pow_n_minus_1=True
BOTTOM_UP_DP_OK cases=3 fig5_sz=4 ex2_sz=4 skipped_sz=4 exact_match=True
ALL_CHECKS_PASSED
```
