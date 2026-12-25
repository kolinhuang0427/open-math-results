# Gate 1 Check — `bahmani-toc2012.v008a025-cl-nonneg`

- **Verifier:** `check-1` (independent clean-room verifier)
- **Verdict:** **PASS** (0 defects, 1 tiny docstring nit in `verify.py`)
- **Target files checked:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/bahmani-toc2012.v008a025-cl-nonneg/TARGET.md) (35 lines), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/bahmani-toc2012.v008a025-cl-nonneg/PROOF.md) (77 lines), [verify.py](file:///Users/kolin/Documents/open-math/targets/bahmani-toc2012.v008a025-cl-nonneg/verify.py) (245 lines); no `CONTESTED.md`; local dedup clean (`0` hits in `INDEX.md` / `RESULTS.md`).
- **Primary source:** [paper.pdf](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/bahmani12/paper.pdf) (*Theory of Computing* Vol. 8, Art. 25, pp. 567–595, `doi:10.4086/toc.2012.v008a025`, 499,088 B, 29 pp., CC-BY).

## Source & Statement Audit
- Definition 3.1 (p. 584 / PDF p. 18): $g_0 = 1$, $g_{\ell+1} = g_\ell - (1 - 1/e)g_\ell^2$. Exact match.
- Definition 3.9 (p. 590 / PDF p. 24): $c_\ell = g_\ell - \sum_{j=1}^{\ell-1} c_j g_{\ell-j}$. Exact match.
- Conjecture 3.12 (p. 591 / PDF p. 25): *"Defining $\{g_\ell\}_{\ell \ge 0}$ as in Definition 3.1, and $\{c_\ell\}_{\ell \ge 1}$ as in Definition 3.9, we have $\forall \ell \ge 1:\ c_\ell \ge 0$."* Exact match.
- §4 (p. 592 / PDF p. 26): *"Prove Conjecture 3.12 or find an alternate way of calculating the number of colors used in the k-round algorithm."* Exact match.
- Scope note in `PROOF.md` Remark 2 accurately discloses that Theorem 3.3 (p. 584) is marked `Proof (sketch):` and that Conjecture 3.12 discharges the non-negativity hypothesis of Corollary 3.11 (p. 590).

## Proof Audit
- **Step 1 ($0 < g_{\ell+1} < g_\ell \le 1$ for all $\alpha \in (0,1)$, $\ell \ge 0$):** Base case $g_0 = 1$, $g_1 = 1 - \alpha \in (0, 1)$. Step: $0 < g_\ell \le 1 \implies 0 < \alpha g_\ell \le \alpha < 1 \implies 0 < 1 - \alpha g_\ell < 1 \implies 0 < g_\ell(1 - \alpha g_\ell) < g_\ell \le 1$. Exact.
- **Step 2 ($c_\ell > 0$ for all $\ell \ge 1$):** $r_m := g_m / g_{m-1} = 1 - \alpha g_{m-1}$ is well-defined since $g_{m-1} > 0$. Base case $c_1 = g_1 = 1 - \alpha > 0$. For $\ell \ge 2$, using $g_0 = 1$ gives $g_{\ell-1} = \sum_{j=1}^{\ell-1} c_j g_{\ell-1-j}$; multiplying by $r_\ell$ and subtracting $\sum_{j=1}^{\ell-1} c_j r_{\ell-j} g_{\ell-1-j}$ yields
  $$c_\ell = \alpha \sum_{j=1}^{\ell-1} c_j g_{\ell-1-j}(g_{\ell-1-j} - g_{\ell-1}).$$
  Every factor is strictly positive for $1 \le j \le \ell - 1$ (since $0 \le \ell - 1 - j < \ell - 1$ and $\{g_m\}$ strictly decreases), and the sum is nonempty ($\ell - 1 \ge 1$). Exact (checked $\ell = 2, 3$ explicitly by hand).
- **Step 3 ($\alpha = 1 - 1/e \in (0,1)$):** $e > 1 + 1 = 2 > 1 \implies 0 < 1/e < 1 \implies 1 - 1/e \in (0, 1)$. Exact.
- **Remark 1 (Kaluza 1928):** $G(x)(1 - \sum_{\ell \ge 1} c_\ell x^\ell) = 1$ and strict log-convexity $g_m^2 < g_{m-1} g_{m+1}$ ($m \ge 1$) are exact.

## Non-Blocking Nit
1. `verify.py:5–11` docstring mentions `l = 1..25` and `l = 1..20`, whereas `main()` executes exact checks up to `max_l = 8` (`6` at the Taylor bracket endpoints) and interval propagation up to `max_l = 40`.

## Independent Clean-Room Verification
- Script: [check_bahmani12.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_bahmani12.py) (zero-float).
- Exit code `0`:
  - `ALPHAS_EXACT_FRACTION_OK count=9 max_n=8`
  - `BOUNDARY_CASES_OK` ($\alpha = 0, 1, 3/2$)
  - `E_SCALED_INTERVAL_OK ell=1..50 c50_lo_scaled=817753533042895090735838172116669746307146760232923505700`
  - `EXACT_C2_C3_OK`
  - `CLEANROOM_BAHMANI12_ALL_OK`

## Audit of Finder's `verify.py`
- Read in full (245 lines). AST audit clean:
  - `imports: ['ast', 'builtins', 'fractions.Fraction', 'sys']`
  - `floats: [] float_calls: [] divs: [] fdivs: []`
- Executed with `.venv/bin/python -B -W error -u targets/bahmani-toc2012.v008a025-cl-nonneg/verify.py`, exit code `0`:
  - `ALL_CHECKS_PASSED`
- Confirmed `df/dx = 1 - 2*alpha*x >= 1 - alpha > 0` for `x in (0, 1/2]` and valid Taylor remainder bounds `1/(t+1)! < R_t < 1/(t!*t)`.

## Residuals
- Gate 2 novelty check (`watch-1`) pending (note: check whether anyone resolved Conj. 3.12 via Kaluza's theorem in 2010–2026 citers of SODA 2010 or ToC 2012).
