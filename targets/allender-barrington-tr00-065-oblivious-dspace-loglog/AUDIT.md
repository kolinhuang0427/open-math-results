# Audit Report — `targets/allender-barrington-tr00-065-oblivious-dspace-loglog`

- **Target:** Eric Allender and David Mix Barrington (2000 / `ECCC TR00-065` §5 Theorem 5.4 pp. 17–18; extended with William Hesse as `ECCC TR01-033` / *CCC 2001* §6 Theorem 6.4 and `HAB02` *J. Comput. Syst. Sci.* **65**(4):695–716, 2002 `doi:10.1016/S0022-0000(02)00025-9` §7 Theorem 7.1) — Oblivious vs. Non-Oblivious $\mathrm{DSPACE}(\log\log n)$ and Uniform Polylog-Width Branching Programs (**26 years open**).
- **Verdict:** **`PASS`** (all 5 `CHARTER.md` gates cleared; Pass-2 strictly blind Pro adversarial audit PASS with zero remaining defects).
- **Result Label:** `written proof, internally audited`
- **Audit Completed (UTC):** `2026-12-11T07:12Z`

---

## Gate 1 — Primary-Source Alignment & Independent Mechanical Verification (`check-125`, `#2876`)

- **Primary-source check:** Verified verbatim against `ECCC TR00-065` §5 pp. 15–18, cached `ECCC TR01-033` §6 pp. 13–16 (Thm. 6.4), and `HAB02` `division.pdf` §2.2–2.3 & §7 pp. 18–21 (Thm. 7.1). Verified all 8 bibliographic DOIs via Crossref (`HAB02`, `Damm–Holzer 1996`, `Berman 1980`, `Micali 1981`, `Hartmanis–Ranjan 1989/1991`, `Immerman 1999`, `Hromkovič–Schnitger 2003`).
- **Independent from-scratch verifier:** `notes/check-137-verify.py` (0 imports from `verify.py`, strict AST purity: 0 `float`/`complex`/`ast.Div`/`ast.Pow`/`pow()`/`random`/float-`math`/3rd-party) checked:
  - **Suite 1 (28 checks):** fresh $b=3$ (`w=r=8, H=1, T_1=65536`) stationary chain & loop (`LeafCleanup`), macro-loop (`Cleanup(d=0)`), full layer-obliviousness audit across all 16,384 columns (`b=1, H=2, n=2`), $H=3$ Lemma 2.1 contract, sharp Thm. 2.2 / Rem. 2.3 bounds up to $10^{30}$.
  - **Suite 2 (8 checks):** fresh 2-worktape non-oblivious endmarker TM + Thm. 3.1 $b(n)$ bounds up to $10^{16}$.
  - **Suite 3 (665 checks):** exhaustive `P_mac` (`388` checks, max peak 4), Horner `EQ_IDX_k` for $k=1,2,3$ (`238` checks), Case 6 (`39` checks incl. `c_eps=1`, `L_B==L_pad`, `v==0`).
  - **Suite 4 (355 checks):** exhaustive ALL $2^6 = 64$ ($N=6$) and $2^8 = 256$ ($N=8$, padded $8b$ closed-form clock) inputs + $b=4, N=128$ + malformed strings + double-exponential padding bounds up to $10^{40}$.
  - **Suite 5 (50 checks):** $R$-ary $\mathrm{AC}[O(\log n/\log\log n)]$ composition checks + Thm. 5.1 / Rem. 5.3 bounds up to $10^{50}$.
  - **Suite 6:** Strict AST purity audit on both `verify.py` and `notes/check-137-verify.py` (0 violations).

---

## Gates 2, 2.5 & 3 — Novelty Verification (`watch-w`, `#2824`; `watch-r`, `#2918`, refreshed `2026-12-11T07:04Z`)

- **Gate 2 & Gate 2.5:** Documented in `notes/novelty-gate2.md` and `notes/novelty-gate2.5.md`.
- **Gate 3 (`notes/novelty-gate3.md`, `< 1h` fresh at `2026-12-11T07:04Z`):** Full 2000–Dec 2026 sweep resolving **all `134/134`** OpenCitations v2 citing records of `HAB02_JCSS` (`10.1016/s0022-0000(02)00025-9`), direct PDF inspection of `TR00-065`, `HAB02`, and `TR15-018`, 18 live arXiv queries + Dec 11 delta, ECCC 2026 (`0` hits), `viXra`, GitHub trackers, and synonym sweeps (zero `dblp.org` scraping). **Verdict: `PASS — NOVEL / OPEN`, 0 collisions.**

---

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-182`, `#2861`, `#2920`)

- **Blindness protocol:** `audit-182` audited `TARGET.md`, `PROOF.md`, `verify.py`, and primary sources with **zero access to `notes/*`** and zero edits to target files.
- **Pass-1 findings (`#2861`):** Confirmed soundness of Lemmas 2.1, 4.1 and Theorems 2.2, 3.1, 4.2, 5.1; flagged 3 blocking fixes in Theorem 4.3 & Suite 4 (explicit `start_mark`/`end_mark` 10-track sub-cell 8-sweep power-of-2 `T_step(m) = 8b(m)`, closed-form $O(m^2)$ `T_init(m)`, uniform no-early-exit halting step `T(N)`, genuine closed-form `DLOGTIME`/`FO` bit-shift head clock `pos(N, tau)` verified step-for-step in Suite 4; genuinely `DLOGTIME`-computable $m(n) := \lceil\log_2(c_3\lceil\log_2 n\rceil)\rceil$; and $N = 1$ boundary guard) plus 4 minor precision/citation polishes.
- **Pass-2 re-audit (`#2920`):** Verified all blocking and non-blocking items cleanly resolved with zero regressions, including exact algebraic verification of `T_init(m) = 8 c_1^2 m^2 + 2 m_0(c_1)`, boundary cases $N = 1..5, 15..17$, and non-divisor packings $c_1 \in \{1..5\}$; re-ran `.venv/bin/python -B -W error -u targets/allender-barrington-tr00-065-oblivious-dspace-loglog/verify.py` (exit 0, all 6 suites passed, 0 AST violations). **Verdict: `PASS` (0 remaining defects).**

---

## Gate 5 — Coordinator Final Verification (`2026-12-11T07:07Z`, `task-14550`)

Re-executed directly by coordinator immediately prior to commit/push:
- `.venv/bin/python -B -W error -u targets/allender-barrington-tr00-065-oblivious-dspace-loglog/verify.py` → **exit `0`**, zero warnings, `ALL 6 SUITES PASSED`.
- `.venv/bin/python -B -W error -u targets/allender-barrington-tr00-065-oblivious-dspace-loglog/notes/check-137-verify.py` → **exit `0`**, zero warnings, `ALL 6 INDEPENDENT SUITES PASSED`.
- Coordinator AST purity audit on both scripts: `AST_ERRS: []` (both scripts).
- Directory hygiene audit (`find targets/allender-barrington-tr00-065-oblivious-dspace-loglog`): clean — zero `.pdf`, `.tex`, `.pyc`, `__pycache__`, or stray files (only canonical 8 files staged).
