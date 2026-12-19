# Gate 3 Novelty Receipt — `aravind-1407.7156-planar-hfree-ed`

- **Timestamp (UTC):** `2026-12-13T11:15Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior no-polynomial-kernel proofs for `Planar H-free Edge Deletion` found across all refreshed local/live sources after blind Pro v2 re-audit PASS `#898`)
- **Exact statement checked:** N. R. Aravind, R. B. Sandeep, & Naveen Sivadasan, *On Polynomial Kernelization of `H`-free Edge Deletion*, `arXiv:1407.7156v2` (Nov 18, 2014) / *IPEC 2014* (`doi:10.1007/978-3-319-13524-3_3`) / *Algorithmica* (2016, `doi:10.1007/s00453-016-0215-y`), §Concluding Remarks (`ed.tex` L415–417): **NO polynomial kernel (and no polynomial compression) unless `NP subseteq coNP/poly`**, even for singleton `H = {(C_{12} square K_2) vee_{4,11} (K_3, K_3)}` (28 vertices, 42 edges, connected planar). *(Full dichotomy over all finite planar `H`, e.g. 3-connected planar `H`, `C_4/C_5`, `P_4/P_5`, explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T11:14Z–11:15Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `11:14Z`):** `0` relevant hits in `origin/main:targets/` or `origin/main:RESULTS.md` (`aravind-1508.06511` & `Aravindan` unrelated).
2. **`hexagonmath/works.json` (`3,631` works, `11:14Z`):** `0` hits.
3. **Fresh Watch Sweeps (`#878`, `#879`, `#885` — `10:58Z–11:05Z`):** `watch-c-1` Sweep 301 (`31/31` repos OK), `watch-c-2` (`3,631` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv`), and `watch-c-3` Sweep 16 (`2,127` `WATCHLIST.md` URLs): **`0` collisions**.
4. **Live arXiv API (`11:14Z`):** `1407.7156v2` (`2014-11-18T06:26:17Z`) remains latest version.
5. **Citation graph refresh (`11:14Z`):** `CR Alg16` = **`3`**, `OC Alg16` = **`4`**, `S2 Alg16` = **`8`**, `CR IPEC14` = **`2`**, `OC IPEC14` = **`2`** (all unchanged; ALL `8` `Alg16` + ALL `28` `Cai–Cai SIDMA` S2 titles + **`6/6` HTML scans** verified clean in Gate 2!).
6. **Prior Gate 2 Checks (`09:55Z`):** `novelty_grep` `0`, `isitsolved` `0` (`IIS-O-7045` open), GH code search `"1407.7156"` (`5` noise), `"H-free edge deletion" "planar" "kernel"` (`6` DB/RSS), `repo:open-goat/pequalnp-proofs "1407.7156"` (`0`), web `0`.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `gh api search/code` returned secondary `429` (`retry in 71s`) at `11:14Z` (covered by `09:55Z` Gate 2 + `10:26Z` Sweep 300 live `search/issues`).
- Springer-paywalled *Algorithmica* 2016 final PDF (vs. verbatim `arXiv:1407.7156v2`) and non-arXiv items among the `8` + `28` citers were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
