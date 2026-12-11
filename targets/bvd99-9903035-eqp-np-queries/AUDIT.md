# Audit Report — `targets/bvd99-9903035-eqp-np-queries`

- **Target:** Buhrman–van Dam (1999 / `arXiv:quant-ph/9903035v1` / *CCC 1999* pp. 149–156, `doi:10.1109/ccc.1999.766273`, `main.tex` §3 Cor. 1 / Thm. 4, §4 Thm. 6, §5 Open Problems L802–822) — Exact Quantum Bounded-Query Complexity to an `NP` Oracle (**27 years open**).
- **Verdict:** **`PASS`** (all 5 `CHARTER.md` gates cleared; Pass-2 strictly blind Pro adversarial audit PASS with zero remaining defects).
- **Result Label:** `written proof, internally audited`
- **Audit Completed (UTC):** `2026-12-11T06:45Z`

---

## Gate 1 — Primary-Source Alignment & Independent Mechanical Verification (`check-122`, `#2838`)

- **Primary-source check:** Verified verbatim against `tools/.arxiv_cache/eprint/quant-ph_9903035/main.tex` (Cor. 1 `cor:2in1`, Thm. 3 `thm:2kversusk`, Thm. 4 `thm:quantum-bin-search`, Thm. 6 `thm:quantum-functions-NP`, §5 L802–822) and verified DOIs (`10.1109/ccc.1999.766273`, `10.1109/CCC.2003.1214419`, `10.1007/s00453-002-0976-3`, `10.1103/PhysRevA.75.032335`).
- **Independent from-scratch verifier:** `notes/check-134-verify.py` (0 imports from `verify.py`, strict AST purity: 0 `float`/`complex`/`ast.Div`/`ast.Pow`/`pow()`/`random`/float-`math`/3rd-party) checked:
  - **(a)** Exact rational lifting (`Theorem 1`), $\mathrm{OSP}(2,6)$ full $O(504,\mathbb{Q})$, nontrivial $\mathrm{MP}(3,10)$ ring $O(1280,\mathbb{Q})$, $\mathrm{OSP}(3,56)$ & $\mathrm{MP}_{85}$ Fejér–Riesz rational SOS certificates, and Lemma 2.1 strictification inequalities.
  - **(b)** Exhaustive Census + 1-Query Bernstein–Vazirani ($M = 1..4$, $w = 0$, unentangled catalyst, reversible) + exact $\pi/\ln 2/\exp$ bounds.
  - **(c)** $\mathrm{MP}_7$ 6-integer dual SDP (exact $LDL^T$ on $P, Q$ + 25 matrices), $\mathrm{MP}_6/\mathrm{MP}_3$/Cor. 4.1, Odd-Hilbert Adversary, and Lemma 3.2.
  - **(d)** Theorem 4 oracle-lifting inequalities (`Bad_j` pruning, $W_0 \le M^2$, BBBV, block sizes, non-adaptive transition bounds).
  - **(e)** Strict AST purity audit on both `verify.py` and `notes/check-134-verify.py` (0 violations).

---

## Gates 2, 2.5 & 3 — Novelty Verification (`watch-v`, `#2793`; `watch-r`, `#2890`, refreshed `2026-12-11T06:39Z`)

- **Gate 2 & Gate 2.5:** Documented in `notes/novelty-gate2.md` and `notes/novelty-gate2.5.md`.
- **Gate 3 (`notes/novelty-gate3.md`, `< 1h` fresh at `2026-12-11T06:39Z`):** Full 1999–Dec 2026 sweep resolving **all `119/119`** unique OpenCitations v2 citing DOIs across `BVD99`, `HNS02`, `CLP07`, and `BSS03`, direct `.tex` inspection of `arXiv:2609.34293` (Carolan–Childs Sep 2026, properly cited and isolated in §8), `2503.21090`, `quant-ph/0102078`, `1001.0018`, `0804.1440`, live arXiv API (16 queries + Dec 11 delta), ECCC 2026 (`0` hits), `viXra`, GitHub trackers, and synonym sweeps (zero `dblp.org` scraping). **Verdict: `PASS — NOVEL / OPEN`, 0 collisions.**

---

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-179`, `#2828`, `#2877`)

- **Blindness protocol:** `audit-179` audited `TARGET.md`, `PROOF.md`, `verify.py`, and cached `main.tex` + `2609.34293/main.tex` with **zero access to `notes/*`** and zero edits to target files.
- **Pass-1 findings (`#2828`):** Confirmed mathematical soundness of Theorems 1–4 and Corollaries 4.1–4.3; flagged 10 concrete fixes (Lemma 3.2 left-endpoint Riemann sum monotonicity replacing inverted midpoint convexity, Cor. 4.3(3) even-$M$ floor $\lfloor(C_\epsilon(e^\pi-\epsilon)^k - 1)/2\rfloor$, explicit attribution to Montanaro *IPL* 2010 and Koiran–Landes–Portier–Yao *WoLLIC 2008* / *JCSS* 2010, §8 transparent disclosure separating the sharp $e^\pi$ asymptotic rate relying on `arXiv:2609.34293` from the 100% self-contained unconditional disproof of `BVD99` Open Problem 2 for all $k \ge 3$, plus 6 minor precision/citation fixes).
- **Pass-2 re-audit (`#2877`):** Verified all 10 items cleanly resolved with zero regressions; re-ran `.venv/bin/python -B -W error -u targets/bvd99-9903035-eqp-np-queries/verify.py` (exit 0, Checks 1–6 passed, 0 AST violations). **Verdict: `PASS` (0 remaining defects).**

---

## Gate 5 — Coordinator Final Verification (`2026-12-11T06:43Z`, `task-14346`)

Re-executed directly by coordinator immediately prior to commit/push:
- `.venv/bin/python -B -W error -u targets/bvd99-9903035-eqp-np-queries/verify.py` → **exit `0`**, zero warnings, Checks 1–6 passed, `PASS`.
- `.venv/bin/python -B -W error -u targets/bvd99-9903035-eqp-np-queries/notes/check-134-verify.py` → **exit `0`**, zero warnings, Checks (a)–(e) passed, `CHECK-134-PASS`.
- Coordinator AST purity audit on both scripts: `AST_ERRS: []` (both scripts).
- Directory hygiene audit (`find targets/bvd99-9903035-eqp-np-queries`): clean — contains only canonical proof/verifier/audit/notes files (zero `.pdf`, `.tex`, `.pyc`, `__pycache__`, or stray files).
