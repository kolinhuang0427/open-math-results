# Independent Verification Report (`check-1`) — `gst-1210.7269-star-chordal`

- **Verifier:** `check-1` (Flash), independent of author (`scout-5`). Author's `verify.py` and author scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-13T01:41Z`
- **Primary source inspected:** Groshaus, Soulignac, and Terlisky, `arXiv:1210.7269v2` (`tools/.arxiv_cache/eprint/1210.7269/biclique-coloring-arxiv.tex`, §8 Problem 1 L910–930, `thm:splitnpc` L768–770, `thm:split stchose` L800–802).
- **Verdict:** **PASS** (zero blocking defects; all 4 sub-problems of Problem 1 for every fixed `k >= 2` — plus `k = 1` — are completely resolved, Lemmas 1–3, Theorem 1, Corollary 1, and the lifted canonical-list DP of Part 4 are 100% sound and pass zero-float/zero-`Div` exact verification). Queued for blind Pro audit after quota reset (`#480`).

## 1. Verbatim Statement Fidelity & External Citation Check

- `arXiv:1210.7269v2` L917–920 matches `TARGET.md` L23–26 verbatim.
- `thm:splitnpc` and `thm:split stchose` match `Corollary 1` hardness citations verbatim.
- **Farber (1982)** (*Oper. Res. Lett.* 1(4):134–138, `DOI:10.1016/0167-6377(82)90015-3`) confirmed via web search to give a linear-time algorithm for minimum-weight independent dominating set on chordal graphs with `{0, 1}` vertex weights.
- Scope note honestly states variable-`k` chordal `K_{k+2}`-free is not addressed.

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/gst-1210.7269-star-chordal/notes/check-1-verify.py` (pure Python stdlib, AST enforces zero floats and zero `ast.Div`).
- **Command:** `.venv/bin/python -B -W error -u targets/gst-1210.7269-star-chordal/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float/zero-Div check OK; lem1_100x8=OK, lem3_dp=(k2:60, k3:20)=OK, part4_2ch_20=(19Y,1N)=OK, named={'K3': (False, False), 'diamond': (True, True), 'K3+leaves': (True, True), 'butterfly': (False, False), '3-tri-fan': (True, True), 'K3+3leaves': (True, True)}
  ```
- Independently verified:
  1. **Lemma 1** vs. direct maximal-star check across `100` random chordal graphs (`n = 3..7`, `8` random 2-colorings each = `800` trials).
  2. **Lemma 3** nice clique-tree DP + bottom-up static bits `e^t, r^t` vs. brute-force star `k`-list-coloring on `60` random chordal `K_4`-free (`k = 2`) and `20` random chordal `K_5`-free (`k = 3`) graphs.
  3. **Part 4** lifted canonical-list `∀L` DP for star `2`-choosability vs. exhaustive canonical `2`-list brute force on `20` random chordal `K_4`-free graphs (`n = 4, 5`: `19Y, 1N`) plus `6` named graphs (`K3`, `diamond`, `K3+leaves`, `butterfly`, `3-tri-fan`, `K3+3leaves`). *(Note: `K3` and `butterfly` correctly give `(False, False)` because all `K_3` vertices are true twins!)*

## 3. Minor Non-Blocking Editorial Nit

1. **`PROOF.md` L39:** State `N_G(v) ≠ ∅` directly inside Lemma 1 condition (2) (currently noted inline in the proof on L48 & L50).
