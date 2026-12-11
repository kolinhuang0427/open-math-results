# Audit Report — `targets/jz-tr01-039-relaxed-balanced-bp`

- **Target:** Stasys Jukna and Stanislav Žák, *"On Uncertainty versus Size in Branching Programs"*, `ECCC TR01-039` (18 May 2001; rev. 4 Mar 2002), §4.3 p. 15 / *Theor. Comput. Sci.* **290**(3):1851–1867 (2003, `doi:10.1016/S0304-3975(02)00323-7`) — Lower Bounds for Relaxed ($k$-Set Redundant) $\Delta$-Balanced Branching Programs (**25 years open**).
- **Verdict:** **`PASS`** (all 5 `CHARTER.md` gates cleared; **first-pass zero-defect** strictly blind Pro adversarial audit PASS).
- **Result Label:** `written proof, internally audited`
- **Audit Completed (UTC):** `2026-12-11T08:36Z`

---

## Gate 1 — Primary-Source Alignment & Independent Mechanical Verification (`check-132`, `#2999`)

- **Primary-source check:** Visually read all 16 pages of cached `tools/.arxiv_cache/eccc/tr01-039.pdf`, confirming exact verbatim alignment on §2 (p. 3), §3.1 canonical decision tree $T_{F,v}$ (p. 4), §3.2 program-consistent splitting tree (p. 5), §3.3–3.4 average depth & abstract splitting trees (pp. 5–7), Def. 4.1 (p. 9), Thm. 4.2 dummy tests (p. 10), Prop. 4.3 (p. 11), Thm. 4.7 / Cors. 4.8–4.9 (pp. 13–15), and §4.3 $k$-set redundancy open problem quote (p. 15). Verified Crossref DOIs for `JZ03_TCS` (`10.1016/S0304-3975(02)00323-7`), `JZ98_ICALP` (`10.1007/BFb0055059`, `TR98-030`), Nechiporuk (1966), and Jukna (2012, `10.1007/978-3-642-24508-4`).
- **Independent from-scratch verifier:** `notes/check-144-verify.py` (1-indexed tuple-input reimplementation, 0 imports from `verify.py`, strict AST purity: 0 `float`/`complex`/`ast.Div`/`ast.Pow`/`pow()`/`random`/float-`math`/3rd-party) passed all 7 independent suites:
  - **Suite 1:** Lemma 1 (3-point Pigeonhole Majority-XOR) on all 16 two-bit functions (cases 8/4/4).
  - **Suite 2:** Lemma 2 ($R_\sigma = F_\sigma \sqcup R_{\sigma C} \sqcup R_{\sigma Q}$, sizes, $|A_t|$, bijections, flat XOR expansion) on 63 $(n, f, t)$ instances.
  - **Suite 3:** Lemma 3 exact rational/integer density bounds, threshold sharpness ($n = 2..40$), and Theorem 3 size algebra ($t = 1..20$).
  - **Suites 4a–4b:** Theorem 1 literal collapse exhaustively on all 16 functions ($n = 2$), all 256 functions ($n = 3$), and 104 instances ($n = 4..6$, $\Delta \ge 1$ and $0 < \Delta < 1$, including dummy-chain BPs).
  - **Suites 5a–5c:** Strict Theorems 2 & 3 exhaustively on all 16 ($n=2$), all 256 ($n=3$, max $L^*/L = 16/3 \le 10$), and 102 diverse benchmark instances ($n = 2..6, t = 1..3$, including `PARITY_6`, `MAJ_6`, `AND_6`, `Clique_{4,3}`, non-read-once/unreduced BPs, verifying DFS acyclicity, strictly 2 sinks, zero unreachable non-sinks, exact full-node reachability, two-pass §3.1 unfolding/contraction, §3.2 extension, $0$-balance, §4.3 redundancy over ALL $2^n$ inputs, and exact node bounds $\le 10L - 14$ and $\le (6\cdot 4^t - 9\cdot 2^t + 4)L - 11$).
  - **Suite 6:** §5 $\Delta = 0$ boundary checks (even 1-weight & tight $m$-witness $d_{\min} = n - m$).
  - **Suite 7:** Strict AST purity audit on BOTH `verify.py` and `notes/check-144-verify.py` (0 violations).

---

## Gates 2, 2.5 & 3 — Novelty Verification (`watch-r`, `#2956`, `#3023`, updated `2026-12-11T08:34Z`)

- **Gate 2 & Gate 2.5:** Documented in `notes/novelty-gate2.md` and `notes/novelty-gate2.5.md`.
- **Gate 3 (`notes/novelty-gate3.md`, `< 1h` fresh at `2026-12-11T08:34Z`):** Full 2001–Dec 2026 sweep resolving **all `2/2`** OpenCitations v2 citers of `JZ03_TCS` (`10.1016/s0304-3975(02)00323-7`), **all `2/2`** citers of `JZ98_ICALP` (`10.1007/bfb0055059`), `Jukna12_BFC` (`227`, all 2023–2026 scanned), ECCC 2026 (`0` hits), `viXra` (`0` hits), and web sweeps (zero `dblp.org` scraping). **Verdict: `PASS — NOVEL / OPEN`, 0 collisions.**

---

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-189`, `#2964`)

- **Blindness protocol:** `audit-189` audited `TARGET.md`, `PROOF.md`, `verify.py`, and cached `tr01-039.pdf` (pp. 1–16 visually inspected) with **zero access to `notes/*`** and zero edits to target files.
- **First-pass audit (`#2964`):** Verified primary-source fidelity across all definitions and §4.3 verbatim quantifier ($T_\sigma(a_{i\to 0}) = T_\sigma(a_{i\to 1})$ for all $a \in \{0,1\}^n$ reaching the test node); verified Lemmas 1–5, Theorem 1, Theorems 2–3 (strict $P^*_t$ wiring, acyclicity, exact full-node reachability, strictly 2 sinks, zero unreachable non-sinks, §3.1 canonical tree & §3.2 extension, exact size formulas $10L - 14$ and $(6\cdot 4^t - 9\cdot 2^t + 4)L - 11$, constant-$f$ bound $\le 3$), Corollary ($\mathrm{L/poly}$ equivalence & Nechiporuk barrier), and §5 $\Delta = 0$ boundary analysis; independently stress-tested condition (c), $n=4, t=2$, and pathological non-read-once/unreduced $P_f$; re-ran `.venv/bin/python -B -W error -u targets/jz-tr01-039-relaxed-balanced-bp/verify.py` (exit 0, `PASS`, 0 AST violations). **Verdict: `PASS` (0 blocking defects).**

---

## Gate 5 — Coordinator Final Verification (`2026-12-11T08:26Z`, `task-14822`)

Re-executed directly by coordinator immediately prior to commit/push:
- `.venv/bin/python -B -W error -u targets/jz-tr01-039-relaxed-balanced-bp/verify.py` → **exit `0`**, zero warnings, `PASS` (incl. exhaustive all $65{,}536$ functions for $n=4$ and all explicit benchmarks).
- `.venv/bin/python -B -W error -u targets/jz-tr01-039-relaxed-balanced-bp/notes/check-144-verify.py` → **exit `0`**, zero warnings, `CHECK-144 INDEPENDENT EXACT VERIFICATION: PASS`.
- Coordinator AST purity audit on both scripts: `AST_ERRS: []` (both scripts).
- Directory hygiene audit (`find targets/jz-tr01-039-relaxed-balanced-bp`): clean — zero `.pdf`, `.tex`, `.pyc`, `__pycache__`, or stray files (only canonical 8 files staged).
