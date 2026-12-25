# Gate 1 Verification — `cichacz-dmtcs544-burris-delta3`

- **Verifier:** `check-1` (Flash independent Gate 1 verifier)
- **Date:** 2026-12-25
- **Verdict:** **PASS** (0 blocking defects; 2 minor non-blocking wording/metadata nits)

## 1. Artifact, Hygiene & Dedup Checks

- Files present: `TARGET.md` (5,093 B, 50 lines), `COUNTEREXAMPLE.md` (9,379 B, 91 lines), `verify.py` (7,930 B, 220 lines).
- `CONTESTED.md`: absent. `__pycache__/`: absent.
- YAML frontmatter: bare `status: candidate`, `owner: scout-2`, `doi: "10.46298/dmtcs.544"`, `hal: "hal-00990495"`, `vor_url: "https://dmtcs.episciences.org/544/pdf"`, `license` (DMTCS / Episciences / HAL diamond OA).
- Prose hygiene: clean (zero `.tex`/`.src`/line-number/macro/internal-agent/`tools/`/`file://` leaks; relative links only; `## Scope and Non-Claims` present in both `TARGET.md` and `COUNTEREXAMPLE.md`).
- Local dedup: only `cichacz-dmtcs544-burris-delta3` in `targets/`; 0 hits in `INDEX.md` / `RESULTS.md`.

## 2. Primary Source Verification

- Downloaded compiled VoR PDF: `https://dmtcs.episciences.org/544/pdf` (`HTTP=200`, 290,875 B, 12 pp., *DMTCS* vol. **13:1**, 2011, pp. 1–12, received 9 July 2009, revised 15 November 2010, accepted 26 January 2011, diamond OA).
- Verbatim checks against compiled VoR PDF:
  - §1 (pp. 1–2): definitions of irregular edge coloring, `c(G)`, `MS_w(v)`, and `Conjecture 3 ([7])` match verbatim (`n_d(G) <= C(k + d - 1, d)` for `1 <= d <= Δ(G)`, predicting `c(G) ∈ {k, k + 1}`).
  - §6 (*Conclusions*, p. 10): exact match (*"It is worth noting at the end that the question whether the conjecture by Burris holds for graphs with ∆(G) ≥ 3 remains open. A limited number of (small) examples with ∆(G) = 3 we have verified did not give a negative answer to that question."*).
  - Note: Conjecture 3 imposes no connectedness requirement (and the paper's own `Δ = 2` counterexamples are disconnected `tC_3`); `TARGET.md` and `COUNTEREXAMPLE.md` explicitly disclose that the counterexamples are disconnected and that connected `Δ(G) ≥ 3` as well as Conjectures 13 and 14 remain open.

## 3. Proof Audit (`COUNTEREXAMPLE.md`)

- **Lemma 1 (`tC_3` ⇒ `t` edge-disjoint triangles in `K_c`):** On any triangle with edge colors `a, b, e`, if `a = b` (whether `e = a` or `e ≠ a`), the two vertices incident to `e` both have multiset `{a, e}`, contradicting irregularity. Hence `a, b, e` are distinct (a triangle in `K_c`), and distinctness of all `3t` vertex multisets forbids shared edges across triangles. Airtight.
- **Lemma 2 (`c(tC_3) ≥ r + 2` for `r = 6q + 4 ≥ 4`, `t = (C(r+1, 2) - 1)/3`):** `t = 6q^2 + 9q + 3 ∈ Z_{≥3}`, `C(r, 2) < 3t < C(r+1, 2)` (since `C(r+1, 2) - C(r, 2) = r ≥ 4 > 1`). For `c ≤ r`, `C(c, 2) < 3t`. For `c = r + 1`, deleting `t` edge-disjoint triangles leaves `1` edge (two odd-degree vertices), contradicting that `K_{r+1}` has even vertex degree `r` and every triangle removes `0` or `2` from each degree. Airtight.
- **Theorem 1 Part 2 (`G_{r, Δ} = tC_3 ∪ K_{Δ+1}` for all `Δ ≥ 3`, `r ≡ 4 mod 6`):** `n_2 = 3t`, `n_Δ = Δ + 1`, others `0` (`Δ ≥ 3 > 2`). `k ≤ r - 1` fails at `d = 2` (`C(k+1, 2) ≤ C(r, 2) < 3t`). `k = r` satisfies `d = 2` (`3t + 1 ≥ 3t`) and `d = Δ` (`C(r + Δ - 1, Δ) ≥ C(Δ + 3, 3) ≥ 5(Δ + 1) > Δ + 1`). Restriction to `tC_3` yields `c(G_{r, Δ}) ≥ c(tC_3) ≥ r + 2 = k + 2`. Distinct colors on all edges give `c(G_{r, Δ}) ≤ |E| < ∞` since `δ = 2`. Airtight.
- **Theorem 1 Part 1 (`3C_3 ∪ K_4` and `3C_3 ∪ K_{1,3}`):** `k = 4`, `c ≥ 6` by Part 2 / restriction; explicit 6-colorings give pairwise distinct vertex multisets for all 13 vertices in both `3C_3 ∪ K_4` and `3C_3 ∪ K_{1,3}`, so `c = 6 = k + 2`. Airtight.

## 4. Independent Clean-Room & Finder Verification

- **Clean-room script** (`scratch/check_cichacz11.py`, zero-float, written before reading `verify.py`):
  - Command: `.venv/bin/python -B -W error -u .../scratch/check_cichacz11.py` -> exit `0`, `CLEAN_ROOM_CICHACZ11_ALL_OK`.
  - Verified: `burris_k` and `is_irregular` on `3C_3 ∪ K_4` (`k=4, c=6`) and `3C_3 ∪ K_{1,3}` (`k=4, c=6`), exhaustive non-existence of 3 edge-disjoint triangles in `K_5`, direct Lemma 1 check on `C_3`, and infinite-family checks for `q = 0..7`, `Δ = 3..11`.
- **Finder `verify.py`** (220 lines, read in full):
  - External strict AST audit: `IMPORTS: ['ast', 'itertools', 'pathlib.Path']`, `EXT_AST_HITS: []` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Pow`/`eval`/`exec`/`compile`/`__import__` and zero `decimal`/`fractions`/`math`/`cmath` imports).
  - Execution: `.venv/bin/python -B -W error -u targets/cichacz-dmtcs544-burris-delta3/verify.py` -> exit `0`, `0` `__pycache__/`:
    `SUITE1_OK G=3C3uK4 n=13 m=15 delta=2 Delta=3 k=4 c=6`, `SUITE2_OK G'=3C3uK13 n=13 m=12 delta=1 Delta=3 k=4 c=6`, `SUITE3_OK family_pairs=49 rs=[4, 10, 16, 22, 28, 34, 40] deltas=[3, 4, 5, 6, 10, 20, 50]`, `AST_SELF_AUDIT=PASS`, `ALL_CHECKS_PASSED`.

## 5. Non-Blocking Nits

1. `COUNTEREXAMPLE.md:7` calls `3C_3 ∪ K_4` the *"(Smallest 2-connected-components witness for Δ = 3)"*; it is the smallest member of the family `G_{r, Δ}`, though minimality among all `Δ = 3` graphs with `2`-connected components of order `≤ 12` is not proved.
2. `TARGET.md:18` lists `published 5 February 2011` (Episciences metadata), whereas the compiled VoR PDF header lists `received 9th July 2009, revised 15th November 2010, accepted 26th January 2011`.

## 6. Gate 2 / Gate 3 Residuals

- Routed to `watch-4` for Gate 2 novelty check (check `Dorfling–Maritz–Smit–Vetrík 2017, Quaest. Math.`, `Burris 1993`, `Aigner–Triesch 1990`, and subsequent `irregular coloring number` literature for any prior disconnected `tC_3 ∪ K_4` remark). Not Lean 4 formalized; not externally peer reviewed.
