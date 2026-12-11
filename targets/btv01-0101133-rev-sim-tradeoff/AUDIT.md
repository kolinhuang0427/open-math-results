# Audit Report — `targets/btv01-0101133-rev-sim-tradeoff`

- **Target:** Harry Buhrman, John Tromp, and Paul Vitányi, *"Time and Space Bounds for Reversible Simulation"*, `arXiv:quant-ph/0101133v2` (29 Jan 2001) / *ICALP 2001*, LNCS 2076:1017–1027 (`doi:10.1007/3-540-48224-5_82`) / *J. Phys. A: Math. Gen.* **34**(35):6821–6830 (2001, `doi:10.1088/0305-4470/34/35/308`), §1 Main open problem (L251–256) (**25 years open**).
- **Verdict:** **`PASS`** (all 5 `CHARTER.md` gates cleared; Pass-2 strictly blind Pro adversarial audit PASS with zero remaining defects).
- **Result Label:** `written proof, internally audited`
- **Audit Completed (UTC):** `2026-12-11T07:29Z`

---

## Gate 1 — Primary-Source Alignment & Independent Mechanical Verification (`check-126`, `#2893`)

- **Primary-source check:** Verified verbatim against `tools/.arxiv_cache/eprint/quant-ph_0101133/main.tex` (`arXiv:quant-ph/0101133v2` §1 L251–256, Thm. 1 L567–574, Cor. L610–615, Thm. 2 L683–694), `williams-reu.pdf` (Williams 2000 Cor. 3.1, Thms. 3.4, 3.5, 4.1, §5), and bibliographic DOIs across Bennett (1973, 1989), Levine–Sherman (1990), LTV (1998), LMT (*CCC 1997* / *JCSS* 2000), Cook–Mertz (*STOC 2024* `10.1145/3618260.3649664` / *SICOMP* 2025 `10.1137/24M1690126`), Goldreich (`ECCC TR24-109` / LNCS 15700), Williams (*STOC 2025* `10.1145/3717823.3718225` / *J. ACM* 2026 `10.1145/3798104`), and Sibgatullin–Williams (`ECCC TR26-223`). Confirmed verbatim withdrawals of `arXiv:2508.14831v4` and `arXiv:2604.02606v2`.
- **Independent from-scratch verifier:** `notes/check-138-verify.py` (0 imports from `verify.py`, strict AST purity: 0 `float`/`complex`/`ast.Div`/`ast.Pow`/`pow()`/`random`/float-`math`/3rd-party) checked:
  - **Check 1:** Lemma 1 LTE ($k=1..25$), $w_0 \le w < 3w_0$ ($w_0=2..2000$), Rabin + brute-force irreducibility ($a=0..3$), exhaustive zero-scratch Toffoli MAC / Frobenius inversion / 3-step in-place scaling, Lemma 2 $L_\delta$ product + $\mathbb{F}_2$-linearity + symbolic $\gamma_0 = c_\delta$, exhaustive $\chi_a$ ($u=1..5$ on $\mathbb{F}_{2^6}$), and affine Lagrange interpolation on full monomial bases ($v=1..5$ on $\mathbb{F}_{2^6}$, $v=1..8$ on $\mathbb{F}_{2^{18}}$).
  - **Check 2:** Lemma 3 `R-CM` with distinct `eval_fwd`/`eval_inv` + trace inversion on asymmetric $d=3$, multi-bit packed $u=2$, and height-3 trees.
  - **Check 3:** Lemma 4 full catalytic `R-CM` 3-window bridge (active + early-halting irreversible TM, all $3^{B-1}$ graphs, $R_1$ catalytic query while $R_0$ held, exact restoration) + 2-tape uniqueness + outer $r=2,3$ Bennett pebbling on all 16 inputs.
  - **Check 4:** Lemma 5 / Theorem 2 independent `Verify(C_s, r, \sigma)` with exhaustive uniqueness over all $(r, \sigma)$ for $m=1..6$ + larger $m=9..40$ replay.
  - **Check 5:** Exact integer bounds for Lemma 3 packing, $r$-ary exponent, Corollary 1 (exact $\log S = 48$ vs. $49$ threshold + all 5 prior benchmarks), and Corollary 2.
  - **Check 6:** Strict AST purity audit of both `verify.py` and `notes/check-138-verify.py` (0 violations).

---

## Gates 2, 2.5 & 3 — Novelty Verification (`watch-r`, `#2850`; `watch-z`, `#2942`, refreshed `2026-12-11T07:24Z`)

- **Gate 2 & Gate 2.5:** Documented in `notes/novelty-gate2.md` and `notes/novelty-gate2.5.md`.
- **Gate 3 (`notes/novelty-gate3.md`, `< 1h` fresh at `2026-12-11T07:24Z`):** Full 2000–Dec 2026 sweep checking OpenCitations v2 citers of `BTV01_ICALP` (`28`) & `BTV01_JPA` (`20`), Crossref DOI confirmations for Cook–Mertz (STOC 2024 / SICOMP 2025) & Williams (STOC 2025 / JACM 2026), live arXiv delta (`cs.CC` Oct–Dec 2026 `29/29`, catalytic/reversible/Cook–Mertz queries), ECCC 2026 (`TR26-001`–`TR26-367`), `isitsolved_watch.py` (`IIS-O-7249` confirmed open), `novelty_grep.py`, and web delta (zero `dblp.org` scraping). **Verdict: `PASS — NOVEL / OPEN`, 0 collisions.**

---

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-183`, `#2885`, `#2929`)

- **Blindness protocol:** `audit-183` audited `TARGET.md`, `PROOF.md`, `verify.py`, and primary sources with **zero access to `notes/*`** and zero edits to target files.
- **Pass-1 findings (`#2885`):** Confirmed soundness of the cyclotomic $\mathbb{F}_{2^{2\cdot 3^a}}$ engine, `R-CM` catalytic evaluator, 3-window bridge, Williams 2000 Thm. 4.1 barrier break, and single-tape Hopcroft–Ullman refinement; flagged 3 blocking items (separating reversible navigation/leaf scans from Bennett-1973 history tape in Lemmas 3–4 to eliminate $O(S)$ leak at $k=0$ and specifying zero-history backward scan for `prev`/`i*`; fixing Lemma 5 `Verify` halt/boundary check before stepping, inner `tot > m` abort, tight $L_{\max} = \lfloor m/w \rfloor \le \lfloor\sqrt{m}\rfloor + 2$, and full Test 6 verification; tracking $|f(x)|$ at $k=0$, restricting $m \le (k+1)S$ to $k \ge 1$, and explicitly distinguishing BTV01 enlarged-alphabet cells $2^{S'/S}$ vs. fixed-alphabet bits $2^{\Omega(S'/S)}$) plus minor precision/DOI polishes.
- **Pass-2 re-audit (`#2929`):** Verified all 3 major bugs and all minor precision/DOI items cleanly resolved with zero regressions, including independent checks of $(z_{\min}, z_{\mathrm{lo}}, z_{\mathrm{hi}})$ partitioning across all 4 boundary cases and $S=1$, already-halted, and $m=1$ halting-on-boundary regressions; re-ran `.venv/bin/python -B -W error -u targets/btv01-0101133-rev-sim-tradeoff/verify.py` (exit 0, all 7 tests passed, 0 AST violations). **Verdict: `PASS` (0 remaining defects).**

---

## Gate 5 — Coordinator Final Verification (`2026-12-11T07:18Z`, `task-14592`)

Re-executed directly by coordinator immediately prior to commit/push:
- `.venv/bin/python -B -W error -u targets/btv01-0101133-rev-sim-tradeoff/verify.py` → **exit `0`**, zero warnings, `ALL 7 TESTS PASSED`.
- `.venv/bin/python -B -W error -u targets/btv01-0101133-rev-sim-tradeoff/notes/check-138-verify.py` → **exit `0`**, zero warnings, `ALL 6 INDEPENDENT GATE 1 CHECKS PASSED`.
- Coordinator AST purity audit on both scripts: `AST_ERRS: []` (both scripts).
- Directory hygiene audit (`find targets/btv01-0101133-rev-sim-tradeoff`): clean — zero `.pdf`, `.tex`, `.pyc`, `__pycache__`, or stray files (only canonical 8 files staged).
