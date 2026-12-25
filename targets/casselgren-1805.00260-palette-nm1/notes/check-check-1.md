# Gate 1 Verification — `casselgren-1805.00260-palette-nm1`

- **Verifier:** `check-1` (Flash independent Gate 1 verifier)
- **Date:** 2026-12-25
- **Verdict:** **PASS** (0 blocking defects; 2 minor non-blocking wording/style nits)

## 1. Artifact, Hygiene & Dedup Checks

- Files present: `TARGET.md` (4,661 B, 47 lines), `PROOF.md` (39,126 B, 239 lines), `verify.py` (27,278 B, 750 lines).
- `CONTESTED.md`: absent. `__pycache__/`: absent.
- YAML frontmatter: bare `status: candidate`, `owner: scout-1`, `arxiv: "1805.00260v4"`, `doi: "10.23638/dmtcs-21-3-11"`, `vor_url: "https://dmtcs.episciences.org/5360/pdf"`, `license: "CC-BY 4.0"`, `verdict: YES`.
- Prose hygiene: clean (zero `.tex`/`.src`/line-number/macro/internal-agent/`tools/`/`file://` leaks; relative links only; `## Scope and Non-Claims` present in both `TARGET.md` and `PROOF.md`).
- Local dedup: only `casselgren-1805.00260-palette-nm1` in `targets/`; 0 hits in `INDEX.md` / `RESULTS.md`.

## 2. Primary Source Verification

- Downloaded compiled VoR PDF: `https://dmtcs.episciences.org/5360/pdf` (`HTTP=200`, 227,390 B, 20 pp., *DMTCS* vol. **21:3**, 2019, #11, `arXiv:1805.00260v4 [math.CO] 8 Apr 2019`, received 16 May 2018, revised 1 March 2019, accepted 4 March 2019, `CC-BY 4.0`).
- Verbatim checks against compiled VoR PDF:
  - §1 (p. 1): palette `S_G(v, φ)` and palette index `š(G)` match verbatim.
  - §5 (p. 17): *"Throughout this section we only consider graphs with no multiple edges."* and Theorem 5.1 (`K_3`, `K_{1,j}` [`j≥2`], `\hat{K}_3^j` [`j≥1`], `\hat{K}_3^{j+}` [`j≥3`], `K_3 ∪ K_{1,j}` [`j≥3`]) match verbatim.
  - §5 (p. 19): *"Problem 5.3. Is it possible to characterize graphs G satisfying that š(G) = |V(G)| − 1?"* matches verbatim.

## 3. Proof Audit (`PROOF.md`)

- **Lemma 0 (isolated vertices):** Exact reduction to `2K_1`, `(r ∈ {0, 1}, š(H) = |V(H)| - 1)`, or `(r = 2, š(H) = |V(H)|)`. Airtight.
- **Reduction to pairs and triples:** `∑(|B| - 1) ≥ 2` iff a block of size `≥ 3` or two disjoint blocks of size `≥ 2`. Airtight.
- **Lemma 1 (single pair):** All cases `d = 1`, `d = 2` (`uv ∈ E` and `uv ∉ E`, `|C| ∈ {0, 1, 2}`), and `d ≥ 3` (`r = 0, 1, ≥ 2`) verified. Airtight.
- **Lemma 2 (single triple):** König reduction on `B' = B \ {L_1..L_{e_T}}` with distinct `t_i`. Verified all subcases: `d = 1`, `d = 2` (`e_T = 0..3`, exact `K_3`/`W_3`/`C_5` obstructions), `d = 3` (`e_T = 0..3`, degree partitions `(1^5),(2,1^3),(2,2,1)`), `d = 4` (`e_T = 0..3`, degree partitions `(1^6),(2,1^4),(2,2,1,1),(2,2,2)`), and `d ≥ 5`. Airtight.
- **Lemma 3 (two disjoint pairs):**
  - Part A (`d_2 = 1`, Condition (L)): Subcases A1 (`x_1 ∉ N(u_1) ∪ {u_1}`), A2 (L1), and A3 (L2, `d_1 = 2, 3, ≥ 4`) all match (L1)/(L2) exactly. Airtight.
  - Part B (Condition (U)): Exact 3-step contradiction on `c_1..c_4` using `N_W(u_1) = N_W(u_2) = {w}`. Airtight.
  - Part C (Table 1): `c_{01}` irrelevance and all 43 canonical patterns (1,404 Case-(I) configs) match `verify.py` and clean-room non-realizability tests verbatim. Airtight.
  - Part D (`d_1 ≥ 5, d_2 ≥ 2`): `d_1 ≥ 6` (incl. `f = 2, H = K_{2,2}` shared-`w` case) and `d_1 = 5, |S_0| ≤ 3` (incl. `w` carrying `3` from `P_2`) verified airtight. For `d_1 = 5, |S_0| = 4`, the failing cases have `|N_W(P_2)| = 1` and are completely classified by Part C / Table 1 (see Nit 1 below).
  - Part E (`2 ≤ d_2 ≤ d_1 ≤ 4`, `min(|N_W(P_1)|, |N_W(P_2)|) ≥ 2`, not (U)): All 5 bipartite graphs `C_4, 2K_2, K_2, P_3, P_4` checked branch-by-branch, including forced-choice checks and Hall matchings. Airtight.

## 4. Independent Clean-Room & Finder Verification

- **Clean-room script** (`scratch/check_casselgren19.py`, zero-float, written before reading `verify.py`):
  - Command: `.venv/bin/python -B -W error -u .../scratch/check_casselgren19.py` -> exit `0`, `CLEAN_ROOM_CASSELGREN19_ALL_OK`.
  - Verified: exact agreement between Theorem 1 (using our independently parsed 43-row Table 1) and exact block-realizability backtracking on all `814` labeled simple graphs without isolated vertices for `n = 2..5`; non-realizability of all `43` Table-1 rows (padded with private leaves); and Part D/E stress witnesses (`K_5` + 4 leaves, `d_1 = 6` `K_{2,2}` shared `w`, `d_1 = 5` `|S_0| = 3` shared `w`).
- **Finder `verify.py`** (750 lines, read in full):
  - External strict AST audit: `IMPORTS: ['ast', 'itertools', 'sys']`, `EXT_AST_HITS: []`.
  - Execution: `.venv/bin/python -B -W error -u targets/casselgren-1805.00260-palette-nm1/verify.py` -> exit `0`, `0` `__pycache__/`:
    `AST_SELF_AUDIT=PASS`, `CHECK_TRIPLE_LEMMA=PASS`, `CHECK_TABLE_1=PASS (checked=1404, labeled_non_realizable=124, canon_with_c01=57, patterns=43)`, `CHECK_EXHAUSTIVE_N2=PASS (1)`, `N3=PASS (4)`, `N4=PASS (41)`, `N5=PASS (768)`, `N6=PASS (27449)`, `CHECK_EXHAUSTIVE_TOTAL=PASS (graphs=28263, s_eq_nm1=9972)`, `CHECK_CRAFTED=PASS (17/17)`, `CHECK_ISOLATED=PASS (8/8)`, `ALL_CHECKS_PASSED`.

## 5. Non-Blocking Nits

1. `PROOF.md:147` (Part D, `d_1 = 5, |S_0| = 4`): *"Those two cases are precisely the `(5, 3)` and `(5, 4)` rows of Table 1 (Condition (T))!"* slightly overstates equality — the conditions `(d_2 = 3, u_2 v_2 ∉ E, |N_W(P_2)| = 1)` and `(d_2 = 4, u_2 v_2 ∈ E, |N_W(P_2)| = 1)` form a **superset** of the two Table-1 rows (e.g., `(5, 3, {ac, ad, bc, bd}, {c, d})` is realizable). Theorem 1 and Table 1 are unaffected because `|N_W(P_2)| = 1` falls directly under Part C, which classifies all such configurations exactly (leaving only `K_5 - cd` and `K_5`).
2. `PROOF.md:94`: informal rhetorical parenthetical (*"which would be a `K_3` on `u, v, w`? No, `u, w` sharing `x` gives `u-v-w-x-u`, a `C_4`..."*) could be tightened in prose.

## 6. Gate 2 / Gate 3 Residuals

- Routed to `watch-3` for Gate 2 novelty check (note `OA W2798912301 cited=12`, `S2=8`, `CR=0` — check `Mattiolo–Mazzuoccolo–Tabarelli DM 2022`, `Proc. YSU 2022`, `Symmetry 2023`, and `2025/2026` Cartesian-product papers). Not Lean 4 formalized; not externally peer reviewed.
