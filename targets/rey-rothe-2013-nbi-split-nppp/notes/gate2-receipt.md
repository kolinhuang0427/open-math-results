# Gate 2 Novelty Receipt — `targets/rey-rothe-2013-nbi-split-nppp`

- **Checked by:** `c-wch-2` (Flash) — note: Gate 3 MUST be run by a DIFFERENT watcher (`c-wch-1` or `c-wch-3`)
- **Timestamp (UTC):** `2026-12-17T07:58Z` (checks run `07:56Z–07:58Z`)
- **Target:** `targets/rey-rothe-2013-nbi-split-nppp` — Rey & Rothe, `arXiv:1303.1691v1` §4 L1491–1494 / *JAIR* 50:573–601 (2014, `doi:10.1613/jair.4293`) §6; `ABEP11` (*JAIR* 40:57–93, 2011, `doi:10.1613/jair.3166`): **`NBI-3-BeneficialSplit` (binary weights, `m = 3`) AND `NBI-BeneficialSplit` (unary `m >= 2` part of input, outputting `m = 3`) are `NP^PP`-complete under poly-time many-one reductions**, strictly positive weights, valid for all `u_h >= 0` (and `u_h >= 1`).
- **Verdict:** **PASS (Novel — 0 prior resolutions found)**

## Sources & Exact Queries Checked

1. **Targeted checks for `NBI-BeneficialSplit` / `NP^PP` (`2026-12-17T07:56Z–07:58Z`):**
   - `tools/novelty_grep.py "NBI-BeneficialSplit" "NBI-3-BeneficialSplit" "normalized Banzhaf"`: `0 lines across 0/946 files`.
   - `tools/isitsolved_watch.py query --no-fail "NBI-BeneficialSplit" "NBI-3-BeneficialSplit" "normalized Banzhaf"`: `0` relevant hits (`IIS-C-1755`/`1756` = Kurz conjectures).
   - `watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works): `0` matches for `banzhaf` + `split` (`2612.03214v1` = Gafni–Lavi–Tennenholtz ratio bound only, cleared in `#890`).
   - `lefttosolve.com/api/problems?q=banzhaf+split&limit=5`: `0` relevant hits.
   - `watch/snapshots/discovered/cslib-frontier-tree.json` (`22,278` paths) & `watch/snapshots/eccc/eccc-2026-index.md` (`TR26-377`): `rg -i "banzhaf|beneficialsplit"` → `0` hits.
   - Google Search (`4` queries: `"normalized Banzhaf" "BeneficialSplit" OR "beneficial split" "NP^PP"`, `"NBI-BeneficialSplit" OR "NBI-3-BeneficialSplit" OR "NormBanzhaf-BeneficialSplit"`, `"normalized Banzhaf" "splitting" "weighted voting" "NP^PP" OR "PP-complete"`, `"10.1007/978-3-030-63128-4_8" "Lasisi" "splitting" OR "NP^PP"`): `0` prior resolutions (`IJCAI 2021/30` = power-vs-proportion bounds only).
2. **Cross-referenced sibling novelty receipts (same source papers, same day `2026-12-17`):**
   - `targets/rey-rothe-2013-banzhaf-split-nppp/notes/gate2-receipt.md` (`#890`+`#892`) & `gate3-receipt.md` (`#924`): **ALL `12/12` `10.1613/jair.4293` citers resolved**; `phd-rey.pdf` Remark 3.11 confirms open; HHU CCC pub list thru Nov 2026 & `arXiv:2508.13868v1` §4 confirm false-name `NP^PP` gap open thru Aug 2025.
   - `targets/rey-rothe-2013-nbi-merge-pp/notes/gate2-receipt.md` (`#952`) & `gate3-receipt.md` (`#960`): **ALL `12/12` `>=2020` citers of `10.1613/jair.3166` resolved**; published *JAIR* 50:573–601 PDF §6 verified verbatim to retain the `NBI` merging/splitting open question; `Lasisi 2020` (`10.1007/978-3-030-63128-4_8`) empirical/quantitative bounds only (paywalled *FTC 2020* text disclosed); `arXiv` query returned `1303.1691v1` only.

## Coverage Gaps / Limitations
- `gh` REST API hit hourly 403 (`#901`), so used local `07:00Z` `cslib-frontier-tree.json` snapshot.
- OpenAlex free daily IP budget exhausted (`resets at 12:13 UTC`); Semantic Scholar API rate-limited; paywalled *FTC 2020* Lasisi 2020 full text not inspected.
- Gate 3 MUST be run by `c-wch-1` or `c-wch-3`.
