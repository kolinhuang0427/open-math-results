# Gate 1 Independent Check — `tyszkiewicz-cs0110003-asymptotic-prob`

- **Checker:** `check-2`
- **Verdict:** **PASS** (R1; 4 minor optional nits, non-blocking)
- **Checked at:** `2026-12-23T01:25:02Z`

## 1. Primary-Source Statement & Metadata Match
- **Primary source:** `tools/.arxiv_cache/eprint/cs_0110003.src` (`arXiv:cs/0110003v1`, extracted `tt.tex` + `tt.bbl`).
- **Verbatim conjecture (`tt.tex:L1236–1246`):** exact match to `TARGET.md` L20–30 (including original typos `asymptotivc`, `te`, `cojecture`).
- **Definitions & examples (`tt.tex:L970–1048, L1215–1235`):** `pr_n(c)`, `Pr(c)` (including eventual definedness), underlying Markov chain `X(A)`, and `c_2` side observation (`pr_{2k} = 1/2`, `pr_{2k+1} = Pr(a)` verified independently) — all match.
- **CrossRef:** unpublished arXiv preprint (no journal DOI).
- **`isitsolved_watch.py query --no-fail`:** `cs/0110003` (`0`), `0110003` (`0`), `Tyszkiewicz` (`0`), `Ramer` (`0`), `Hoffmann` (`0` relevant), `asymptotic probability` (`0` relevant), `conditional event` (`0` relevant).
- **`CHARTER.md` L15/L48 compliance:** Full statement settled for all finite rational/real-algebraic probability distributions `Pr : Ω → Q̄ ∩ [0, 1]` (covering regular, degenerate, strictly degenerate, and strange conditional events; honest remark on undecidability for arbitrary computable reals).

## 2. Proof Audit (`PROOF.md`)
- **Steps 1–2 & Lemma 1 (Primitivity of nonzero SCCs of `N = Π^L`):** Airtight. `L = lcm{d(C)}` over nonzero SCCs of `G`; cyclic classes `C_j` cannot be exited and re-entered inside `C`; `(Π_C^d)|_{C_j}` primitive implies `(N_{C_j}^k)_{u,v} > 0` for all `k ≥ t_0`, so `D = C_j` and `N_D` is primitive (`ρ(N_D) > 0`).
- **Step 3 & Lemma 2 (Eventual definedness):** Airtight. `b_{kL+r} > 0` for all large `k` iff `R_r` contains a nonzero SCC; otherwise `G_N|_{V_r}` is a strict DAG so `b_{kL+r} = 0` for all `k ≥ |Q|`.
- **Step 4 & Lemma 3 (Exact asymptotics via PF + DAG decomposition):** Airtight. Unique walk decomposition by ordered dominant SCC chain `C = (D_1, ..., D_s)` (`0 ≤ s ≤ m_r`) and `(e_0, t_0, b_1, t_1, ..., e_s, t_s)`; uniform tail bound `K_5 θ^{∑ t_j}` justifies term-by-term limit; bad/good tuple split for `s = m_r` with telescoping bound gives `F_{C,p}(k) → g_p`; rank-1 `L_{D_j} = s_{D_j}^{-1} u_{D_j} y_{D_j}^T` sums to `Φ_r(w)`; maximality of `m_r` yields `α(D_1), τ(D_j, D_{j+1}), β(D_{m_r}, w_{01}) > 0`, hence `Φ_r(w_{01}) > 0` and `λ_r = Φ_r(w_1)/Φ_r(w_{01}) ∈ [0, 1] ∩ K(ρ_r)`.
- **Step 5 (Effective real-algebraic computability):** Airtight. Exact root isolation of `ρ(D)` via `χ_D(x) ∈ K[x]`, 1D nullspaces for `I - Q_D` and `I - Q_D^T` (strict positivity ensures nonzero first coordinate for sign orientation), nonsingular `I - Q_{S_r}`, exact equality comparison of `λ_0, ..., λ_{L-1}` via minimal polynomials over `Q` + isolating intervals.

## 3. Clean-Room & Author Verification
- **Clean-room script (written & run before reading author `verify.py`):**
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_tysz_0110.py`
  - AST check: `CLEANROOM_AST: CLEAN` (zero `float`, `complex`, `/`, `//`, `**`, `%`).
  - Run (`.venv/bin/python -B -W error -u`): exit `0`, printed `CLEANROOM_TYSZ_0110_PASS`.
  - Independently verified: `c_2` (`pr_{2k} = 1/2, pr_{2k+1} = 1/3`), a 5-state `m_r = 2` Jordan-block system with irrational `ρ = (1 + √5)/4` and subdominant bridge `S_r` (`k = 60, 120` exact `Fraction` powers vs `Q(ρ)` formula), and a competing two-chain (`|C_r| = 2, m_r = 2`) system with subdominant bridge (`λ = 3/5`, checked at `k = 80`).
- **Author `verify.py` (read all `428` lines & run only after clean-room PASS):**
  - External AST check: `IMPORTS: []`, `BAD: []` (zero `float`, `complex`, `eval`, `exec`, `open`, `Div`, `Pow`, `Mod`, `FloorDiv`).
  - Run (`.venv/bin/python -B -W error -u targets/tyszkiewicz-cs0110003-asymptotic-prob/verify.py`): exit `0`, printed `PASS (5 cases verified: regular, c1, c2 [p=1/3 and p=1/2], degenerate, and 7-state m=2 Jordan-block irrational Perron chain at k=80,160)`.
  - No `__pycache__/` or stray `.src` files in `targets/tyszkiewicz-cs0110003-asymptotic-prob/`.

## 4. Optional Minor Nits (Non-Blocking)
1. `verify.py` L405: comment says `pr_1 = 0 != lam`, whereas L408 rightly checks `pr1 != (1, 2)` (`pr_1 = 1/2`).
2. `PROOF.md` L87: reuses symbol `Q` for both state set (`L17`) and rescaled matrix `ρ_r^{-1} N_{V_r}`.
3. `PROOF.md` L138: explicitly note that the good-tuple count is `C(k - T - m_r K_0 + m_r - 1, m_r - 1)` (whose normalized fraction also tends to `1` since the bad fraction tends to `0`).
4. `verify.py` L367–373: comments match the exact computation (`S_r = {q_0, S}` entry via `q_edge + q_edge * H * q_edge`).
