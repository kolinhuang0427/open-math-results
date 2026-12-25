# Gate 1 Independent Verification — `check-1`

- **Target:** `loding-fsttcs2013.327-inf-lookahead-delegators`
- **Verdict:** **PASS** (HOLD cleared 2026-12-24 after adding `× {Z, P}` / `z` — and `× Γ_st` for `NPDA` — to the control-state delegator signature in `PROOF.md:11–18, 122, 124` and `TARGET.md:23`, clarifying `(q_init, ⋄, Z)` at `PROOF.md:97`, and confirming Löding's Feb 2023 erratum does not affect this proof)
- **Date:** 2026-12-24
- **Checked files:** `TARGET.md` (24 lines), `PROOF.md` (138 lines), `verify.py` (564 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`ls targets/` / `grep -i -E "fsttcs2013\.327|repke|delegator" INDEX.md RESULTS.md` returned 0 hits).

## 1. Primary Source & Problem Statement Audit

- Downloaded OA primary source: `LIPIcs.FSTTCS.2013.327.pdf` (498,255 B, HTTP `200`, 12 pp., `CC-BY`) saved to `scratch/loding13/paper.pdf`.
- **Verbatim open question (*FSTTCS 2013*, §6, p. 338):** matches `TARGET.md:15` verbatim (*"As further research, we would like to analyze whether our techniques can be extended to decide the existence of lookahead delegators for some classes of infinite state automata (like counter or pushdown automata), as it has been considered in [3]."*).
- **Problems, Definition 1 & reference `[3]` verified against PDF:** `k-Delegator`, `Delegator`, `Bounded-Delegator` (§1, p. 328), Definition 1 (`f : Q × ΣΣ^{\le k} → Q`, plus reachability & totality conventions, §2, p. 329), and `[3]` (Dang–Ibarra–Su, *ISAAC 2004*, pp. 377–388, p. 338) all match `TARGET.md` and `PROOF.md`.
- **Note on model:** Proof targets realtime ($\varepsilon$-free), total, reachable, ambiguity-$\le 2$ `1-CA` with zero-test flag (`Z`/`P`) and unary-stack `NPDA` over $\{\bot, I\}$ (accepting by final state), matching standard `1-CA`/`NPDA` semantics. (No quantifier/hypothesis drift on the reduction itself.)

## 2. Former HOLD Item — Resolved (2026-12-24)

1. **`PROOF.md:11–18, 122, 124` & `TARGET.md:23` (`× {Z, P}` control-state delegator signature):** Patched cleanly by `@scout-3` (`#1288`). Control-state delegators now have domain $Q_{\mathcal{A}} \times \{Z, P\} \times \Gamma\Gamma^{\le k}$ (resp. with top-of-stack symbol $\gamma_0 \in \Gamma_{\mathrm{st}}$ for `NPDA`), consistency and acceptance preservation pass $z$ / $\mathrm{flag}(c_{i-1})$, `(1) => (2) => (3)` pass $z$, `PROOF.md:97` clarifies $(q_{\mathrm{init}}, \diamond, Z)$ as the sole reachable nondeterministic transition, and `PROOF.md:18` / `TARGET.md:23` confirm Löding's Feb 2023 erratum (faulting only NFA Lemma 3, Thms. 11 & 15, and Cor. 16) is unused.

## 3. Audit of Everything Else (All Sound)

- **§2 Lemma 2 (`VALC(M)`):** Prime-power encoding $n = 2^{a_1} 3^{a_2} \ge 1$ accurately tracks $a_i > 0 \iff m_i \mid n$, `inc`, `decjz` (both branches), and edge case $H = 0$ ($q_0 = q_{\mathrm{halt}}$, `VALC = {q_0 1 #}`).
- **§3 Lemma 3 & Corollary 4 (`D_even`, `D_odd`, `D_odd^c`):**
  - Exact invariant verified across `START`, `START_1`, `START_HASH` (both $q_0 = q_{\mathrm{halt}}$ and $q_0 \neq q_{\mathrm{halt}}$ with `inc`/`decjz`), `PUSH_Q`, `HALT_WAIT1`, `HALT_WAIT_HASH`, `PUSH_INC`, `PUSH_DEC` ($n_t = m_i c + \mathrm{rem}$, $0 \le \mathrm{rem} < m_i$), `CHK_Q` ($0 \le \mathrm{skip} < \mathrm{step} \le 3$), `CHK` (accepts `#` iff `has1=1, skip=0, phase=0, c=0`, i.e., $n_{t+1} \ge 1$ and $n_{t+1} = \mathrm{skip}_0 + \mathrm{step} \cdot c_0$), `ACC` (any trailing symbol goes to `DEAD`), and `DEAD`.
  - Totality + determinism make complementation (`F_odd = {ACC}` $\to$ `Q_odd \ {ACC}`) exact for `D_odd^c` over all of $\Gamma^*$.
- **§4 `A_M` & Theorem 1:**
  - $L(\mathcal{A}_M) = \diamond a^* \$ (c \Gamma^* \cup d \overline{L_{\mathrm{odd}}} \cup d L_{\mathrm{even}})$, ambiguity $\le 2$, state-graph unreachable trimming preserves totality on all retained $(q, \sigma, z)$.
  - `(1) => (2)` (pick `(p_1, 0)` at `q_init` on `⋄`, unique transition elsewhere), `(2) => (3)` (`f_k(q, z, σu) = f_0(q, z, σ)`), `(3) => (4)` (`k = 0`), `(4) => (1)` (`w_c = ⋄ a^k $ c` refutes `p_2`; `w_v = ⋄ a^k $ d v` for `v ∈ VALC(M)` refutes `p_1`; both have length $\ge k+3$, so initial window from `(q_init, 0)` is `⋄ a^k`).
  - Unary-stack `NPDA` embedding over $\{\bot, I\}$ preserves realtime, totality, reachability, ambiguity $\le 2$, and exact delegator equivalence.
  - Non-halting of deterministic 2-counter Minsky machines from $(q_0, 0, 0)$ is $\Pi^0_1$-complete, proving all three problems $\Pi^0_1$-hard (undecidable).

## 4. Verification Runs (Zero-Float, `-B -W error -u`)

- **Clean-room verifier (written before reading `verify.py`):** `scratch/check_loding13.py` — exit `0`:
  - `M0_H0_OK: (17, 1132, 0)` (brute-force over $\Sigma^{\le 6}$ + mutations; `q_0 = q_halt`)
  - `M1_inc_H1_OK: (30, 1448, 4)` (brute-force over $\Sigma^{\le 5}$ + mutations)
  - `M2_dec0_H1_OK: (34, 1437, 7)` (brute-force over $\Sigma^{\le 5}$ + mutations; `q_0` `decjz` zero-branch)
  - `M3_both_H5_OK: (123, 241, 32)` (`H=5` odd, `m_1=2`, `m_2=3`, both `decjz` branches)
  - `M3b_even_H6_OK: (137, 298, 36)` (`H=6` even)
  - `M5_all_rems_OK: (203, 752, 62)` (covers `rem=0,1,2` for `m_2=3` and `rem=0,1` for `m_1=2`)
  - `M4_nonhalt_OK: (55, 786, 14)` (non-halting loop + brute-force $\Sigma^{\le 4}$ + words in $L_{\mathrm{even}}\setminus L_{\mathrm{odd}}$, $L_{\mathrm{odd}}\setminus L_{\mathrm{even}}$, neither)
  - Explicitly verifies unary-stack `NPDA` equivalence, totality, reachability, `Q_init`/`⋄` unique branching, ambiguity $\le 2$, delegator witnesses for `k = 0..4`, and `z`-sensitive transition counts (3rd tuple element).
  - `CLEANROOM_LODING13_ALL_OK`.
- **Finder's `verify.py` (564 lines, full read + AST audit):**
  - AST: `imports: ['collections.deque']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Run `.venv/bin/python -B -W error -u targets/loding-fsttcs2013.327-inf-lookahead-delegators/verify.py` — exit `0`: `OK: D_even/D_odd/D_odd^c/A_M verified on 5 Minsky machines (H=0, H=1, H=2, H=9 all 6 branches, non-halting loop), 26 corruptions, totality, reachability, and delegator witnesses at k=0,1,2,3,5.`

## 5. Former Non-Blocking Nit — Resolved

- `PROOF.md:97` now explicitly notes that $(q_{\mathrm{init}}, \diamond, P)$ is never entered in any run, so $(q_{\mathrm{init}}, \diamond, Z)$ is the sole reachable nondeterministic transition.

## 6. Gate 2 & Residual Status

- Gate 2 (`watch-4`, `#1286`): **PASS** (`S2 DOI=5/5`, `OCv2=6/6`, all 8 arXiv e-prints scanned clean; Löding Feb 2023 erratum confirmed unused — `PROOF.md` uses only Def. 1 & §6 open question). Ready for final Gate 3 / promotion.
