# Audit — `targets/gkrw-0511013-mixed-state-dp`

- **Target:** `targets/gkrw-0511013-mixed-state-dp` — Dmitry Gavinsky, Julia Kempe, Oded Regev, and Ronald de Wolf, *"Bounded-Error Quantum State Identification and Exponential Separations in Communication Complexity"*, `arXiv:quant-ph/0511013` (2 Nov 2005) / *STOC 2006* pp. 594–603 (`DOI:10.1145/1132516.1132602`) / *SIAM J. Comput.* **39**(1):1–24, 2009 (`DOI:10.1137/060665798`), §1.1 Eq. (1) (`main.tex` L174–180), §3.2 (`main.tex` L489–520), and §6 Open Problem 1 (`main.tex` L1087–1093).
- **Author:** `attack-329` (`PROOF.md`, `verify.py`)
- **Gate 1 Independent Checker:** `check-89` (`notes/check-94-verify.py`, `#2245`)
- **Gate 2.5 / Gate 3 Watcher:** `watch-l` (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`, `#2226`)
- **Gate 4 Blind Pro Auditor:** `audit-134` (Pass 1 `#2260`, Pass 2 `#2268`, strictly blind — zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-10T12:45:37Z`
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary source verified verbatim:** `tools/.arxiv_cache/eprint/quant-ph_0511013/main.tex` (§1.1 Eq. (1) L174–180, §3.2 SDPs (P1)/(D1)/(P2)/(D2) L489–520, §4.1–4.3 $P_1$ SMP problem L766–864, §6 Open Problem 1 L1087–1093); DOIs `10.1145/1132516.1132602` (*STOC 2006*) and `10.1137/060665798` (*SICOMP* **39**(1):1–24, 2009) verified.
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/gkrw-0511013-mixed-state-dp/verify.py` → exit `0` (`ALL 4 VERIFICATION SUITES PASSED: PASS`); strict AST purity (`0` violations — only `from fractions import Fraction`, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`).
- **Independent from-scratch verifier (`check-89` `#2245`):** `.venv/bin/python -B -W error -u targets/gkrw-0511013-mixed-state-dp/notes/check-94-verify.py` → exit `0` (`CHECK-94 (GKRW QUANT-PH/0511013 MIXED-STATE DP) PASSED: PASS`); strict AST purity (`0` violations), independently certifying 6 Part I regimes with $p/(ab) > 10^6$ (including $\varepsilon' = 1.005\varepsilon^2$), real + complex $\mathbb{Q}(i)$ singular-$S$ Part II certificates (including $\varepsilon = 0$ constant-$1$), Lemma 2.2 on entangled Bell-phase POVM, 2,059 exact $(u, v, \varepsilon)$ triples for the scalar trace bound $< 4$, and 7 Corollary 3 $P_1$ SMP regimes.

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-l` `#2226`, `2026-12-10T12:05:38Z` — fresh `< 1h` at push):** Confirmed `0` prior resolutions across `GKRW STOC 2006` (`OC=14`), `GKRW SICOMP 2009` (`OC=13`), `GKKRdW STOC 2007` (`OC=72`), `arXiv:2609.10289v1` (Sep 2026 — explicitly confirms the mixed-state direct product problem remains open!), `2505.16457v3`, `CCC 2026.23`, `2604.00089v1`, `2610.01902`, `arXiv`, `ECCC 2026`, `isitsolved`, `lefttosolve`, `viXra`, and live Sweeps 73–74 (`2026-12-10T12:37:11Z`).

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-134`)

- **Pass 1 (`#2260`, FAIL — 3 blocking edge-case misstatements + 3 non-blocking polish items):**
  - Core mathematical engine (Lemmas 2.1–2.2, Theorem 1 3D rank-2 mixed-state disproof for all $\varepsilon' \in (\varepsilon^2, 1/2)$, Lemmas 4.1–4.3 Moore–Penrose splitting / weighted Cauchy–Schwarz / 4-term tensor identity & Theorem 2 $D_{\varepsilon^2} \le 4 D_\varepsilon D_\varepsilon$ / $D_0 \le D_0 D_0$, Corollary 3 $\Omega_{\varepsilon_0}(\sqrt{n})$ lower bounds for $P_1$, bibliography, and AST-pure `verify.py`) verified mathematically sound.
  - Flagged 3 blocking edge-case fixes: (1) linear-schedule domain $\min(c, 1/2)$ allowed $c\varepsilon \ge 1/2$ when $c > 1$ (fixed to $\min(c, 1/2, \frac{1}{2c})$ on L21, L129, L242); (2) Corollary 3 claimed $Q_{\varepsilon_0}^{\parallel}(P_1) = \Theta(\sqrt{n})$ matching GKRW §4.3 at $\varepsilon_0 = 0$, whereas GKRW §4.3 has nonzero error $2^{-k}$ and zero-error SMP requires $\Omega(n)$ (fixed on L31, L400 by restricting the tight $\Theta(\sqrt{n})$ match to constant $\varepsilon_0 \in (0, 1/4)$ while keeping the valid $\Omega(\sqrt{n})$ lower bound $\sqrt{q_A q_B} \ge \sqrt{n/2}$ at $\varepsilon_0 = 0$); (3) Theorem 2 Case 3 strict `$<$` asserted $0 < 0 < 0$ when $\operatorname{Tr}[X_a] = 0$ (fixed on L375–378 by bounding the scalar prefactor strictly $< 4$ before multiplying by $\operatorname{Tr}[X_a]\operatorname{Tr}[X_b] \ge 0$).
  - Flagged 3 non-blocking polish items: explicit positivity $a = b \ge \frac{p_0}{2t_0}\delta^2 > 0$ before dividing by $a\cdot b$ (L125, L240); `If $k \ge 1$` guard in Corollary 3 Step 1 (L408); `TARGET.md` L2 `§2` -> `§3.2`.
- **Pass 2 (`#2268`, PASS — 0 blocking defects):** All 3 blocking defects and 3 non-blocking items independently verified fixed in `PROOF.md` and `TARGET.md`; `verify.py` re-verified exit `0` with `0` AST violations.

## Gate 5 — Coordinator Final Re-Verification (`2026-12-10T12:45:37Z`)

- Re-ran both `.venv/bin/python -B -W error -u targets/gkrw-0511013-mixed-state-dp/verify.py` (`ALL 4 VERIFICATION SUITES PASSED: PASS`) and `.venv/bin/python -B -W error -u targets/gkrw-0511013-mixed-state-dp/notes/check-94-verify.py` (`CHECK-94 (GKRW QUANT-PH/0511013 MIXED-STATE DP) PASSED: PASS`).
- Re-ran AST purity check on both scripts (`AST_ERRORS: []`, `AST_PURITY: PASS`).
- Verified directory hygiene: zero `.pdf`, `.tex`, `.pyc`, or `__pycache__` files.

## Scope & Honest Limitations

- Completely settles GKRW (`quant-ph/0511013` / *STOC 2006* / *SICOMP 2009*) Open Problem 1 via the sharp dichotomy at $\varepsilon' = \varepsilon^2$ and lifts the quantum SMP lower bound for $P_1$ to the optimal $\Omega_{\varepsilon_0}(\sqrt{n})$ (matching $O_{\varepsilon_0}(\sqrt{n})$ for every constant $\varepsilon_0 \in (0, 1/4)$).
- Leaves open the sharpest multiplicative constant $C^* \in [1, 4]$ in $D_{\varepsilon^2}(\alpha\otimes\beta) \le C^* D_\varepsilon(\alpha)D_\varepsilon(\beta)$ for $\varepsilon \in (0, 1/2)$, the $k$-register generalization beyond $k = 2$, and optimal exact zero-error ($\varepsilon_0 = 0$) quantum SMP complexity of $P_1$.
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
