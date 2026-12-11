# Audit Report — `targets/rsv00-0007021-qbitprobe-neg1sided`

- **Target:** Radhakrishnan–Sen–Venkatesh (2000 / `arXiv:quant-ph/0007021v4` / *FOCS 2000* `doi:10.1109/sfcs.2000.892143` / *Algorithmica* **34**(4):462–479, 2002 `doi:10.1007/s00453-002-0979-0`, `quantset.tex` §Conclusion and open problems, L1322–1344) — Negative One-Sided Error Quantum Bit-Probe Complexity of Static Set Membership (**26 years open**).
- **Verdict:** **`PASS`** (all 5 `CHARTER.md` gates cleared; Pass-2 strictly blind Pro adversarial audit PASS with zero remaining defects).
- **Result Label:** `written proof, internally audited`
- **Audit Completed (UTC):** `2026-12-11T06:33Z`

---

## Gate 1 — Primary-Source Alignment & Independent Mechanical Verification (`check-124`, `#2853`)

- **Primary-source check:** Verified verbatim against `tools/.arxiv_cache/eprint/quant-ph_0007021/quantset.tex` (§2.1 model L434–520, §3 two-sided $\delta^{-1/6}$ proof L825–996, §Conclusion open problem L1332–1343) and Crossref DOIs (`10.1109/sfcs.2000.892143`, `10.1007/s00453-002-0979-0`, `10.1137/S0097539702405292`, `10.1145/335305.335357`).
- **Independent from-scratch verifier:** `notes/check-136-verify.py` (0 imports from `verify.py`, strict AST purity: 0 `float`/`complex`/`ast.Div`/`ast.Pow`/`pow()`/`random`/float-`math`/3rd-party) checked:
  - **(a) Theorem 1 & Corollaries 1.1–1.2:** Lemma 3.1 exact union bounds across 6 regimes, $L=2$ and Scheme B ($m = 4490 > s = 4288$) exact expander peeling/trimming/unitarity, sequential 2-probe and coherent $p = 2, 3$ Toffoli circuits.
  - **(b) Theorem 2 & Corollary 2.1:** Theorem 2 exact Rademacher tail union bounds + exhaustive 4,220 Scheme A evaluations (worst FP $= 49/64$); Kerdock code 28/28 $\mathbb{F}_2$-rank-4 pairs, 127 exact rational $32 \times 32$ unitaries, 16,256 exact mat-vec evaluations (exact `Yes` $= 1$ on $S$, max FP $= 1/16$), classical $m \le 17$ proof.
  - **(c) Theorem 3 & Corollary 3.1:** Lemma 5.1 (real & complex embeddings), binomial inequalities, Theorem 3 ($p = 1..4$, Cases 1 & 2), Corollary 3.1 corrected $\tilde{\delta}$ chain ($p = 1..4$).
  - **(d) AST Purity:** Both `verify.py` and `notes/check-136-verify.py` pass with 0 violations.
- **Minor Gate 3 metadata nits flagged by `check-124` (`#2853`):** All 3 fixed in `notes/novelty-gate3.md` prior to commit (`BMRV00_STOC` DOI `.335357`, `dW13_ECDS` authors Chen–Grigorescu–de Wolf, Romashchenko *Theory Comput. Syst.* 2014).

---

## Gates 2, 2.5 & 3 — Novelty Verification (`watch-w`, `#2824`, `2026-12-11T05:56Z`)

- **Gate 2 & Gate 2.5:** Documented in `notes/novelty-gate2.md` and `notes/novelty-gate2.5.md`.
- **Gate 3 (`notes/novelty-gate3.md`, `< 1h` fresh at push time):** Full 2000–Dec 2026 citation and literature sweep across OpenCitations v2 + OC Meta v1 (`RSV00_FOCS` 3/3, `RSV02_Alg` 1/1, `BMRV02_SICOMP` 54/54, `SV01_ICALP` 4/4, `NRR13_Survey` 15/15, `Rom14_MST` 1/1, `dW13_ECDS` 8/9, `KdW04_JCSS` 90/104), live arXiv API (20 queries), direct `.tex` inspection of recent near misses (`arXiv:2610.06702v1` [Oct 2026, exact $t \ge 2$], `arXiv:2610.19706` [Oct 2026, classical exact], `arXiv:2609.14559` [Sep 2026, classical dynamic], `arXiv:2112.14954` [ICALP 2022, exact], `arXiv:1308.0833`, `arXiv:1102.5538`), GitHub trackers, ECCC, and `viXra` (zero `dblp.org` scraping). **Verdict: `PASS — NOVEL / OPEN`, 0 collisions.**

---

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-181`, `#2849`, `#2869`)

- **Blindness protocol:** `audit-181` audited `TARGET.md`, `PROOF.md`, `verify.py`, and cached primary source `quantset.tex` with **zero access to `notes/*`** and zero edits to target files.
- **Pass-1 findings (`#2849`):** Confirmed mathematical soundness of Theorems 1–3 and Corollaries 1.1–2.1; flagged (1) Corollary 3.1 line 358 inequality slip `$4\delta \le 1/2$` (false for $p \ge 2$; fixed to `$\tilde{\delta} \le \min(4\delta, 1/2)$`), (2) minor tensor-notation/model clarifications in §3.4/§4.2, and (3) citation completeness.
- **Pass-2 re-audit (`#2869`):** Verified all fixes cleanly resolved with zero regressions; re-ran `.venv/bin/python -B -W error -u targets/rsv00-0007021-qbitprobe-neg1sided/verify.py` (exit 0, all 6 suites passed). **Verdict: `PASS` (0 remaining defects).**

---

## Gate 5 — Coordinator Final Verification (`2026-12-11T06:29Z`, `task-14312`)

Re-executed directly by coordinator immediately prior to commit/push:
- `.venv/bin/python -B -W error -u targets/rsv00-0007021-qbitprobe-neg1sided/verify.py` → **exit `0`**, zero warnings, `ALL 6 EXACT VERIFICATION SUITES PASSED! PASS`.
- `.venv/bin/python -B -W error -u targets/rsv00-0007021-qbitprobe-neg1sided/notes/check-136-verify.py` → **exit `0`**, zero warnings, `ALL 4 INDEPENDENT GATE-1 CHECKS (a, b, c, d) PASSED!`.
- Coordinator AST purity audit on both scripts: `AST_ERRS: []` (both scripts).
- Directory hygiene audit (`find targets/rsv00-0007021-qbitprobe-neg1sided`): clean — contains only canonical proof/verifier/audit/notes files (zero `.pdf`, `.tex`, `.pyc`, `__pycache__`, or stray files).
