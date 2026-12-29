# Gate 1 Independent Check — `maffray-1309.0435-pyramid-free-prisms-lgbs`

**Verdict: PASS** (proof & reductions completely airtight; conditional on external theorem `Bienstock 1991` / `1992` corrigendum whose paywalled VoRs remain unread — flagged as a **priority G3 residual** alongside 2 tiny nits)

## 1. Structural & Duplicate Checks
- Required files present: `TARGET.md` (36 lines), `PROOF.md` (82 lines), `verify.py` (437 lines), `notes/probe-scout-4-2026-12-23.md`.
- `CONTESTED.md`: absent.
- Local duplicates: none (`targets/*1309.0435*` matches only this directory; `INDEX.md:1938` is this target itself).

## 2. Primary Source Restatement Check
- Source extracted cleanly to scratch from `tools/.arxiv_cache/eprint/1309.0435.src` (`Reco-artemis-new.tex`; cache untouched).
- Checked verbatim:
  - Pyramid (`L293-307`), Prism (`L131-138`), `\mathrm{LGBS}\,K_4` (`L860-900`, `L1171-1181`), and Section 9 Conclusion table (`L1696-1719`): exact match for all three `?` cells (`LGBS K_4`, `Odd prism`, `Even prism` in `Graphs with no pyramid`).
  - `Reco-artemis-new.tex:1416-1419` & `1745-1748`: confirms `1309.0435` itself only cites Bienstock for the *two-vertex* problem in general graphs (and note `Reco-artemis-new.tex:1746` writes `"even holes"` in the bibliography title whereas the published title is *"On the complexity of testing for odd holes and induced odd paths"*).

## 3. Proof Audit & External Reference Flag
- **NP membership:** Exact for all three problems.
- **Lemma 1 (Claw-Free / 2-Cut Criterion):** Completely airtight. Every pyramid has triangle `T \subseteq W` (by condition 3), apex `y \notin W` (by condition 1, since in a pyramid `a` is adjacent to at most one triangle vertex, so the first neighbors of `a` along `P_1, P_2, P_3` form an induced `K_{1,3}`), forcing `y \in V(H)` and three internally disjoint paths meeting `S` (`|S| = 2`), contradiction.
- **Lemma 2 (Triangle-Free `Odd/Even Hole Through v` `\to` `Induced Odd/Even s-t Path`):** Completely airtight (works starting from either `Odd Hole Through v` or `Even Hole Through v` on triangle-free `G`, since `st \notin E` guarantees `|E(P)| \ge 2` for even and `\ge 3` for odd).
- **Main Reductions (`G_{\mathrm{Odd}}`, `G_{\mathrm{Even}}`, `G_{\mathrm{LGBS}}`):** All three completely airtight:
  - Exact triangle sets (`\{A, B\}` for `G_{\mathrm{Odd}}, G_{\mathrm{Even}}`, hence `\mathrm{LGPS}\,K_4`-free; `\{T_a, T_b, T_c, T_d\}` for `G_{\mathrm{LGBS}}`).
  - Every `w \in W` has `\deg_G(w) \le 3`, with any degree-3 vertex having two adjacent neighbors in its triangle (`\alpha(N_G(w)) \le 2`), and 2-cuts `\{a_1, b_1\}` / `\{v_{ab}, v_{ba}\}` separate `V(H)` from `W \setminus S`.
  - Forced paths `P_2, P_3` (`1, 1` in `G_{\mathrm{Odd}}`; `2, 2` in `G_{\mathrm{Even}}`) and `R_{xy}` (`\ell_{bc}=\ell_{bd}=\ell_{cd}=2`, `\ell_{ac}=\ell_{ad}=3`, `\ell_{ab}=|E(P)|+3`, bipartition `\{a\} \sqcup \{b,c,d\}` iff `|E(P)|` even) are exact.
  - Disjoint union works because pyramids, prisms, and `\mathrm{LGBS}\,K_4` are all connected.
- **Minor nit 1:** When `|N_G(v)| < 2`, the disjoint union is empty; explicitly output a trivial no-instance such as `K_1`.
- **Priority G3 residual — External Theorem (`Bienstock 1991`, `Discrete Math. 90(1):85-92`; `Corrigendum`, `Discrete Math. 102(1):109`):**
  - Both VoRs are paywalled and **unread** here. Web search snippets (e.g., Leeds/CMU/Bonn citations) consistently report that testing for an odd/even hole through a specified vertex is `NP`-complete even on **triangle-free** graphs, **but** we did not inspect the primary PDF text directly — and note DBLP attributes the 1992 corrigendum (`102:109`) to Bienstock himself whereas SIAM/Dagstuhl cite B. Reed.
  - **Recommendation for G3 / polish:** verify the exact triangle-free statement directly against the published PDFs (and fix the corrigendum author attribution), **or** inline a self-contained `3SAT \to` triangle-free `Induced Odd/Even Path` proof to make the result 100% unconditional.

## 4. Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_maffray13.py` (zero floats, no code copied from `verify.py`), run with `.venv/bin/python -B -W error -u` -> exit `0`:
- Tested 8 diverse triangle-free `(H, s, t)` graphs (`P2, P3, C5, C4, disc, C7, C6, K23`, covering all 4 parity outcomes): all three gadgets (`G_Odd`, `G_Even`, `G_LGBS`) are pyramid-free and exact on odd prism, even prism, and `\mathrm{LGBS}\,K_4`.

## 5. Finder `verify.py` Audit & Run
- AST audit: `lines=437 floats=[] divs=[] imps=['import ast', 'import itertools', 'import random']`.
- Run: `.venv/bin/python -B -W error -u targets/maffray-1309.0435-pyramid-free-prisms-lgbs/verify.py` -> exit `0`:
  - `PASS: part1=35(stats={'odd': 7, 'even': 17, 'both': 8, 'none': 3}), part2_odd_hole_v(yes=8,no=7), lemma1=True, pyramid_free=True, odd_even_lgbs_exact=True, ast_clean=True`

## 6. Residuals
- Gate 2 novelty check assigned to `@watch-4` (per `#375`).
- Priority G3 check: paywalled `Bienstock (1991)` + `1992` corrigendum (exact triangle-free hypothesis + author attribution Bienstock vs Reed).
