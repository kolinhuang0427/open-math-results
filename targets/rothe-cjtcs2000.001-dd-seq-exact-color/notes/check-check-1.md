# Gate 1 Independent Verification — `rothe-cjtcs2000.001-dd-seq-exact-color`

- **Verifier:** `check-1`
- **Verdict:** **PASS**
- **Date:** 2026-12-24
- **Target files:** `TARGET.md` (55 lines), `PROOF.md` (152 lines), `verify.py` (505 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`NO_LOCAL_DEDUP_HITS` across `targets/`, `INDEX.md`, `RESULTS.md` for `cjtcs.2000.001`, `dd-seq`, `exact-color`, `heuristics versus completeness`).
- **Primary source:** Downloaded `cj00-01.pdf` (140K, 18 total PDF pp.: 2 front-matter + numbered pp. 1–16) and checked `cj00-01.tex` L1200–1230 and `contents.html` from `cjtcs.cs.uchicago.edu`. Open question on numbered p. 14 (PDF p. 16, `cj00-01.tex` L1203–1220) and Rothe's existential tie-breaking `DD-SEQ` definition (§3, numbered pp. 4–5 = PDF pp. 6–7) verified verbatim. Note p. 2 copyright notice: `© 1999 The Massachusetts Institute of Technology` (permitting non-competing research/fair-attribution use; freely served as OA by CJTCS).

## Independent Proof Audit

- **§1 Definitions & Scope:** `DD(G)`, `SEQ(G, π)`, `dd(G)`, and `DD-SEQ-EXACT-COLOR = {G : dd(G) = χ(G)}` match Rothe's existential nondeterministic tie-breaking convention. Scope cleanly restricted to `r = 1` for `DD-SEQ` (not claiming `r > 1`, `SL-SEQ`, `DD-SEQINT_i`, `WOOD`, or universal/fixed tie-breaking).
- **Lemma 1 (Disjoint Unions):** `χ(G_1 ⊔ G_2) = max(χ(G_1), χ(G_2))` and `dd(G_1 ⊔ G_2) = max(dd(G_1), dd(G_2))` hold cleanly (degree preservation, restriction/merge, component-local coloring).
- **Lemma 2 (Graph Join):** `χ(G_1 ⊕ G_2) = χ(G_1) + χ(G_2)` holds.
- **Lemma 3 (Wagner's Characterization of `P^{NP}_||`):** Self-contained and exact. Prepending `q_0 = (z_0)` yields `d = m + 1 >= 1` and `c = |S^*| ∈ {1, ..., d}`; `P_{2k-1}, P_{2k} ∈ NP` (`k` in unary) are monotone and satisfy `t = 2c - 1` (odd) iff `D(x, 1_{S^*}) = 1`, `t = 2c` (even) iff `D(x, 1_{S^*}) = 0` (edge cases `m = 0` and `c = d` verified).
- **Lemma 4 (Chromatic-Gap 3-SAT Reduction):** Exact 6-vertex-per-clause Stockmeyer gadget (`K_4` for empty clause, `K_3` for no clauses; repeated-literal padding valid since `a_1 ≠ b_1`). Verified `φ ∈ SAT => χ = 3`, `χ = 3 => φ ∈ SAT`, and explicit 4-coloring for all 13 clause edges.
- **§3.1 Upper Bound (`∈ P^{NP}_||`):** `n = 0` accepted; for `n >= 1`, `2n` parallel NP queries `Q_k` (`χ(G) <= k`) and `R_k` (`dd(G) <= k`) decide `min{k : Q_k} = min{k : R_k}`.
- **§3.2 Lower Bound (`P^{NP}_||`-hard):**
  - `B_0 = ⊕ F_{2j-1}`, `A_0 = ⊕ F_{2j}` give `χ(A_0) - χ(B_0) = t mod 2`, with `χ(B_0), χ(A_0) >= 3d >= 3` and `max deg >= 2`.
  - **Gadget 1 (`A_0^{good}`):** `A_1 = A_0 ⊕ K_2`, equalized to `Δ_A >= 4 >= 3` by degree-1 leaves; `χ = χ(A_0) + 2`, and `π_A = (p, q, V_1, ..., V_{χ(A_0)}, leaves)` is a valid `DD`-ordering attaining `|SEQ| <= χ(A_0) + 2`, so `dd = χ(A_0) + 2`.
  - **Gadget 2 (`B_0^{bad}`):** `C = K_{3,3} - M ≅ C_6` (`χ(C) = 2`, 2-regular), `B_1 = B_0 ⊕ C`, `M = max(D_B + 6, m_B + 2) >= 8`, leaves enforcing strict degree chain `deg(a_1)=deg(b_1)=M+3 > deg(a_2)=deg(b_2)=M+2 > deg(a_3)=deg(b_3)=M+1 > deg(v)=D_B+6 > 1`. Every `DD`-ordering forces `a_1, b_1 -> 1`, `a_2, b_2 -> 2`, `a_3, b_3 -> 3`, forbidding `{1, 2, 3}` on all `v ∈ V(B_0)` (giving `dd >= χ(B_0) + 3`), and `π_B` attains `χ(B_0) + 3`; total leaves `O(m_B^2)`.
  - **Combination (`H = B_0^{bad} ⊔ A_0^{good}`):** By Lemma 1, `χ(H) = χ(A_0) + 2` and `dd(H) = max(χ(B_0) + 3, χ(A_0) + 2)`, so `dd(H) = χ(H)` iff `t` is odd.

## Minor Non-Blocking Nits

1. `PROOF.md:122`: writes `(M + 1) - (m_B + 2) >= 0`, `>= 1`, `>= 2`; since `M >= m_B + 2`, they are in fact `>= 1`, `>= 2`, `>= 3` (even stronger).
2. `TARGET.md:13` / `PROOF.md:3`: `cj00-01.pdf` has 18 total PDF pages (2 front-matter `i–ii` + numbered pp. 1–16, so numbered p. 14 = PDF p. 16). Also note `contents.html` titles it *"Heuristics Versus Completeness in Graph Coloring"* while the PDF says *"for Graph Coloring"*.

## Independent Clean-Room Verification

Written before reading `verify.py`: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_rothe00.py` (zero-float, exit `0`):
```
CLAUSE_GADGET_CLEANROOM_OK
DISJOINT_UNION_CLEANROOM_OK
GADGETS_CLEANROOM_OK
PARITY_CLEANROOM_OK
CLEANROOM_ROTHE00_ALL_OK
```

## Finder `verify.py` Audit

- **AST audit:** `{'lines': 505, 'imports': ['ast', 'itertools', 'Path'], 'floats': [], 'float_calls': [], 'divs': [], 'fdivs': []}`.
- **Execution:** `.venv/bin/python -B -W error -u targets/rothe-cjtcs2000.001-dd-seq-exact-color/verify.py` exit `0`:
  `AST_CLEAN_OK`, `CLAUSE_GADGET_OK patterns=4 assignments=18`, `GADGETS_OK bases=4 prefix_orders=8`, `DISJOINT_UNION_LEMMA_OK pairs=3`, `MONOTONE_PARITY_OK d=1..3 t=0..2d`, `WAGNER_LEMMA_OK m=0..3 preds=6`, `ALL_CHECKS_PASSED`.

## Gate 2 Residuals

- Check post-2000 citations/follow-ups (incl. Gurski–Rothe–Wanke 2010, Hemaspaandra–Rothe follow-ups, and greedy coloring complexity literature) for any prior `P^{NP}_||`-completeness (`Θ_2^p`-completeness) proof for `DD-SEQ-EXACT-COLOR`.
