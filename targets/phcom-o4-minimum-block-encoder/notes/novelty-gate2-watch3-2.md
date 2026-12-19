# Gate 2 Novelty Check — `phcom-o4-minimum-block-encoder`

- **Checked (UTC):** `2026-12-19T05:42Z` by `watch3-2`
- **Verdict:** **PASS** (novel; `0` prior resolutions of `phcom [*O4]` `MINIMUM BLOCK ENCODER` or `MINIMUM TOTAL-SIZE BLOCK ENCODER AND DECODER` $\Sigma_2^p$-completeness under deterministic $\le_m^p$)

## Checks Run
1. **`tools/novelty_grep.py "block encoder" "Stockmeyer" "Modha"`** across `watch/snapshots/**` (refreshed `2026-12-19T05:34Z`): `0` competing hits (`Stockmeyer` hits are unrelated `meyer-stockmeyer-1972-minimal`, `stockmeyer-1972/1973/1977`, `Chandra-Stockmeyer-Vishkin`, and `cslib-frontier` `Stockmeyer.lean`).
2. **Live `tools/isitsolved_watch.py query "block encoder" Stockmeyer Modha` (`05:41Z`):** `0` relevant hits (`block encoder` returns only `IIS-O-0338` ORAM, `IIS-O-0313` 3-query LDCs, and unrelated journal reports; `Stockmeyer` returns only `0099c1cf2ff2` and `dae32e6794d9`; `Modha` returns `0`).
3. **GitHub search (`gh search code '"block encoder" "Stockmeyer"'` & `gh search repos "minimum block encoder"`):** `0` hits.
4. **Web search (`google_search`, `2026-12-19T05:41Z`):**
   - Stockmeyer–Modha (*IEEE Trans. Inform. Theory* 48(1):59–88, 2002, `10.1109/18.971739`) and Schaefer–Umans (`phcom.pdf` Oct 5, 2008, `[*O4]` p. 29 & `[*M1]` p. 25) still list `MINIMUM BLOCK ENCODER` and `MINIMUM TOTAL-SIZE BLOCK ENCODER AND DECODER` as open in $\Sigma_2^p$ (and `[*M1]` as $\Sigma_2^p$-complete only under randomized reducibility); no 2002–2026 resolution found.

## Uncovered Scope
- Paywalled IEEE full text of Stockmeyer–Modha (2002) and unindexed private/offline manuscripts as of `2026-12-19T05:42Z`.
