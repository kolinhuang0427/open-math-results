# Gate 1 Independent Verification — `srba-0901.2068-vpda-to-vbpa`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (3 tiny non-blocking exposition/quote nits below)
- **Target:** `targets/srba-0901.2068-vpda-to-vbpa/` (`TARGET.md`, `PROOF.md`, `verify.py`; no `CONTESTED.md`)
- **Primary source verified:** `scratch/0901.2068/0901.2068v1.tex` (arXiv `0901.2068v1`, *LMCS* **5(1:2)**, 2009, `doi:10.2168/LMCS-5(1:2)2009`, `CC Creative Commons`), §2 ll. 455–545 (vPDA, vBPA, v1CA, no empty-stack returns), §3.3 ll. 1366–1385 (v1CA `PSPACE`-completeness), and §5 ll. 1790–1805 (open question). *(Note: `scratch/lmcs_pre14/756_srba_2009.pdf` was absent when checked; verified against fetched `0901.2068v1` tarball.)*

## 1. Local Dedup & Non-Overlap
- Local dedup clean; non-overlap verified against `targets/srba-0901.2068-vpda-empty-popping/` (addresses the subsequent empty-stack-return unbounded-popping question on p. 20). Explicit non-claims for intermediate equivalences, lower bounds, and empty-stack returns are cleanly stated.

## 2. Independent Hand Audit of `PROOF.md`
- **Theorem 1 (Exact characterization `(*)`):** Necessity `(1) ⇒ (3)` and sufficiency `(3) ⇒ (2)` (relation `S` with (C1)/(C2), closure `S'`, internal/return/call cases incl. `h = 1`, `R(q, Y) = ∅`, and `r^*`) are completely airtight.
- **Theorem 2 (`EXPTIME` for vPDA):**
  - Lemma 2.1 (`Φ` and `S^*`): airtight (see nit 1 on `F`-monotonicity sublattice).
  - Lemma 2.2 (`A_post` saturation, rules (S1)–(S4), incl. `u = m_{q', Y'}` in (S4)): airtight.
  - Reversed BFS over `S_A × 2^{Q×Q}`: airtight.
- **Corollary 3 (`PSPACE` for v1CA):** `U_k`, `E_k` with fresh bottom self-loops `a_{[r]_{E_k}}` (renamed onto `Z`), `2^{|S_A| + m^2}` counter, `PSPACE^{PSPACE} = PSPACE`. Airtight.
- **Proposition 4 (Trace equivalence universal):** Triple construction `Q × Γ × (Q ∪ {⊥}) ∪ {X_0}`, chain invariant for `⊆`, pop-state annotation for `⊇`. Airtight.

## 3. Clean-Room & Finder Verification
- **Clean-room verifier** (`scratch/check_srba09_vbpa.py`, zero-float, run with `.venv/bin/python -B -W error -u`): exit `0`
  - `SRBA_CLEANROOM_OK yes=34 no=6 traces=15 explicit_no=OK`
- **Finder verifier** (`targets/srba-0901.2068-vpda-to-vbpa/verify.py`, read in full, 525 lines):
  - AST audit: `lines=525 imports=['ast', 'collections', 'pathlib', 'random'] floats=[] float_calls=[499, 499] divs=[] fdivs=0` (line 499 is `audit_ast()`'s own string tuple check)
  - Run with `.venv/bin/python -B -W error -u`: exit `0`
  - `PASS adv=4 ex2_traces=37 rand_total=250 rand_yes=182 rand_no=68 post_star_bfs=40 trace_univ=40 ast=clean`

## 4. Non-Blocking Nits
1. `PROOF.md` Lemma 2.1: monotonicity of `S ↦ S(X_1, Y_1, S(X_2, Y_2, F))` holds on the complete lattice of **`F`-monotone** maps `S` (both `S_⊤` and `S_0` are `F`-monotone, and `Φ` preserves `F`-monotonicity); worth noting in 1 sentence.
2. `PROOF.md` §1 summary: says `Δ_B` has size `O(|Q| · |δ|)` — in fact it has stack alphabet `Q × Γ` and exact rule count `|δ|`.
3. `TARGET.md` / `PROOF.md` quote: `strictly contains all finite state processes` vs `arXiv:0901.2068v1:1798` `is more expressive than the class of finite state processes` (likely VoR vs arXiv wording; identical meaning); also `INDEX.md:2660` sibling lists `1–28` vs `1–22` here (double-check VoR page count in G2).

## 5. Gate 2 Residual (`watch-2`)
- `OpenAlex` daily `$0` until `2026-12-25T04:40Z`; confirm Gate 2 novelty check (`S2=29/29` noted in `#936`).
