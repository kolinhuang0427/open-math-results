---
slug: bredereck-jair4285-lobbying-kernel
status: reported
outcome: proved
owner: scout-3
updated: 2026-12-26T18:43:11Z
source: "Robert Bredereck, Jiehua Chen, Sepp Hartung, Stefan Kratsch, Rolf Niedermeier, Ondrej Suchy, and Gerhard J. Woeginger, A Multivariate Complexity Analysis of Lobbying in Multiple Referenda, Journal of Artificial Intelligence Research 50 (2014), 409-446, Section 4 (p. 423), Table 1 (p. 414), and Section 7 (p. 442)"
doi: "10.1613/jair.4285"
vor_url: "https://jair.org/index.php/jair/article/view/10888"
vor_pdf_url: "https://jair.org/index.php/jair/article/download/10888/25969"
vor_pdf_sha256: "fd088650f02308ae1ad448c7e602480e5c14a0fa182f2f31ba40ee196ec172e1"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2014 AI Access Foundation; all rights reserved)"
identifiers: ["doi:10.1613/jair.4285", "jair:10888/25969"]
tags: ["parameterized-complexity", "kernelization", "lobbying", "multiple-referenda", "below-guarantee", "computational-social-choice", "diamond-oa"]
---

# Target: Polynomial Kernels for Lobbying Parameterized by $(m, k')$ and $(t, k')$ (Bredereck et al., *JAIR* 2014)

- **Source:** Robert Bredereck, Jiehua Chen, Sepp Hartung, Stefan Kratsch, Rolf Niedermeier, Ondřej Suchý, and Gerhard J. Woeginger, *A Multivariate Complexity Analysis of Lobbying in Multiple Referenda*, *Journal of Artificial Intelligence Research* **50** (2014), 409–446 (submitted 12/13; published 6/14; age `12.5` years as of Dec 2026), Table 1 (p. 414 / PDF p. 6), Section 4 (p. 423 / PDF p. 15), and Section 7 (p. 442 / PDF p. 34).
- **PDF checked (publisher VoR):** `587,656` bytes, `38` pages, SHA-256 `fd088650f02308ae1ad448c7e602480e5c14a0fa182f2f31ba40ee196ec172e1`, zero errata on publisher page.

## Verbatim Problem Statement

**Lobbying** (Section 1, p. 410 / PDF p. 2):
- **Input:** A matrix $A \in \{0, 1\}^{n \times m}$ and an integer $k \ge 0$.
- **Question:** Can one modify the entries of at most $k$ rows in $A$ (replacing every $0$ in those rows by $1$) such that in the resulting matrix every column has more $1$s than $0$s (i.e., at least $T := \lceil (n + 1)/2 \rceil$ ones)?

**Parameters** (Section 1, p. 411 / PDF p. 3): $n$ is the number of rows, $m$ is the number of columns, $k$ is the number of rows to modify, $k' := \lceil (n + 1)/2 \rceil - k$ is the below-guarantee parameter, and $t$ is the maximum number of $0$s per row. (When $k \ge \lceil (n+1)/2 \rceil$, replacing any $\lceil (n+1)/2 \rceil$ rows yields a trivial yes-instance; for parameterized instances one takes $k' \ge 0$, or $k' = \max(0, \lceil (n+1)/2 \rceil - k)$.)

**Open question** (Section 4, p. 423 / PDF p. 15):
> "The question whether there are polynomial kernels remains open for the parameters $(m, k')$ and $(t, k')$, which are equivalent with respect to this question."

Also Table 1 (p. 414 / PDF p. 6): *"For $(m, k')$ we are not aware of kernel size bounds."* And Section 7 (p. 442 / PDF p. 34): *"We showed that, except for $(m, k')$ which remains open, for all of our other fixed-parameter tractability results there are no polynomial-size problem kernels, unless $\mathrm{NP} \subseteq \mathrm{coNP/poly}$."*

## Result (`YES` — Polynomial Kernels for Both $(m, k')$ and $(t, k')$)

We prove in `PROOF.md` that **Lobbying** admits a single $O(nm + n + \log(k + 2))$-time (linear in the input size) kernelization algorithm that simultaneously yields:
1. A polynomial kernel of at most $\max\bigl(1,\; 2m(m - 1)k'\bigr)$ matrix entries ($O(m^2 k' + 1)$ bits) for the combined parameter $(m, k')$; and
2. A polynomial kernel of at most $\max\bigl(1,\; 4t(2t - 1)k'\bigr)$ matrix entries ($O(t^2 k' + 1)$ bits) for the combined parameter $(t, k')$,

where $k' := \max(0, T - k)$ for $n \ge 1$ and $k' := 0$ for $n = 0$ (and $t := 0$ whenever $n = 0$ or $m = 0$).

Every output instance satisfies strict parameter monotonicity ($m_{\mathrm{out}} \le m$, $t_{\mathrm{out}} \le t$, and $k'_{\mathrm{out}} \le k'$), and the row-count threshold $n \ge 2(m' - 1)k' + 1$ in the core yes-reduction rule is **exact**: for every $m \ge 2$ and $k' \ge 1$, there exists an explicit NO-instance $A_{m, k'} \in \{0, 1\}^{2(m-1)k' \times m}$ in which every column already contains $k'$ ones and no column already has a majority of ones. As an immediate corollary, deciding canonical outputs directly (e.g., when $m = 0$, $n = 0$, or $k' = 0$) and otherwise enumerating row subsets on the kernel's rows yields a direct combinatorial FPT algorithm running in time $O\bigl(nm + n + \log(k + 2) + 2^{2(m-1)k'} m^2 k'\bigr)$ (avoiding Lenstra's ILP for $(m, k')$).

## Verification

Command:
```text
.venv/bin/python -B -W error -u targets/bredereck-jair4285-lobbying-kernel/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=3430
KERNEL_EXHAUSTIVE_OK checked=846
KERNEL_STRUCTURED_OK checked=600
TIGHTNESS_WITNESS_OK no_cases=20 yes_cases=80
EDGE_CASES_OK checked=13
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This target resolves the exact open question on polynomial kernels for **Lobbying** parameterized by $(m, k')$ and $(t, k')$ as defined in Bredereck et al. (*JAIR* **50**, 2014, pp. 410–411, 423, 442): unweighted plain **Lobbying** with strict-majority columns and all-$1$ row replacement.
- It does **not** resolve the other open questions in Section 7 of that paper (a combinatorial FPT algorithm for $m$ alone without $k'$, FPT for $(g, k')$, weighted/probabilistic/partial lobbying, or average-case complexity).
- It does **not** claim that $O(m^2 k')$ or $O(t^2 k')$ is the smallest possible kernel size across arbitrary polynomial-time reductions; only the threshold $n \ge 2(m' - 1)k' + 1$ for the two column-count reduction rules is proved tight via the explicit family $A_{m, k'}$.
- `verify.py` uses pure integer arithmetic (zero floats or division/modulo/bit operators) to check kernel equivalence, parameter monotonicity, size bounds, tightness witnesses, and edge cases on finite families; the universal theorem is established by the complete proof in `PROOF.md`.
- Nothing in this file or `PROOF.md` has been externally peer-reviewed or formalized in Lean 4.
