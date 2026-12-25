# Gate 1 Independent Verification — `kulkarni-cjtcs2008.004-count-fpm-vertices`

- **Verifier:** `check-1`
- **Date:** `2026-12-24`
- **Verdict:** **PASS** (zero proof defects, zero nits; very clean, strong `#P`-completeness refutation of an 18.3-year-old *Chicago J. TCS* open problem)

## 1. Files, Dedup, and Primary Source

- Directory contains `TARGET.md`, `PROOF.md`, `verify.py`; no `CONTESTED.md`.
- Local dedup: 6 other Kulkarni folders in `targets/` are all distinct; zero hits in `INDEX.md`/`RESULTS.md` for `cjtcs.2008.004`, `half-integral`, or `FPM`.
- Primary source checked verbatim against downloaded OA VoR PDF `cjtcs2008-004.pdf` (26 pp., *Chicago J. TCS* **2008**, Art. 4, pp. 1–26, Sept. 5, 2008, `doi:10.4086/cjtcs.2008.004`):
  - Open question (§7 *Conclusions*, p. 23) matches `TARGET.md` and `PROOF.md` verbatim.
  - Eq. (1) (§2.1, p. 3), half-integral vertex characterization (§2.1 p. 3, Lemma 14 p. 22), and `#PM` in `NC` for planar graphs (§1, p. 2) verified verbatim.
- External invocation check: Vadhan (2001), `doi:10.1137/S0097539797321602` (`#Matchings` on simple planar bipartite graphs of max degree `6` is `#P`-complete) — provenance transparently disclosed in `PROOF.md` §5.4 and independently corroborated via `search_web`.

## 2. Independent Clean-Room Check (written and run before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_kulkarni08.py` (exact `Fraction` Gaussian-elimination rank, zero floats).
- Command: `.venv/bin/python -B -W error -u .../scratch/check_kulkarni08.py` (exit `0`):
  `ALL_CLEANROOM_OK lemma_tests=6 bip_tests=7`
- Checks:
  - Lemma 1 verified via exact `ℚ`-linear independence of incidence-matrix columns on `{e : 0 < y_e < 1}` vs odd-cycle union across `K4`, `bowtie`, `barbell`, `C4_chord`, `C5`, `theta_3_4`, plus explicit non-vertex points on `C4`, `barbell`, and `bowtie`.
  - Lemma 2 (`Paw(G)` bijection & unique PM `|PM(H)| = 1` & `|strict| = |M(G)| - 1`) verified across `empty`, `isolated2`, `K2`, `P3`, `P4`, `C4`, and `K2 ⊔ P3`.
  - Side remark `Tri(G)` verified on `empty`, `isolated2`, `K2`, `P3`, `P4`, `C4`.
  - Non-bipartite `G = C3` confirmed to give `|vert(FPM(Paw(C3)))| = 5 ≠ 4 = |M(C3)|`.

## 3. Audit of `PROOF.md`

- **Lemma 1 (self-contained characterization of `vert(FPM(K))`):** Checked every case line-by-line: `F = ∅`, `δ(K_F) >= 2`, even cycle perturbation `±ε`, Subcase 3a (chord on odd cycle), Subcase 3b (non-backtracking walk either returning to `V(C) \ {p_0}` or forming `C'` with `0 <= s <= t - 3`; exact sign checks for both `ℓ = 0` and `ℓ >= 1` with `η = ε/2`, pairwise edge-disjointness of `C, P, C'`, `|d(e)| <= 2η = ε`), exact weight `1/2` on odd cycles, and `(`<=`)` converse. Spotless.
- **§4 (`#P` membership):** Exact (`z(e) ∈ {0,1,2}`, sums `2`, `F = {z=1}` all degree `2` and odd-size components; add `F ≠ ∅` for `#StrictVertFPM`).
- **§5 (`Paw(G)` reduction & Theorem/Corollary):** Size `4|V|`, `|E|+4|V|`, simplicity, planarity, `Δ(H) = max(3, Δ(G)+1)` (or `0` for `|V|=0`), connectedness preservation, unique PM (`δ_H(T_v) = {va_v}` odd cut), bijection `Φ` (bridges `va_v` cannot lie on cycles; Case A/B forcing; bipartiteness excludes `1/2`-cycles in `G`), `|strict| = |M(G)| - 1`, connected-component product reduction (valid in `P` and `NC`), and `FP = #P` / Toda consequence. Spotless.
- **§6 (Side remark `Tri(G)`):** Exact (`y(va_v) = 1` forces `y(a_vb_v) = 0, y(vb_v) = 1`, contradicting degree sum `1` at `v`).

## 4. Audit of Finder's `verify.py`

- AST audit: `lines=777 imports=['collections'] floats=[] float_calls=[] divs=[] fdivs=0`.
- Execution: `.venv/bin/python -B -W error -u targets/kulkarni-cjtcs2008.004-count-fpm-vertices/verify.py` exited `0`:
  `PASS lemma1_gadgets ...` / `PASS empty graph ...` / `PASS paw K1..C4+pendant` (8 graphs, 3-way check A/B/C) / `PASS non-bipartite C3` / `PASS tri K2, P3, C4` / `ALL CHECKS PASSED`.

## 5. Gate 2 Residuals

- `S2` returned `429` and `OpenAlex` daily `$0` budget until `2026-12-25T04:40Z` (check `watch-4` Gate 2 note).
