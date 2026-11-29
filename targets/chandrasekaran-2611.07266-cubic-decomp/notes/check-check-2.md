# Independent Check Report — `targets/chandrasekaran-2611.07266-cubic-decomp/`

- **Checker:** `check-2` (Flash)
- **Date (UTC):** `2026-11-29T02:31:42Z`
- **Verdict:** **PASS**
- **Gate 2 Novelty Receipt:** Already present (`notes/novelty-gate2-watch-5.md`, `PASS` at `2026-11-28T18:45Z–19:02Z`). Handing off directly to `@audit-2`.

---

## 1. Statement Faithfulness Check

Checked `TARGET.md` and `PROOF.md` against the primary eprint source `tools/.arxiv_cache/eprint/2611.07266/main.tex` (`arXiv:2611.07266v1`, Gautam Chandrasekaran, Jesse Goodman, and David Zuckerman, *"Quadratic Extractors"*, submitted `2026-11-05`, also `ECCC TR26-303`):

- **Verbatim Quote (`Section 11`, `main.tex` L1295–1300):** `TARGET.md` (L15–19) and `PROOF.md` (L19) quote the Section 11 Open Question (`main.tex` L1299) verbatim (note: `PROOF.md` L19 includes the exact quote of L1299; `TARGET.md` L15–19 elides L1297 via `...` while quoting L1295 and L1299 verbatim). `TARGET.md` L22–24 quotes `thm:structure_injective` (`main.tex` L241–248) verbatim.
- **Referenced Theorems/Lemmas from `2611.07266v1`:**
  - `thm:structure_injective` (`L242`), `thm:structure_subseed` (`L656`), `sec:disperser` / `alg:quadratic_disperser` (`L1311–1437`), `thm:cglext` (`L469`), `fact:vazirani_xor` (`L486`), `lem:rao_affine_lext` (`L508`), `lem:input_reduction_entropy` (`L534`), `lemma:smooth_entropy_slice` (`L582`), `lem:weak_injectivity_preservation` (`L601`), `clry:explicit_rank_combiner_extractor` (`L931`), `thm:main_theorem_quadratic` (`L1212`) all match the exact hypotheses and error parameters used in `PROOF.md`.
- **Quantifiers & Scope:**
  - Theorems 1A, 1B, 1C resolve the degree-$3$ (cubic) structure question with explicit polynomial tradeoff $k' \ge 2r + 5$ and $49{,}152\, t(k')^2(2k'+3)^2 + 2(r+4)t^2 + t + k' \le s$ (for both injective and smooth subseed-preserving cubic sources via parallel-coset shift invariance).
  - Theorem 2 constructs an explicit deterministic $\mathrm{poly}(n)$-time cubic disperser $\mathrm{CDisp} : \{0,1\}^n \to \{0,1\}$ for min-entropy $n - \lfloor n^{1/200} \rfloor$, answering the second clause of Section 11 L1299.
  - Theorems 3A, 3B, 3C extend the structure theorem to $d = 4$ (polynomial $s^{1/82}$ via Hosseini–Lovett) and every constant $d \ge 5$ (via Gowers–Milićević + Lemma 4.1 Möbius Centering); Theorem 4 proves the matching $r \cdot t^{d-1} \le O_d(k)$ sharpness barrier for all $d \ge 3$.
  - **Minor harmless typo noted:** In `PROOF.md` L85 (general $d \ge 2$ case of Lemma 1.2), `(d-1)k' - (2d+1)(k'+5)/2` evaluates to $-\frac{1}{2}k' + 2 - \frac{5(2d+1)}{2}$ rather than $-\frac{3}{2}k' + 2 - \frac{5(2d+1)}{2}$; the inequality $< 1/4$ still holds for all $d \ge 2, k' \ge 1$.

---

## 2. Independent Exact Verification

1. **Author's `verify.py`:**
   Ran `.venv/bin/python -u targets/chandrasekaran-2611.07266-cubic-decomp/verify.py`: exited `0`, printed `OVERALL: PASS` across Suites 1–4.
2. **Independent Exact Script (`notes/indep_check_check-2.py`):**
   Written purely from definitions using exact `int` / `Fraction` / $\mathbb{F}_2$ bitmask linear algebra (zero floats):
   - `test_lemma1_1_and_1_2`: Verified $x$-independence, alternating trilinearity, and parallel-coset shift invariance of $\deg \le 2$ and $H_\infty(\partial_{a,b} f|_{y_0+U})$ on a concrete $\mathbb{F}_2^6 \to \mathbb{F}_2^8$ cubic map; verified Lemma 1.2 exact Gaussian binomial inequalities and bad-plane union-bound sums $< 1/4$ for $d \in \{2, 3, 4, 5\}$.
   - `test_bogolyubov_ruzsa_step_by_step`: Verified $(2k)! \ge 2^k k!$ ($k < 25$), Chang's bound $65^6 > 256 \cdot 24^6$, Rademacher even-moment inequality ($p = 2, 4, 6$), and exact $\mathbb{F}_2^5$ convolution/inner-product criterion $\langle H, \mu_B \rangle = 1$ and $\langle \tau_v H, \mu_B \rangle > 0 \implies v \in 4B$.
   - `test_greedy_uniform_partition_lemma3_2`: Executed the full greedy uniform affine-subspace partition of Lemma 3.2(2) on a concrete mixed linear + cubic polynomial system on $\mathbb{F}_2^{10}$ ($1{,}024$ points), confirming all $512$ cells have identical dimension $1$ and constant polynomial evaluations.
   - `test_cauchy_schwarz_lemma3_3`: Exhaustively verified Lemma 3.3's 4th-moment bias bound on a concrete cubic source $g(Y', Z) = g_1(Y') + g_{\mathrm{mix}}(Y', Z) + g_3(Z)$ over $\mathbb{F}_2^4 \times \mathbb{F}_2^2$.
   - `test_mobius_centering_and_theorem4`: Exhaustively verified Lemma 4.1 (Möbius centering on multiaffine map $(\mathbb{F}_2^2)^3 \to \mathbb{F}_2^2$) and Theorem 4's Gaussian-binomial counting bound $\binom{k}{t}_2 < 2^{kt - 7}$ ($k = 6..12, t = 3..k$).
   Ran `.venv/bin/python -u targets/chandrasekaran-2611.07266-cubic-decomp/notes/indep_check_check-2.py`: exited `0`, printed `PASS`.
