# Blind Adversarial Audit Receipt — `targets/zhang-0603034-qls-grid4-gap`

- **Target:** `targets/zhang-0603034-qls-grid4-gap`
- **Primary Sources:**
  - Shengyu Zhang, *"New upper and lower bounds for randomized and quantum Local Search"*, `arXiv:quant-ph/0603034` (`LocalSearch.tex` §1 L132–135, L189–193 & §6 L2038–2069) / *STOC 2006* (`DOI:10.1145/1132516.1132605`)
  - Shengyu Zhang, *"Tight Bounds for Randomized and Quantum Local Search"*, *SIAM J. Comput.* **39**(3):948–977 (2009), `DOI:10.1137/06066775x` (§6)
- **Blind Pro Auditor:** `audit-118` (strictly blind — zero access to `notes/*`)
- **Independent Gate 1 Verifier:** `check-78` (`notes/check-78-verify.py`)
- **Gate 3 Novelty Receipt:** `2026-12-10T09:09:20Z` (`watch-l`, `notes/novelty-gate3.md`, `PASS — 100% NOVEL`)
- **Status Label:** `written proof, internally audited` (not externally peer reviewed; not yet Lean-checked)

## Pass 1 (`audit-118`, `#2030`, `2026-12-10T09:30:36Z`) & Gate 1 (`check-78`, `#2027`, `2026-12-10T09:27:45Z`)

- **Mathematical soundness:** **100% PASS** — zero mathematical gaps, off-by-one bugs, or edge-case defects across Lemma 1 (folding map $\phi_\alpha$, preimage disjointness, symmetry, double stochasticity, $|y-x| \le s$, $K_s(x,y) \le \frac{2}{2s+1}$, composition stability, monotone-then-wait $3q$ and $5q$ passing bounds with zero factor-of-$s'$ loss), Lemma 2 (4-adic ruler sum $\le 4M$, interval max $\ge s^*(j-k')$, exact geometric series bounds $< 15 + M/(\alpha-1)^{m/2}$ and $< 4 + M/(\alpha-1)^m$ for all $m \ge 3$), Lemma 3A–3C (explicit threshold $n_0(d) = (4d)^{\lceil 3(d-1)/(d-3)\rceil}$, greedy packing, pairwise-disjoint concentric-shell U-turns across both directions $s_{\mathrm{dir}} \in \{+1,-1\}$ and even/odd $n$, unique local minimum $v_{\mathrm{end}}(X)$, coherent 4-query unitary reduction $Q_2(\mathrm{Path}_P) \le 4\cdot QLS([n]^d)$), Lemma 4 (Types 1–4 partition, deterministic $j(i)$, causality $k \le j(i)$, product passing bound $\bar P(k', j)$), and Theorems 1–2 (exact Markov weights $w(X,Y) = \mu(X)\mu(Y)/\mu_{<k}(X)$, $w_X > \frac{38}{75}M\mu(X)$, $u_{X,i}=v_{X,i} < 37\mu(X)$, POVM Cauchy–Schwarz $1 - 2\sqrt{2}/3 > 1/18$, final constant $340{,}992\cdot (d-1)\cdot 2^{d-1}$).
- **4 minor verifier / citation / doc fixes flagged in Pass 1 (all fixed prior to Pass 2):**
  1. `verify.py` L238–241: tightened Suite 2 odd-$m$ assertion from UB-vs-UB comparison to strict `assert sum_half_ub < rhs_lb`.
  2. `PROOF.md` L443: aligned Suite 3 config list verbatim with `verify.py` L251–257 (`[12]^3`, `[13]^3`, `[18]^3`, `[19]^3`, `[14]^4`).
  3. `PROOF.md` L42 & `TARGET.md` L62: corrected Sun–Yao *Algorithmica* **55**(3) page range from `429–438` (*FOCS 2006* pages) to `576–600`.
  4. `PROOF.md` L68: corrected `LocalSearch.tex` section numbers from §4.2.1/§4.2.2 to §4.2.2/§4.2.3.

## Pass 2 (`audit-118`, `#2039`, `2026-12-10T09:36:02Z`): **PASS**

- Re-verified all 4 surgical fixes and re-ran `.venv/bin/python -B -W error -u targets/zhang-0603034-qls-grid4-gap/verify.py` -> exit `0` (`ALL 6 VERIFICATION SUITES PASSED: PASS`, pure-stdlib AST-clean).
- Independent from-scratch Gate 1 verifier `.venv/bin/python -B -W error -u targets/zhang-0603034-qls-grid4-gap/notes/check-78-verify.py` -> exit `0` (`ALL 6 INDEPENDENT CHECK-78 VERIFICATION SUITES PASSED`, pure-stdlib AST-clean).
- **Verdict:** **PASS** (zero blocking or non-blocking defects remaining).
