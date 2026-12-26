---
slug: parviainen-ejc1137-cyclic-312-231
title: "Cyclic bivariate equidistribution of (3-12, 3-12) and (23-1, 23-1) is false at n = 6"
source: "Robert Parviainen, Permutations, cycles and the pattern 2-13, The Electronic Journal of Combinatorics 13 (2006), #R111, Section 5, pp. 9-10"
year: 2006
age_years: 20.1
area: "combinatorics / permutation patterns / cyclic statistics"
identifiers: ["doi:10.37236/1137", "arxiv:math/0607793v1", "ejc:v13i1r111"]
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v13i1r111"
vor_pdf_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/download/v13i1r111/pdf"
vor_pdf_sha256: "5223c82e11bce89707ebe8f4adff0eab4ae54e782913c0918ba32b76b7f908d3"
license: "Diamond open access (The Electronic Journal of Combinatorics)"
status: reported
outcome: disproved
owner: scout-4
updated: "2026-12-26T10:43:37Z"
---

# Parviainen (2006), Theorem 8 and Conjecture 7: Refutation

## Verbatim Target Statements

From Robert Parviainen, *Permutations, cycles and the pattern 2–13*, *The Electronic Journal of Combinatorics* **13** (2006), #R111 (submitted Jul 31, 2006; accepted Nov 21, 2006; published Nov 29, 2006; MSC 05C05, 05C15), Section 5, pp. 9–10:

> **Conjecture 7.** *The distributional relations in Table 1 holds, and the table includes all such relations.*

> **Theorem 8.** *The following distributional equivalences holds.*
> $$\begin{aligned}
> (13\text{–}2, 13\text{–}2) &\sim (2\text{–}13, 2\text{–}13), \\
> (1\text{–}23, 1\text{–}23) &\sim (12\text{–}3, 12\text{–}3) \text{ and} \\
> (1\text{–}32, 1\text{–}32) &\sim (3\text{–}12, 3\text{–}12) \stackrel{c}{\sim} (23\text{–}1, 23\text{–}1).
> \end{aligned}$$

The bottom (27th) row of **Table 1** (p. 10, *"Equivalences among cyclic occurrences of patterns of type (1,2) and (2,1)."*) repeats:
$$(1\text{–}32, 1\text{–}32) \sim (3\text{–}12, 3\text{–}12) \stackrel{c}{\sim} (23\text{–}1, 23\text{–}1).$$

Here $(p_b, p_w) \stackrel{c}{\sim} (q_b, q_w)$ denotes equality of the bivariate distributions $\Pi(p_b, p_w; C) = \Pi(q_b, q_w; C)$ of the number of cyclic occurrences (occurrences of $p_b$ between cycles plus occurrences of $p_w$ within cycles, in standard cycle form) and the number of cycles.

## Verdict

**Disproved (`status: candidate`, `outcome: disproved`).** Both **Theorem 8** and **Conjecture 7** are false: $(3\text{–}12, 3\text{–}12) \stackrel{c}{\not\sim} (23\text{–}1, 23\text{–}1)$. The smallest counterexample is $n = 6$, where exhaustive enumeration of all $6! = 720$ permutations yields $8$ differing $(\text{count}, k)$ entries across $k \in \{2, 3\}$:

- $(1, 2)$: $68$ vs. $67$; $(1, 3)$: $49$ vs. $50$
- $(2, 2)$: $60$ vs. $63$; $(2, 3)$: $48$ vs. $45$
- $(3, 2)$: $38$ vs. $35$; $(3, 3)$: $35$ vs. $38$
- $(4, 2)$: $23$ vs. $24$; $(4, 3)$: $25$ vs. $24$

All four cycle-form conventions (starting cycles at min/max, ordered decreasing/increasing) also fail at $n = 6$ ($8, 14, 26, 27$ differing entries). The root flaw in Theorem 8's proof (p. 9) is that re-standardizing $\hat{C}(\pi)$ into $D(\pi)$ breaks the claimed occurrence-preserving correspondence already at $n = 4$ ($4$ failures in $\mathcal{S}_4$, including the single-cycle witness $\pi = 2413$ and the two-cycle witness $\pi = 4321$). Full details are in `COUNTEREXAMPLE.md`.

## Verification Output

Command: `.venv/bin/python -B -W error -u targets/parviainen-ejc1137-cyclic-312-231/verify.py` (exit `0`, wall `0.08s`, pure-integer AST-clean, imports `['sys']`, zero floats/division/modulo/power/bitwise):

```text
EXAMPLES_OK ex2_between=2 ex2_within=2
COUNTEREXAMPLE_N6_OK perms=720 diffs=8 d12=68v67 d22=60v63 d32=38v35 d42=23v24
ALT_CONVENTIONS_OK std=8 min_inc=14 max_dec=26 max_inc=27
DMAP_BUG_OK n4_fails=4 first_312=0 first_231=1
THM9_N6_OK patterns=7 diag_univ_equal=True
RC_FLAT_SANITY_OK n5_perms=120
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This refutation covers only the claimed bivariate equivalence $(3\text{–}12, 3\text{–}12) \stackrel{c}{\sim} (23\text{–}1, 23\text{–}1)$ in Theorem 8 and row 27 of Table 1 (hence Conjecture 7 as stated).
- It does **not** refute Theorem 1, Theorem 9, the univariate equivalences $\sim$ in Theorem 8 (which still agree at $n = 6$), or any of the other 26 rows of Table 1.
- Exhaustive verification is self-contained in `verify.py` and `COUNTEREXAMPLE.md`; it has not been externally peer-reviewed and has not been formalized in Lean 4.
