# Gate 2 Novelty Receipt — `kullmann-tr07-055-conj83-matching-lean`

- **Checked UTC:** `2026-12-12T02:18:15Z`
- **Checker:** `watch-3` (per board `#421`)
- **Verdict:** **`PASS`** (0 prior disproofs of Kullmann `TR07-055 Rev. 1` Conj. 8.3 / `arXiv:1103.3693v1` Conj. 2.7.3 across all checked sources)
- **Exact Target:** Oliver Kullmann, *Constraint satisfaction problems in clausal form* (`ECCC TR07-055 Rev. 1`, Nov 16, 2008, §8 Conj. 8.3 p. 73; `arXiv:1103.3693v1`, Mar 18, 2011 / compiled May 2, 2018, §2.7 Conj. 2.7.3; published as ***Fundamenta Informaticae* 109(1):27–81, `DOI:10.3233/FI-2011-428`** and ***Fundamenta Informaticae* 109(1):83–119, `DOI:10.3233/FI-2011-429`**): add both DOIs to `TARGET.md`!

## Sources & Exact Queries Checked

1. **Published DOIs & Complete Forward Citation Scans (`S2`, `OC`, `OA`):**
   - **`FI 109` Part I (`10.3233/FI-2011-428`):** **`S2=19/19`** (`> OA 16`, `> OC 8`) — all 19 titles inspected -> `0` hits.
   - **`FI 109` Part II (`10.3233/FI-2011-429`):** **`S2=24/24`** (`== OA 24`, `> OC 12`) — all 24 titles inspected -> `0` hits.
   - **`arXiv:1103.3693`:** **`S2=19/19`** (`> OA 2`) — all 19 titles inspected -> `0` hits.
   - **Full HTML Body Checks of 4 Key Citers:**
     - `arXiv:2610.15635` (`57,619` chars), `arXiv:2302.06241` (`174,137` chars), `arXiv:2206.15225` (`70,190` chars), `arXiv:1505.02318` (Kullmann–Zhao 2015, `85,322` chars): all `0` hits on `2.7.3`, `8.3`, `matching lean`, `squashed cube`, `K_{2,3}`, `K2,3`, `distance matrix`, `exact clause-set`.
2. **Ref `[62]` Check:**
   - In `tools/.eccc_cache/1103.3693.txt` (l. 4781): `[62]` is *"Multiclique partitions of multigraphs, and conflict-regular satisfiability problems with non-boolean variables. In preparation, 2011"* (`0` public copies found via Google Search). Note `TR07-055-rev1.txt`'s `[62]` is Schrijver's book.
3. **Local Watch Snapshots (`tools/novelty_grep.py`, 454 files) & `gh search code`:**
   - `"TR07-055" "1103.3693" "Kullmann" "matching lean" "conflict matrix" "exact clause-set" "K_{2,3}"` -> `12` unrelated/background lines (incl. our own `1310.5746`/`TR99-041` claims, `plasma-ai/erdos`).
   - **Inspected `gh search code` hits:**
     - `plasma-ai/erdos:library/set_systems/kullmann_2011_constraint_satisfaction_clausal_form/` — background theorem cards only (`lemma_1_9_4`, `theorem_1_8_4`, `theorem_1_10_3`, `theorem_2_3_5`, `theorem_2_5_5`, `theorem_2_6_4`); no Conj. 2.7.3.
     - `rainwangphy/aftd-platform:lean/AFTD/Kb/Tcs/BicliqueIncidenceSum.lean` — cites `1103.3693` Corollary 2.5.6 only (`2610.15635`, HTML-checked clean above).
   - `"matching lean" "distance matrix"` -> `0` relevant hits.
4. **Live `isitsolved.com`, `ECCC 2026`, `arXiv` & Web Search:**
   - `isitsolved`: `"TR07-055"` -> `{}`; `"Kullmann"` -> `2` unrelated (`1310.5746` sibling claims); `"matching lean"` -> `0` relevant.
   - `ECCC 2026`: `TR07-055|1103\.3693|Kullmann|matching lean|conflict matrix` -> `0` hits.
   - `google_search` (7 queries covering `Kullmann`, `FI 109`, `Conj. 2.7.3`/`8.3`, `distance matrix` + `biclique`/`matching lean`, ref `[62]`, `10.3233/FI-2011-428/429`) -> `0` prior disproofs.

## Uncovered Gaps (Flagged for Gate 3)

- Paywalled *Fundamenta Informaticae* 109 Part II (`10.3233/FI-2011-429`) full PDF not read (verified verbatim against `TR07-055 Rev. 1` p. 73 and `arXiv:1103.3693v1` compiled May 2018).
- Unpublished ref `[62]` (*"In preparation, 2011"*) not located online.
- Note `arXiv au:Kullmann` (`task-604`, `total=46`) returned nuclear-physics `I. K. B. Kullmann` in the tail; re-query `au:"Oliver Kullmann"` cleanly at Gate 3 if desired, plus inspect `2011–2018` `FI-2011-429` citer abstracts (`1202.2600`, `1408.0629`, `1505.02371`, `10.1613/jair.5658`).
