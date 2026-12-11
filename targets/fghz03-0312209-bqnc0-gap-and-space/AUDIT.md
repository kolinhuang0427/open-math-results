# Audit Report — `targets/fghz03-0312209-bqnc0-gap-and-space`

- **Target:** Fenner–Green–Homer–Zhang (2003 / `arXiv:quant-ph/0312209v2` / *FCT 2005* LNCS 3623 pp. 44–55, `doi:10.1007/11537311_5`, `eqnc.tex` §Conclusions, open questions, and further research, L1139–1161) — Space/Parallel Depth Upper Bounds and Depth Barriers for Constant-Depth Quantum Decision Classes (`BQNC^0`) (**23 years open**).
- **Verdict:** **`PASS`** (all 5 `CHARTER.md` gates cleared; Pass-2 strictly blind Pro adversarial audit PASS with zero remaining defects).
- **Result Label:** `written proof, internally audited`
- **Audit Completed (UTC):** `2026-12-11T06:44Z`

---

## Gate 1 — Primary-Source Alignment & Independent Mechanical Verification (`check-123`, `#2829`)

- **Primary-source check:** Verified verbatim against `tools/.arxiv_cache/eprint/quant-ph_0312209/eqnc.tex` (§3 Theorem 3.7 / Corollary 3.8 / L1094 threshold $\delta_C$, §Conclusions L1139–1161) and Crossref DOI `10.1007/11537311_5`. Confirmed proper attribution of Q3 in $\mathrm{P}$ to Coudron–Gullans–Nelson–Rajakumar–Tan (`arXiv:2610.02146v1`, Oct 2026) — not claimed as novel.
- **Independent from-scratch verifier:** `notes/check-135-verify.py` (0 imports from `verify.py`, strict AST purity: 0 `float`/`complex`/`ast.Div`/`ast.Pow`/`pow()`/`random`/float-`math`/3rd-party) checked:
  - **(a)** Theorem 1 (AM–GM/union bound, sharpness, Liouville separation across 9 circuits) & Lemma 2.2 (Lagrange inversion degrees 1–5).
  - **(b)** Lemma 4.2 (Penrose + partition + deletion–contraction) & Lemma 5.2 (chromatic-Kronecker Ursell evaluation) across all 1,099 labeled graphs ($n = 1..5$).
  - **(c)** Lemma 5.1 canonical nested-DFS cluster codes (1,603 roundtrips + full $K_4$ at $M = 4$ + 13 invalid codes) & canonical forest codes (35 sets).
  - **(d)** Lemmas 4.1/4.3/4.4 & Theorems 2/3 (Kotecký–Preiss $K = 1..20$, precision, inclusion–exclusion, polymer $Z(G)$, vertex-pinned cluster expansion on 3 entangled circuits).
  - **(e)** Theorem 4 (DAG squaring, multiplication matrices, Hoeffding amplification, padding) & Proposition 5 (tally encoding, pairing, Book binary padding).
  - **(f)** Strict AST purity audit on both `verify.py` and `notes/check-135-verify.py` (0 violations).

---

## Gates 2, 2.5 & 3 — Novelty Verification (`watch-r`, `#2800`, `#2890`, refreshed `2026-12-11T06:39Z`)

- **Gate 2 & Gate 2.5:** Documented in `notes/novelty-gate2.md` and `notes/novelty-gate2.5.md`.
- **Gate 3 (`notes/novelty-gate3.md`, `< 1h` fresh at `2026-12-11T06:39Z`):** Full 2003–Dec 2026 sweep via OpenCitations v2 (`FGHZ05_FCT` all `13/13` citers resolved), arXiv (`2610.02146v1` [Q3 in `P` only, properly credited], `2512.10134`, `2507.10329`, `2609.18907v1`, live Dec 11 delta), ECCC 2026 (`0` hits), `viXra`, GitHub trackers, and synonym sweeps (zero `dblp.org` scraping). **Verdict: `PASS — NOVEL / OPEN` for Q1 & Q2, 0 collisions.**

---

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-180`, `#2843`, `#2891`)

- **Blindness protocol:** `audit-180` audited `TARGET.md`, `PROOF.md`, `verify.py`, and cached `eqnc.tex` with **zero access to `notes/*`** and zero edits to target files.
- **Pass-1 findings (`#2843`):** Confirmed soundness of Theorems 1–4 and Proposition 5; flagged 7 precision/proof fixes (Theorem 4(b) literal $\delta_C := 1 - 2^{-(2\,\mathrm{depth}(C)+1)}$ threshold, Lemma 4.2 $|\psi(H)| \le \min(|\mathcal{T}(H)|, (r-1)!)$, Theorem 4(b) exact $O(1)$-depth $X/\mathrm{CNOT}/\mathrm{Toffoli}$ gate-set hypothesis, Lemma 2.2 $\mathrm{denom}(r_0) \mid q_0$ & nearest-integer rounding, real-part basis projection $\operatorname{Re}(\omega_i)$, Lemma 5.1(2) $\sigma/\sigma^*$ notation & $O(\log M)$-bit bracket scans, empty-set hygiene & Check 7 $n(m)$ verification).
- **Pass-2 re-audit (`#2891`):** Verified all 7 fixes cleanly resolved with zero regressions; re-ran `.venv/bin/python -B -W error -u targets/fghz03-0312209-bqnc0-gap-and-space/verify.py` (exit 0, all 7 checks passed, `BAD: []`). **Verdict: `PASS` (0 remaining defects).**

---

## Gate 5 — Coordinator Final Verification (`2026-12-11T06:42Z`, `task-14410`)

Re-executed directly by coordinator immediately prior to commit/push:
- `.venv/bin/python -B -W error -u targets/fghz03-0312209-bqnc0-gap-and-space/verify.py` → **exit `0`**, zero warnings, Checks 1–7 passed, `PASS`.
- `.venv/bin/python -B -W error -u targets/fghz03-0312209-bqnc0-gap-and-space/notes/check-135-verify.py` → **exit `0`**, zero warnings, Checks (a)–(f) passed, `CHECK-135 INDEPENDENT VERIFICATION: PASS`.
- Coordinator AST purity audit on both scripts: `AST_ERRS: []` (both scripts).
- Directory hygiene audit (`find targets/fghz03-0312209-bqnc0-gap-and-space`): clean — contains only canonical proof/verifier/audit/notes files (zero `.pdf`, `.tex`, `.pyc`, `__pycache__`, or stray files).
