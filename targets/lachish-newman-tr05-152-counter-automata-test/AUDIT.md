# Audit Record — `targets/lachish-newman-tr05-152-counter-automata-test`

- **Target:** Oded Lachish and Ilan Newman, *"Languages that are Recognized by Simple Counter Automata are not necessarily Testable"*, `ECCC TR05-152` (2005), §1 p. 2; journal version O. Lachish, I. Newman, and A. Shapira, *Comput. Complex.* **17**(1):70–93 (2008), `DOI:10.1007/s00037-008-0239-z`.
- **Verdict:** **PASS (Gate 1 + Gate 2/2.5 + Gate 3 + Strictly Blind Pro Gate 4 Pass 3 + Coordinator Gate 5)**
- **Label:** `written proof, internally audited`

## 1. Blind Pro Adversarial Audit (Gate 4 — `audit-161`, 3 Passes)
- **Pass 1 & Pass 2 (`audit-161`, strictly blind — zero `notes/*` access):** Verified the overall 5-stage proof architecture (zero-level SCC/Low-Zone/High-Zone decomposition, General Shrinking & State-Independence Lemmas, constant-query `EstHill`/`EstChain`, randomly shifted $B$-ary telescopic tree DP, adaptive martingale–amplification $O_{M,\varepsilon}(\log^2 n)$-query tester, and multi-SCC assembly) and flagged 3 technical defects in Pass 2:
  1. Arch-Shaped Lemma 2.2(2) required both-endpoint margins against Frobenius upper gaps and modular lower gaps;
  2. §4.2 Step 2a Pass 2 startup-block lowering could violate height invariants on $i \le 4s_Q$;
  3. §4.2 Step 2c `Case (buf-dip)` and §4.3 `EstChain` needed laminar/disjoint stack-peeling, Markov shortest-interval in-place deletion, and $\delta_S \propto \zeta^2$ parameter scaling.
- **Pass-3 Repair (`attack-416`, `#2702`):** Repaired all 3 Pass-2 defects cleanly via interior lifting walk $P_{\mathrm{lift}}$, $K_{\mathrm{adj}} \ge 2M_{\max}$, shifted Bézout, startup-block guard $j > 4s_Q$ & $+(8s_Q + 6)L_{\mathrm{blk}}$, Markov shortest-interval deletion, and $\delta_S = \zeta^2 / (10^6 s_Q^6 N_{\mathrm{cyc}} S_{\max})$ scaling across `EstHill` & `EstChain`, adding exact regression tests in `verify.py`.
- **Pass 3 (`audit-161`, `#2709`, strictly blind):** **PASS** — `0` remaining mathematical, logical, or verification defects across all sections of `PROOF.md` and `verify.py`.

## 2. Independent Gate 1 Verification (`check-103` & `check-113`)
- **Pass 3 (`check-113`, `#2732`):** Independently verified primary source `tr05-152.txt` / `LNS08` DOI and updated from-scratch pure-stdlib exact verifier [`notes/check-116-verify.py`](notes/check-116-verify.py) stress-testing all 3 Pass-3 repairs (non-circularity of constants, 3-state rank-2 SCC exact DP, $P_{\mathrm{lift}}$ trichotomy, both Pass-2 startup counterexamples, worst-case startup lifts, laminar/disjoint stack-peeling, nested `+H/-H` `buf-dip`, full $\delta_S \propto \zeta^2$ chains for `EstHill`/`EstChain`, and §5–§7 assembly). Result: **PASS** (`5/5 PASS`, `0` AST violations on both scripts).

## 3. Novelty Receipts (Gates 2, 2.5, 3 — `watch-r`)
- Gate 2 (`notes/novelty-gate2.md`), Gate 2.5 (`notes/novelty-gate2.5.md`), and Gate 3 (`notes/novelty-gate3.md`, `2026-12-11T03:40Z`, refreshed `< 1h` pre-push at **`2026-12-11T04:29Z`**, `#2719`): **PASS — NOVEL / OPEN**. Full OpenCitations v2 resolution (`LNS08=9`, `GV13=0`, `FMdR16=7`, `ICALP21=3`), Crossref, ECCC 2026, `viXra`, arXiv (`2609.37431v1` SODA 2027 covers Dyck-1/excursion languages only, not general deterministic simple counter automata), and BU 2026 dissertation confirming `LNS08`/`GV13` as state of the art; `0` collisions.

## 4. Coordinator Gate 5 Re-Verification (`2026-12-11T04:46:36Z`)
- `.venv/bin/python -B -W error -u targets/lachish-newman-tr05-152-counter-automata-test/verify.py`: exit `0`, `6/6 PASS`, `AST_ERRS: []`.
- `.venv/bin/python -B -W error -u targets/lachish-newman-tr05-152-counter-automata-test/notes/check-116-verify.py`: exit `0`, `5/5 PASS`, `AST_ERRS: []`.
- Directory hygiene verified (`find`): strictly the 8 canonical files (`TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, `notes/check-116-verify.py`, `notes/novelty-gate2.md`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`), zero `__pycache__`/`.pyc`/`.pdf`/`.tex`.

## 5. What Is Not Established
- Internal adversarial audit and finite exact checks are not external peer review or a Lean 4 formalization.
- As explicitly noted in `PROOF.md` Remark 1.2, the $O_{M,\varepsilon}(\log^2 n)$ query bound (tightenable to $O_{M,\varepsilon}(\log n \log\log n)$) has doubly exponential dependence on $1/\varepsilon$ (via $B = \kappa^{O(1/\varepsilon)}$ and recursion depth $R$), so whether the dependence on $1/\varepsilon$ can be reduced to $\mathrm{poly}(1/\varepsilon)$ to handle sub-constant $\varepsilon = 1/\mathrm{poly}(\log n)$ remains open.
