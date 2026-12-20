# `check-2` Report — `szykula-1201.5340-rho-cycle-path`

**Verdict: `PASS` (Round 2 — patched & re-verified; zero blocking defects, zero minor defects).**

## 1. Round 1 Defect Found & Round 2 Fix Verified

- **Round 1 blocking defect (caught by `check-2`):** In the initial `prove_p13.c` L72 (`if (T == 1 && assigned == 0 && pos > (n - 1) / 2) return;`) and `verify.py` L146–147, returning immediately dropped the entire `min(a) >= 2` subtree (`25,175,471` missing nodes for `n = 13, target = 58`), contradicting the initial `PROOF.md` L72 prose.
- **Round 2 patch verified directly in all 4 files:**
  - `prove_p13.c` L73–76: now calls `if (k_need == 0) dfs(2, 0, 0, 0); return;` (exploring the entire `min(a) >= 2` branch when feasible).
  - `verify.py` L146–149: matching fix `if k_need == 0: dfs(2, 0, 0, 0); return`.
  - `PROOF.md` L17 (*"for all $n \ge 1$"*), L72 (accurate jump to `T = 2`), L74 & L96 (`46,626,241` nodes), and `TARGET.md` L41 (`46,626,241` nodes) all match the patched code verbatim.

## 2. Primary Source & Statement Verification

Decompressed `tools/.arxiv_cache/eprint/1201.5340.src` → `paper.tex` (601 lines):

- **Title & authors (`paper.tex` L17–18):** *Rainbow Induced Subgraphs in Replication Graphs*, Marek Szykuła and Andrzej Kisielewicz.
- **Conjecture (`paper.tex` L525–529):** Section 5 unnumbered `\begin{Conjecture}`: `$\rho_R(C_n) = \rho_R(P_n)$ for $n \ge 6$.`, followed by `We note that $\rho_R(C_4) = 6$, $\rho(C_5) = 9$. The conjecture was checked for $n \le 12$.` Verbatim match with `TARGET.md` L19–23 and `PROOF.md` L4.
- **Definitions & Hall Theorem (`paper.tex` L26, L43–45, L54–60, L514):** Replication graph, $\rho_R(H)$, Theorem 1, and $\rho_R(P_{13}) = 58$ (`116 graphs`) match `TARGET.md` L25–30 and L41 verbatim.
- **`CHARTER.md` L15 compliance:** **YES** (complete exact-statement disproof at $n = 13$).

## 3. Verification Runs (All Exit `0`)

- **All pruning rules of `prove_p13.c` (L16–86):** Checked line by line — `alpha_and_frozen`, `cur_sum + rem * T >= target`, `k_need`, frozen-odd capacity bound `k_need <= 2*T - assigned - fr_T`, `avail`, path-reversal symmetry with `min(a) >= 2` jump to `T = 2`, and monotonicity over `U = T..n-1` are all **100% sound**.
- **Patched author `verify.py` (`.venv/bin/python -B -W error -u`) & external AST audit:**
  ```text
  SUITE 1 PASSED: C_13 witness sum=57, all 8191 subsets OK, T=1..12 tight, 13 rotations fail P_13
  SUITE 2 PASSED: Both P_13 sum=58 witnesses pass all 8191 subsets
  SUITE 3 PASSED: Pure-Python proof of rho_R(P_n) for n=1..10 (89661 nodes); P_10=35 witness OK
  SUITE 4 PASSED: Bonus C_15 (75 < 76) and C_17 (96 < 97) pass all threshold checks
  ALL 4 SUITES PASSED
  verify.py: bad=[]
  ```
- **Patched author `prove_p13.c` (`cc -O3 -Wall -Wextra -Werror`):**
  ```text
  n=13 target=58: found=0 nodes=46626241
  SOL: 1 6 5 2 3 6 6 3 3 6 4 4 9 (sum=58)
  n=13 target=59: found=1 nodes=815366
  ```
- **Independent clean-room Python verifier** (`/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_szykula1201.py`, AST `bad=[]`):
  ```text
  [PASS] C_13[a] (sum=57): 8,191/8,191 subsets + all 12/12 PROOF.md table rows match!
  [PASS] Both P_13 sum=58 witnesses pass 8,191/8,191 subsets + threshold check!
  [PASS] Bonus C_15 (sum=75) and C_17 (sum=96) pass all threshold checks!
  ALL INDEPENDENT CHECK-2 PYTHON SUITES PASSED
  ```
- **Independent symmetry-free C run (`prove_p13_nosym.c`, L72–76 disabled, `cc -O3 -Wall -Wextra -Werror`):**
  - `n=1..10` all `found=0` (`1, 1, 1, 18, 44, 239, 749, 2837, 26398, 106674` nodes).
  - `n=13 target=58: found=0 nodes=65327586`.
  - `n=13 target=59: found=1 nodes=815366` (`1 6 5 2 3 6 6 3 3 6 4 4 9`, sum `58`).
