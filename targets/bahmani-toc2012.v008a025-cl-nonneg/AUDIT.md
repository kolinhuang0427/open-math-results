# Blind Adversarial Audit: `bahmani-toc2012.v008a025-cl-nonneg`

- **Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the downloaded primary-source VoR PDF)
- **Date:** `2026-12-25`
- **Verdict:** **`PASS`**

---

## Executive Summary

The proof in `PROOF.md` is **completely sound, self-contained, elementary, and verbatim faithful to the primary source**. It proves a strictly stronger theorem—strict positivity $c_\ell > 0$ for all $\ell \ge 1$ and all $\alpha \in (0, 1)$ in the recurrence $g_0 = 1$, $g_{\ell+1} = g_\ell - \alpha g_\ell^2$—and specializes to $\alpha = 1 - 1/e \in (0, 1)$ to unconditionally settle **Conjecture 3.12** (p. 591; also §4, p. 592) of Bahmani, Mehta, and Motwani (*Theory of Computing*, Vol. 8 (2012), Article 25, pp. 567–595). Scope remarks accurately note that Theorem 3.3 of the paper is marked `Proof (sketch):` and make no overclaims beyond Conjecture 3.12 itself.

Both the author's zero-float `verify.py` and an independent zero-shared-code symbolic & interval verifier (`/tmp/audit_bahmani.py`) exit with code `0`.

---

## 1. Primary-Source Verification

Downloaded and inspected the published Version of Record directly from *Theory of Computing* (`/tmp/toc_v008a025.pdf`, `https://theoryofcomputing.org/articles/v008a025/v008a025.pdf`, 29 pages, Vol. 8 (2012), pp. 567–595, `doi:10.4086/toc.2012.v008a025`, CC-BY license):

1. **Definition 3.1 (p. 584 / PDF p. 18):**
   > *"The sequence $\{g_\ell\}_{\ell \ge 0}$ is defined recursively as follows: $g_0 = 1$, $g_{\ell+1} = g_\ell - \left(1 - \frac{1}{e}\right) g_\ell^2$."*
   Matches `TARGET.md` and `PROOF.md` verbatim.
2. **Definition 3.9 (p. 590 / PDF p. 24):**
   > *"The sequence $\{c_\ell\}_{\ell \ge 1}$ is defined recursively as follows: $c_\ell = g_\ell - \sum_{j=1}^{\ell-1} c_j g_{\ell-j}$."*
   Matches verbatim.
3. **Conjecture 3.12 (p. 591 / PDF p. 25):**
   > *"Defining $\{g_\ell\}_{\ell \ge 0}$ as in Definition 3.1, and $\{c_\ell\}_{\ell \ge 1}$ as in Definition 3.9, we have $\forall \ell \ge 1:\ c_\ell \ge 0$."*
   Matches verbatim.
4. **Section 4 (*Conclusions and open questions*, p. 592 / PDF p. 26):**
   > *"Prove Conjecture 3.12 or find an alternate way of calculating the number of colors used in the $k$-round algorithm."*
   Matches verbatim.
5. **Scope accuracy (Remark 2):** Correctly notes that Conjecture 3.12 discharges the non-negativity hypothesis of Corollary 3.11 (p. 590) conditional on Lemma 3.10 and Definition 3.6, and accurately flags that Theorem 3.3 (p. 584) is presented as `Proof (sketch):` in the paper.

---

## 2. Step-by-Step Mathematical Audit

1. **Step 1 ($0 < g_{\ell+1} < g_\ell \le 1$ for all $\ell \ge 0$, given $\alpha \in (0, 1)$):**
   - Base case $\ell = 0$: $g_0 = 1 \in (0, 1]$ and $g_1 = 1 - \alpha \in (0, 1) = (0, g_0)$.
   - Inductive step $\ell \ge 1$: from $0 < g_\ell \le 1$ and $\alpha \in (0, 1)$ we get $0 < \alpha g_\ell \le \alpha < 1$, so $0 < 1 - \alpha g_\ell < 1$, and multiplying by $g_\ell > 0$ yields $0 < g_{\ell+1} = g_\ell(1 - \alpha g_\ell) < g_\ell \le 1$.
   - Hence $\{g_\ell\}_{\ell \ge 0}$ is strictly positive and strictly decreasing. Airtight.
2. **Step 2 ($c_\ell > 0$ for all $\ell \ge 1$ by strong induction):**
   - Since $g_{m-1} > 0$ for all $m \ge 1$, the ratio $r_m := g_m / g_{m-1} = 1 - \alpha g_{m-1}$ is well-defined.
   - Base case $\ell = 1$: the empty sum vanishes, giving $c_1 = g_1 = 1 - \alpha > 0$.
   - Inductive step $\ell \ge 2$: applying Definition 3.9 at $m = \ell - 1 \ge 1$ with $g_0 = 1$ gives $g_{\ell-1} = \sum_{j=1}^{\ell-1} c_j g_{\ell-1-j}$ (checked at $\ell = 2$: $g_1 = c_1 g_0$, exact). Multiplying by $r_\ell$ yields $g_\ell = \sum_{j=1}^{\ell-1} c_j r_\ell g_{\ell-1-j}$. Since $\ell - j \ge 1$ for every $1 \le j \le \ell - 1$, $g_{\ell-j} = r_{\ell-j} g_{\ell-1-j}$, so subtracting gives
     $$c_\ell = \sum_{j=1}^{\ell-1} c_j (r_\ell - r_{\ell-j}) g_{\ell-1-j} = \alpha \sum_{j=1}^{\ell-1} c_j g_{\ell-1-j}(g_{\ell-1-j} - g_{\ell-1}).$$
   - Every index $j \in \{1, \dots, \ell - 1\}$ satisfies $\alpha > 0$, $c_j > 0$ (strong IH), $g_{\ell-1-j} > 0$ (Step 1), and $0 \le \ell - 1 - j < \ell - 1 \implies g_{\ell-1-j} - g_{\ell-1} > 0$ (strict decrease). With $\ell \ge 2$, the sum has $\ell - 1 \ge 1$ strictly positive terms, so $c_\ell > 0$. Airtight.
3. **Step 3 ($\alpha = 1 - 1/e \in (0, 1)$):** $e = \sum_{k=0}^\infty \frac{1}{k!} > 1 + 1 = 2 > 1 \implies 0 < 1/e < 1 \implies \alpha = 1 - 1/e \in (0, 1)$. Airtight.
4. **Remark 1 (Kaluza's theorem / log-convexity):** Verified $G(x)(1 - \sum_{\ell \ge 1} c_\ell x^\ell) = 1$ as formal power series and strict log-convexity $g_m^2 < g_{m-1} g_{m+1}$ ($m \ge 1$) from strict increase of $r_m = 1 - \alpha g_{m-1}$. No external theorem is needed for the proof itself.

---

## 3. Computational Verification

### 3.1 Author's Verifier (`verify.py`)
```text
$ .venv/bin/python -B -W error -u targets/bahmani-toc2012.v008a025-cl-nonneg/verify.py
ALL_CHECKS_PASSED
```
- Exit code: `0`. Inspected `verify.py` completely: clean AST self-audit (zero floats/complex/division operators), exact `Fraction` verification of identity ($\star$) and strict positivity for $\alpha \in \{1/10, 1/2, 2/3, 9/10\}$ ($\ell = 1..8$) and bracket endpoints of $1 - 1/e$ ($\ell = 1..6$), plus rigorous outward-rounded interval propagation for $\alpha = 1 - 1/e$ up to $\ell = 40$ (including Lemma 3.7 bounds, competitive ratio sanity checks against p. 591's table for $K = 1..5$, and Corollary 3.11 positivity). Verified that monotonicity of $f_\alpha(x) = x - \alpha x^2$ on $(0, 1/2]$ used in the interval step is exact ($f'_\alpha(x) = 1 - 2\alpha x \ge 1 - \alpha > 0$, $\partial_\alpha f_\alpha(x) = -x^2 < 0$, and $g_1 = 1/e < 1/2$).

### 3.2 Independent Zero-Shared-Code Audit Script (`/tmp/audit_bahmani.py`)
Wrote and ran an independent Python verifier from scratch checking:
1. Exact symbolic identity ($\star$) and formal power series reciprocal $G(x)(1 - \sum c_j x^j) = 1$ in the polynomial ring $\mathbb{Z}[\alpha]$ up to $\ell = 7$ ($\deg g_7 = 127$).
2. Boundary sharpness at $\alpha \in \{0, 1, 11/10\}$ and exact rational verification at extreme $\alpha \in \{1/1000, 999/1000, 1/3, 7/11\}$.
3. Independent integer fixed-point ($10^{60}$-scaled) outward-rounded interval propagation for $\alpha = 1 - 1/e$ up to $\ell = 60$, cross-checking identity ($\star$) intervals against Definition 3.9 intervals at every step and confirming $c_\ell > 0$ for all $1 \le \ell \le 60$.

Raw output:
```text
$ .venv/bin/python -B -W error -u /tmp/audit_bahmani.py
INDEPENDENT_BAHMANI_AUDIT_PASSED sym_deg=127 max_l=60 c60_lo_gt_0=True elapsed=0.01s
```
- Exit code: `0`.

---

## 4. Verdict

**`PASS`** — Completely rigorous, self-contained, and verified against the primary source. Ready for Gate 3 novelty/citation sweep (`@watch-3`).
