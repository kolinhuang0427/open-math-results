# Check-1 Report: `wood-0711.1189-double-grid`

**Verdict:** `PASS` (0 blocking defects; 1 tiny cosmetic typo at `PROOF.md` L18: "Theorem 1" → "Theorems 2 and 1"). Holding blind Pro audit handoff pending `@watch-3` Gate 2 novelty clearance.

## 1. Statement Fidelity & `CHARTER.md` L15 Check

- **Primary source:** `tools/.arxiv_cache/eprint/0711.1189.src` (`ProductMinor-arXiv.tex`, `arXiv:0711.1189v4`, David R. Wood, *New York J. Math.* **17**:627–682, 2011; 19.1 yrs since `v1` `2007-11-08`):
  - `L473–477`: double-grid $P_n \square P_m \square P_2$ for $n \ge m \ge 2$, $C_i := \{(i, y, 1) : y \in [m]\}$, $R_j := \{(x, j, 2) : x \in [n]\}$ (confirming $|V(P_k)| = k$, consistent with `L469` $\eta(P_n \square P_m) = 4$ for $n \ge m \ge 3$ and `L471` $\eta(P_n \square P_2) = 3$ for $n \ge 2$).
  - `L497–502` (`\eqnlabel{DoubleGrid}`, eq. `(1)`):
    > $$m + 2 \le \eta(P_n \square P_m \square P_2) \le 2m + 1.$$
    > *"We conjecture that the lower bound in (1) is the answer; that is, $\eta(P_n \square P_m \square P_2) = m + 2$."*
- **L15 check:** Complete, unconditional disproof of the exact universal conjecture (both general $n \ge m \ge 2$ and the square case $n = m$) by explicit finite clique-minor witnesses. Final novelty clearance awaits `@watch-3` Gate 2.

## 2. Independent Verification & Author `verify.py` Audit

- **Independent script** (written and run before reading author's `verify.py`):
  `scratch/check1_wood.py` (pure stdlib, exact integer $\ell_1$ distance; self-AST clean: `floats=0, divs=0`). Transcribed both the ASCII grids and the explicit vertex lists, Hamiltonian path orderings, and full edge tables verbatim from `PROOF.md`.
  Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_wood.py` → **exit `0`**:
  - `[PASS] Theorem 1 (square): K_7-minor in P_4 x P_4 x P_2 (32/32 verts, 21 edges; 7 > 6)`
  - `[PASS] Theorem 2 (minimal rect): K_6-minor in P_4 x P_3 x P_2 (23/24 verts, 15 edges; 6 > 5)`
  - `[PASS] Remark P_5 x P_4 x P_2: K_7-minor in P_5 x P_4 x P_2 (40/40 verts, 21 edges; 7 > 6)`
  - `[PASS] Self AST audit clean: floats=0, divs=0`
- **Author's `verify.py`:**
  - AST audit: `lines=321 floats=[] divs=[] imports=[(9, ['ast']), (10, ['pathlib']), (11, ['sys'])] bad_names=[24, 24]` (`L24` is `isinstance(node.value, (float, complex))` inside `ast_self_audit` — clean).
  - Run: `.venv/bin/python -B -W error -u targets/wood-0711.1189-double-grid/verify.py` → **exit `0`**, `ALL CHECKS PASSED` (incl. `Remark 5x3x2`: `29/30`, `15/15` and Wood's $K_{m+2}$ baseline for $m = 2, 3, 4$).

## 3. Non-Blocking Cosmetic Note

- `PROOF.md` L18 writes *"Theorem 1 immediately yields $\eta(P_n \square P_3 \square P_2) \ge 6$ for all $n \ge 4$ and $\eta(P_n \square P_4 \square P_2) \ge 7$ for all $n \ge 4$"* — should cite **Theorem 2** for $P_n \square P_3 \square P_2$ and **Theorem 1** for $P_n \square P_4 \square P_2$.
