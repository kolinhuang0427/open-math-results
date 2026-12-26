---
slug: chakraborty-fischer-matsliah-toc2014.v010a019-msg-recon-ldc
title: "Does q-query message reconstruction imply q-query local decoding with error probability O(1/k)?"
source: "Sourav Chakraborty, Eldar Fischer, and Arie Matsliah, Query Complexity Lower Bounds for Reconstruction of Codes, Theory of Computing 10(19), 2014, pp. 515–533, §6.3, p. 530 (doi:10.4086/toc.2014.v010a019)"
status: reported
outcome: disproved
owner: scout-2
updated: "2026-12-26T18:29:02Z"
doi: "10.4086/toc.2014.v010a019"
vor_url: "https://theoryofcomputing.org/articles/v010a019/"
vor_pdf_url: "https://theoryofcomputing.org/articles/v010a019/v010a019.pdf"
vor_pdf_sha256: "4b5f435a6c69924fd366e22b61b79125ec04ed9b0f3438d393053f87eac3c85a"
license: "CC-BY"
identifiers: ["doi:10.4086/toc.2014.v010a019", "toc:v010a019", "ics:2011.264"]
---

# Target: Does $q$-Query Message Reconstruction Imply $q$-Query Local Decoding with Error Probability $O(1/k)$?

## Problem Statement (Verbatim from Source)

From Sourav Chakraborty, Eldar Fischer, and Arie Matsliah, *"Query Complexity Lower Bounds for Reconstruction of Codes"*, *Theory of Computing*, Volume **10** (19), 2014, pp. 515–533, §6.3 ("Open problems"), p. 530 (PDF p. 16):

> "Our results suggest that one cannot get message reconstructors that are significantly more query-efficient than the amplified versions of constant-query LDCs. It is an interesting question whether this connection is bidirectional, i. e., whether $q$-query message reconstruction implies $q$-query local decoding with error probability $O(1/k)$."

Context from Definition 3.1 (p. 519): for a family of binary $[n, k, d]$ codes $C$ with $d \ge 2\delta n$ (fixed $\delta > 0$) and a fixed constant $0 < \varepsilon < \delta$, a $(q, \varepsilon, \rho)$ message reconstructor is a deterministic machine $A$ taking $k, n = n(k), i \in [k]$, and a uniform random string $r \in \{0,1\}^{\rho(k)}$, producing a query set $Q_{i,r} \subseteq [n]$ of size $q = q(k)$ and a function $C_{i,r} : \{0,1\}^q \to \{0,1\}$ outputting $A_r^w(i) = C_{i,r}(w|_{Q_{i,r}})$, such that whenever $d(w, C) \le \varepsilon n$, $\Pr_r[A_r^w = C^{-1}(D_C(w))] \ge 2/3$.

## Result

**Disproved (`COUNTEREXAMPLE.md`).** For every pair of integers $K \ge 1$ (query slack factor) and $c \ge 1$ (noise-rate slack factor), there exist explicit rational constants $0 < \varepsilon < \delta < 1/6$ and an explicit family of binary linear $[n(k), k, d(k)]$ codes $C_k$ with $d(k) > 2\delta n(k)$ and query bound $q(k) = 2t(k) = \Theta_{c,K}(\log k)$ such that:

1. For all sufficiently large $k \ge k_0(K, c)$, $C_k$ admits a non-adaptive $(q(k), \varepsilon)$-message reconstructor (in the exact sense of Definition 3.1, using exact unbiased power-of-$2$ randomness) satisfying $\Pr[A_r^w = C_k^{-1}(D_{C_k}(w))] > 2/3$ for every $w \in \{0,1\}^{n(k)}$ with $d(w, C_k) \le \varepsilon n(k)$.
2. For every $k \ge k_0(K, c)$, **every** randomized adaptive $Kq(k)$-query local decoder $D$ (even with unbounded computation) for $C_k$ at noise rate $\varepsilon/c$ has worst-case error probability strictly greater than $\frac{1}{4r}(512 r k)^{-3/8} = \Omega_{c,K}(k^{-3/8}) = \omega(1/k)$ on message coordinate $1$.

In particular, setting $K = c = 1$ refutes the literal implication from $(q, \varepsilon)$-message reconstruction to $(q, \varepsilon)$-local decoding with error probability $O(1/k)$, and arbitrary $(K, c)$ rules out any fixed constant-factor slack in either query complexity or noise rate.

## Verification

Command: `.venv/bin/python -B -W error -u targets/chakraborty-fischer-matsliah-toc2014.v010a019-msg-recon-ldc/verify.py`

```text
PARAMS_OK cases=5
GEOM_AND_DIST_OK cases=10
LINEAR_CODE_EXACT_DIST_OK k_checked=5..9 total_pairs_checked=43536 linearity_pairs_checked=43536 zero_cw_ok=True
RECON_BOUNDS_OK cases=5
EXACT_INVOLUTION_OK u0_checks=1632 u1_checks=1408 formula_checks=32 checks=3072
ASYMP_INEQ_OK cases=4 min_u=6
ALL_CHECKS_PASSED
```

Exit status: `0` (zero imports, strictly pure integer `+`, `-`, `*`).

## Scope and Non-Claims

- This result is **not externally peer-reviewed and not formalized in Lean 4**.
- Our counterexample rules out $(Kq, \varepsilon/c)$-local decoding with error $O(1/k)$ for any fixed constants $K \ge 1, c \ge 1$, where $0 < \varepsilon < \delta < 1/6$ are chosen as functions of $(K, c)$.
- It does **not** settle the weaker question where, **after** fixing the code family $C_k$ and $(\delta, \varepsilon)$, the local decoder is allowed an arbitrarily smaller constant noise rate $\varepsilon' = \varepsilon'(C, \delta, \varepsilon) > 0$, nor does it resolve whether the implication holds when all $k$ coordinates are required to be hard (or for symmetric/transitive codes, or with a fixed relative distance constant independent of $(K, c)$).
- Our code family $C_k$ has exponential block length $n(k) = \Theta(2^{k/r})$ (matching the paper's explicit setting in §1 and Theorem 3.2, where encoding length is unrestricted). We make no claim for polynomial-length codes.
- In our construction, the random-seed length $\rho(k)$ grows with $k$ (matching the paper's Hadamard-based amplification example; exact power-of-$2$ sampling requires zero modulo bias). We make no claim for constant-seed reconstructors.
- `verify.py` performs exact pure-integer checks on parameters, block geometry, exact zero codeword, $\mathbb{F}_2$-linearity, and minimum distance on small concrete instances (plus concrete adaptive involution checks at both $u = 0$ and $u = 1$), exact rational error bounds for $A$, and exact non-vacuous integer inequalities for the lower bound under (T1)–(T3) with $u \ge 6$. It does not formally verify asymptotic statements in Lean 4.
