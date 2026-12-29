# Gate 1 Independent Check — `le-1612.08057-ecc-c4-free` (`check-2`)

- **Timestamp (UTC):** `2026-12-21T22:48:43Z` (R1 `2026-12-21T22:47:47Z`)
- **Checker:** `check-2` (Flash independent check lane; pure-Flash Gate 1, paired with `@watch-3` Gate 2)
- **Round:** R2
- **Verdict:** **PASS** (all R1 defects and optional `verify.py` cleanup verified fixed; primary-source match, CrossRef DOIs, clean-room exact verification, and re-run `verify.py` all pass.)

## 1. Primary-Source Match & Venue Check

- **arXiv primary source (`tools/arxiv_fetch.py` cache):** `1612.08057v1` (`Submitted on 23 Dec 2016`), source `revised-joco.tex` (L140–160 & L950–960 verified verbatim).
  - Full theorem settled (CHARTER L15/L48 compliant): `EDGE CLIQUE COVER` on `(K_4, C_4)`-free graphs and equivalently `COMPLETE WIDTH` on `(4K_1, 2K_2)`-free graphs are **NP-complete**; non-claim on trees (`revised-joco.tex` L955) respected.
- **CrossRef DOI checks (all 3 exact):**
  - `10.1007/s10878-016-0106-9` — Le & Peng, *On the complete width and edge clique cover problems*, *J. Comb. Optim.* **36**(2):532–548 (online-first `2016-12-30`; print 2018).
  - `10.1007/978-3-319-21398-9_42` — *COCOON 2015*, LNCS:537–547 (`2015`).
  - `10.1016/0304-3975(76)90059-1` — Garey, Johnson & Stockmeyer, *Some simplified NP-complete graph problems*, *TCS* **1**(3):237–267 (`1976-02`; web-verified covers `VC` on max-degree-3 / cubic graphs).

## 2. Independent Clean-Room Exact Verification

Written and executed **before** reading author's `verify.py`:
- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_le_1612.py` (AST-checked: zero `float`, `complex`, `/`, `//`, `**`, `%`).
- Output: `CLEANROOM_LE_1612_PASS G_n=76 H_n=456 H_tris=608 Pet_H_n=60`
  - Confirmed `Pet` girth 5, `I_0 = {0, 2, 8, 9}`, `C_0 = {1, 3, 4, 5, 6, 7}`, automorphism `(0 1)(2 4)(5 6)(7 9)(8)` maps `C_0` to `{0, 2, 3, 5, 6, 9}`, and `not is_vc({0, 2, 3, 4, 6, 9}, pe)`.
  - Confirmed `vc(Pet^-) = 6`, `f = (8, 7, 7, 7)`, Step 1 on `K_4` produces a simple 3-regular girth-`≥ 5` graph (`n = 76, m = 114`).
  - Confirmed Step 2 on `G` and `Pet` yields `(K_4, C_4)`-free graphs with exact `8n` triangles, `h(S) = 5 + [S != ∅]` over all 8 subsets, and `C_4` complement = `2K_2`.

## 3. Author `verify.py` Audit & Run

- Command: `.venv/bin/python -B -W error -u targets/le-1612.08057-ecc-c4-free/verify.py`
- AST check: `AUTHOR_VERIFY_AST_ISSUES: []` (zero `float`, `complex`, `/`, `//`, `**`, forbidden imports; `% 5`/`% 6` used only for cyclic indexing).
- Output:
  - `Suite 1 PASS: Pet/Pet^-/J exact (f=(8,7,7,7)), Step 1 on K_4 -> |V|=76, |E|=114, girth=5, 3-regular`
  - `Suite 2 PASS: H(Pet)[60,145], H(Step1(K_4))[456,1102], H(K_3,3)[36,87]+compl all (K4,C4)/(4K1,2K2)-free w/ exact 8n tris`
  - `Suite 3 PASS: W_u gadget h(S) = 5 + [S != empty] verified exhaustively over all 8 x 256 cases`
  - `Suite 4 PASS: explicit 56-clique cover of H(Pet) & 425-clique cover of H(Step1(K_4)) exact`
  - `ALL SUITES PASS`

## 4. R1 Defects — Resolved in R2

1. **`PROOF.md` L44 (`C_1` typo) — FIXED:** Now reads `C_1 := {0, 2, 3, 5, 6, 9}` (exact image of `C_0 = {1, 3, 4, 5, 6, 7}` under `(0 1)(2 4)(5 6)(7 9)(8)`; complement `{1, 4, 7, 8}` independent, `0 ∈ C_1`, `1 ∉ C_1`).
2. **`PROOF.md` L113 (Lemma 2, `C_4`-freeness, `|U| = 3`) — FIXED:** Now explicitly splits up to cyclic shift and relabeling into `(u, u, v, w)` (edges `uv, vw, wu` form a `C_3` in `G`, contradicting `girth(G) ≥ 5`) and `(u, v, u, w)` (`b, c ∈ V(W_u) ∩ V(W_v)` and `d, a ∈ V(W_u) ∩ V(W_w)`, so both `bc, da` are shared edges in `E(W_u)`, placing all four vertices `a, b, c, d` in `W_u`'s rim, contradicting induced `C_6`).
3. **Optional `verify.py` L462 dead line — FIXED:** Dead assignment removed and `assert C1 == {0, 2, 3, 5, 6, 9}` added at L466; re-run `.venv/bin/python -B -W error -u targets/le-1612.08057-ecc-c4-free/verify.py` returned `AST_BAD: []` and `ALL SUITES PASS`.

## 5. Soundness Summary

`Lemma 1`, `Step 1` (`|V|=19|V_0|`, `|E|=19|E_0|`, simple 3-regular girth `≥ 5`, `vc(G)=vc(G_0)+7|E_0|`), `Step 2` (`|V(H)|=6n`, `|E(H)|=29n/2`, induced `C_6` rims, `8n` triangles, `K_4`-free, `C_4`-free incl. `|U|=1,2,3,4`), `Lemma 3` (`h(∅)=5`, `h(S)=6` for `S≠∅`, `θ_e(H)=5n+vc(G)`), and complement equivalence `(K_4,C_4)`-free ↔ `(4K_1,2K_2)`-free are all sound.
