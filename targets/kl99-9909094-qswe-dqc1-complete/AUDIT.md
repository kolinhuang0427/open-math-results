# Audit Report — `targets/kl99-9909094-qswe-dqc1-complete`

- **Target:** Knill–Laflamme (1999 / `arXiv:quant-ph/9909094v1` / *Inform. Process. Lett.* **79**(4):173–179, 2001 `doi:10.1016/s0020-0190(00)00222-2`, `main.tex` §4–5 L345–355 & L568–584) — Fixed-Constant-Bias (`1/2`) `DQC1`-Completeness of `net1_est`, `uo_est`, and `estimate_dqc1(4,3)` + Single-Shot Inverse-Polynomial Error Reduction in $Q_{[1]}P$ (Fujii et al. *ICALP 2016* Open Problem 2) (**27 years open**).
- **Verdict:** **`PASS`** (all 5 `CHARTER.md` gates cleared; Pass-2 strictly blind Pro adversarial audit PASS with zero remaining defects).
- **Result Label:** `written proof, internally audited`
- **Audit Completed (UTC):** `2026-12-11T06:45Z`

---

## Gate 1 — Primary-Source Alignment & Independent Mechanical Verification (`check-121`, `#2831`)

- **Primary-source check:** Verified verbatim against `tools/.arxiv_cache/eprint/quant-ph_9909094/main.tex` (§3–5, Eq. (10), (12)–(15), Problems 4, 6, 9, Theorem 14) and Fujii et al. (`arXiv:1509.07276`, *LIPIcs.ICALP.2016.13*, Theorems 4–5, Open Problem 2). Verified DOIs (`10.1016/s0020-0190(00)00222-2`, `10.4230/LIPIcs.ICALP.2016.13`, `10.22331/q-2019-10-07-190`).
- **Independent from-scratch verifier:** `notes/check-133-verify.py` (0 imports from `verify.py`, strict AST purity: 0 `float`/`complex`/`ast.Div`/`ast.Pow`/`pow()`/`random`/float-`math`/3rd-party) checked:
  - **(a)** Symbolic Lemmas 2.2/2.3, $Q_8$ `CZ` decompositions, 3-qubit ($16 \times 16$) eq. (5), and Lemma 2.4 ($\mu = 0$ and entangling circuits).
  - **(b)** Eqs. (1)–(2) (`(3,4)` vs `(4,3)`), Lemma 4.1, all 64 cases of Lemma 4.2, Lemma 4.3 Clifford weight reduction, $SO(4)/\mathbb{Z}[i]$ irrationality, and Lemma 4.5 exact QSWE identity.
  - **(c)** Lemma 5.1 ($k = 1, w = 2$), Lemma 5.2 ($K = 1..9$ + Hoeffding), interleaved 4-layer QSP Bloch simulation, and Theorem 3 error budget.
  - **(d)** Theorem 1/2 bounds, gate counts, interval updates, and 10-iteration boundary binary searches.
  - **(e)** Strict AST purity audit on both `verify.py` and `notes/check-133-verify.py` (0 violations).

---

## Gates 2, 2.5 & 3 — Novelty Verification (`watch-r`, `#2792`, `#2846`, `#2890`, refreshed `2026-12-11T06:39Z`)

- **Gate 2 & Gate 2.5:** Documented in `notes/novelty-gate2.md` and `notes/novelty-gate2.5.md`.
- **Gate 3 (`notes/novelty-gate3.md`, `< 1h` fresh at `2026-12-11T06:39Z`):** Full 1999–Dec 2026 citation-graph sweep via OpenCitations v2 + Crossref (`KL01_IPL` 22 citers, `FMTY16_ICALP` all `6/6` resolved, `SJ08_QIC` 35 citers), 2024–Dec 2026 arXiv sweeps (`2611.26231v1`, `2604.01519v3`, `2509.14443`, `1509.07276v1`, live Dec 11 delta), ECCC 2026 (`0` hits), `viXra`, GitHub trackers, and synonym sweeps (zero `dblp.org` scraping). **Verdict: `PASS — NOVEL / OPEN`, 0 collisions.**

---

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-178`, `#2819`, `#2879`)

- **Blindness protocol:** `audit-178` audited `TARGET.md`, `PROOF.md`, `verify.py`, and cached `main.tex` with **zero access to `notes/*`** and zero edits to target files.
- **Pass-1 findings (`#2819`):** Confirmed mathematical soundness of Lemmas 2.1–5.2 and Theorems 1–3; flagged 5 concrete fixes (`Problem uo_est` exact KL99 real gate set under both two-sided and positive-only conventions, Corollary 5.3 gate-set compilation into KL99 Pauli rotations, `CZ` phase cancellation & `e^{-i\pi/4 Y_A} \in SU(2)` preparation, minor intermediate constant tightenings L180/L360, and exact citation/complexity accounting for BGT `2112.02040` Thm. 3.1, Haah `1806.10236` §3–4, and KL99 Eqs. (10), (12)–(15)).
- **Pass-2 re-audit (`#2879`):** Verified all 5 fixes cleanly resolved with zero regressions; re-ran `.venv/bin/python -B -W error -u targets/kl99-9909094-qswe-dqc1-complete/verify.py` (exit 0, all 7/7 suites passed, 0 AST violations). **Verdict: `PASS` (0 remaining defects).**

---

## Gate 5 — Coordinator Final Verification (`2026-12-11T06:43Z`, `task-14346`)

Re-executed directly by coordinator immediately prior to commit/push:
- `.venv/bin/python -B -W error -u targets/kl99-9909094-qswe-dqc1-complete/verify.py` → **exit `0`**, zero warnings, `ALL 7/7 EXACT VERIFICATION SUITES PASSED`.
- `.venv/bin/python -B -W error -u targets/kl99-9909094-qswe-dqc1-complete/notes/check-133-verify.py` → **exit `0`**, zero warnings, `ALL 5/5 INDEPENDENT GATE-1 VERIFICATION SUITES PASSED`.
- Coordinator AST purity audit on both scripts: `AST_ERRS: []` (both scripts).
- Directory hygiene audit (`find targets/kl99-9909094-qswe-dqc1-complete`): clean — contains only canonical proof/verifier/audit/notes files (zero `.pdf`, `.tex`, `.pyc`, `__pycache__`, or stray files).
