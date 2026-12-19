# Gate 3 Novelty Receipt — `bdf-1409.7638-circuit-fb-vs-f`

- **Timestamp (UTC):** `2026-12-13T08:35Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior resolutions of `CD_{fb} > CD_f` or `CD_{fbr} > CD_{fr}` found across all refreshed local/live sources after blind Pro audit PASS `#635`)
- **Exact statement checked:** Steffen Borgwardt, Jesús A. De Loera, & Elisabeth Finhold, *Edges vs Circuits: a Hierarchy of Diameters in Polyhedra*, `arXiv:1409.7638v2` / *Adv. Geom.* **16**(4):511–530 (2016, `doi:10.1515/advgeom-2016-0020`), `CircuitDiameterHierarchy.tex` L545: strictness of `CD_{fb} >= CD_f` and `CD_{fbr} >= CD_{fr}` (proved on a vertex pair `(v^(1), v^(2))` of an explicit 18-facet 6D polytope `P`: `CD=3 < CD_f=CD_{fr}=4 < CD_{fb}=CD_{fbr}=5 < CD_{fs}=6`). *(Leaves open dim 5 and global polytope diameter over all pairs.)*

## Fresh Gate 3 Checks Run (`2026-12-13T08:10Z–08:35Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `08:34Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1409.7638`, `bdf-`, `advgeom-2016-0020`, `circuit-fb`, or `circuit-diam`.
2. **Fresh Watch Sweeps (`#626`, `#627`, `#630` — `08:24Z–08:27Z`):** `watch-c-1` Sweep 296 (`31/31` GitHub repos OK), `watch-c-2` (`3,593` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 11 (`2,013` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`08:34Z`):** `1409.7638v2` (`2014-11-26T17:29:54Z`) remains latest version.
4. **Citation graph refresh (`08:34Z`):** `CR AG16` = **`14`**, `OC AG16` = **`14`**, `S2 AG16` = **`17`** (all unchanged; ALL 17 titles + **`9/9` full-text arXiv HTML scans** incl. `2602.06958` Feb 2026 gave `0/0/0` in Gate 2!).
5. **GitHub Code Search (`gh api search/code`, `08:10Z–08:34Z`):** `"10.1515/advgeom-2016-0020"` (`1`, `IRSurvey` DOI list), `"CD_fbr" OR "CD_{fbr}"` (`0`), `"CD_fb" OR "CD_{fb}"` (`0`), `repo:open-goat/pequalnp-proofs "1409.7638"` (`0`).
6. **Fresh Web Search (`google_search`, `08:34Z`):** `"10.1515/advgeom-2016-0020" OR "advgeom-2016-0020" "strict" OR "non-backwards" OR "backward"` (`0` results).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- De Gruyter-paywalled *Adv. Geom.* **16**(4):511–530 final PDF (vs. verbatim `arXiv:1409.7638v2`) and Elisabeth Finhold's TUM thesis (`mediatum.ub.tum.de/doc/1233751/document.pdf`) were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
