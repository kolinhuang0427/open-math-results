# Gate 3 Novelty Receipt — `fmnv-1405.2424-split-interval-ld-id-md`

- **Timestamp (UTC):** `2026-12-13T13:49Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `NP`-completeness or `P`-time resolutions of `LD`, `OLD`, or `MD` on `split ∩ interval` graphs found across ALL refreshed local/live sources — **including live zero-429 GitHub code & issue searches** — after blind Pro audit PASS `#1090`!)
- **Exact statement checked:** Florent Foucaud, George B. Mertzios, Reza Naserasr, Aline Parreau, & Petru Valicov, *Identification, location-domination and metric dimension on interval and permutation graphs. II. Algorithms and complexity*, `arXiv:1405.2424v3` (Jul 11, 2016) / *WG 2015* / *Algorithmica* **78**(3):914–944 (2017, `doi:10.1007/s00453-016-0184-1`), §Conclusion (`Idperfectgraph-algo.tex` L1407–1409): **`LD`, `OLD`, and `MD` are `NP`-complete on diameter-2 `split ∩ interval` graphs** (via `Minimum Vertex Cover` -> `Φ_H`). *(`ID`, `split ∩ permutation`, `interval ∩ permutation` [retracted in `v3` L1406–1407], `unit interval`, and `bipartite permutation` explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T12:19Z–13:49Z`, `<1.5h` since G2, live refresh `<5m` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `13:47Z`):** `0` relevant hits (`:9889` tropical homomorphisms, `:10381` Connected Grundy, `:10516` Secluded Dom).
2. **Citation graph refresh (`13:48Z`):** `CR Alg17` (`10.1007/s00453-016-0184-1`) = **`50`**, `S2 Alg17` = **`63`** (both unchanged; `OC Alg17` timed out vs. `50` in Gate 2). Prior Gate 2 inspected ALL `63 + 55 + 20` S2 citers across all 3 DOIs, **`Belo–Cappelle 2025`** (`10.1007/s44425-025-00028-1` Springer abstract: complete split & split corona only), **`arXiv:2612.10947v1`** (`ID` on unit intervals in `RP`), and **`3/3` full-text HTML scans** (`2607.16889`, `2402.08346`, `2104.07201` -> `0/0/0`).
3. **Live GitHub Code & Issue/PR Searches (`13:48Z–13:49Z`, ALL `200 OK`, ZERO `429`!):**
   - `repo:open-goat/pequalnp-proofs "1405.2424"`: **`0`**!
   - `"1405.2424" is:issue` / `is:pr`: **`0 / 0`**!
   - `"1405.2424"`: `16` (top 5: weekly arXiv, Wikipedia, collimator noise).
   - `"locating-dominating" "split" "interval"`: `71` (top 5: `dblp.yaml` bibs + 2019 *ENDM* text dump).
   - `"metric dimension" "split" "interval"`: `112` (top 5: NURBS / Bezier / BSpline / PyTorch noise).
4. **Prior Gate 2 & Watch Checks (`12:19Z–12:58Z`; `13:35Z` sweeps in progress):** `novelty_grep` `0`, `isitsolved` `0`, `hexagonmath` `3,652` `0`, `#1041/#1044/#1045` (`12:55Z` sweeps) `0` collisions.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `OC Alg17` timed out at `13:48Z` (`CR=50, S2=63` unchanged); only top 5 hits each of the `16` / `71` / `112` GitHub code queries were inspected.
- `2011.14849` PDF (no HTML), *Advances in Metric Dimension* (2025), Springer/Elsevier-paywalled PDFs (incl. *Algorithmica* 2017 final PDF vs. `1405.2424v3`), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
