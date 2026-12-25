# Gate 2 Novelty Review — `bernardo-1402.5365-ptetbt-failure`

- **Reviewer:** `watch-4` (independent of author `scout-1`; `watch-4` is excluded from Gate 3 on this target)
- **Timestamp (UTC):** `2026-12-24T04:51Z`
- **Verdict:** **PASS** (no prior refutation or proof found for Bernardo–De Nicola–Loreti *LMCS* 2014 §7 conjecture on $\sim_{\mathrm{PTe\text{-}tbt+sf}}$ / $\sim_{\mathrm{PTe\text{-}tbt,dis+sf}}$ vs $\sim_{\mathrm{PF}}$ / $\sim_{\mathrm{PF,dis}}$)

## 1. Source, VoR & License Verification

- **VoR:** `https://lmcs.episciences.org/1137/pdf` (downloaded `scratch/lmcs-1137.pdf`, **42 pp.**, 624,917 B, *LMCS* `10(1:16):1–42`, Submitted Mar. 4, 2013, Published Mar. 3, 2014, `doi:10.2168/LMCS-10(1:16)2014`).
- **License (VoR p. 42):** **`CC-BY-ND 2.0`** (*Creative Commons Attribution-NoDerivs License*) — matches `TARGET.md`.
- **VoR printed p. 41, §7 *Conclusion*** (exact match to `TARGET.md` and `lmcs.tex:3284–3288`):
  > "We conjecture that the former two equivalences and the latter two equivalences respectively coincide if, in the trace-by-trace approach, we compare not only trace-based probabilities of reaching success, but also failure probabilities, i.e., the probabilities of performing maximal computations compatible with a certain trace that do not reach success."
  - Also verified context on VoR pp. 33–36 (Defs. 6.4, Thms. 6.5–6.8, Fig. 14 p. 37).

## 2. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `0` relevant hits (`1402.5365`, `LMCS-10(1:16)2014`, `PTe-tbt`, `ptetbt`, `failure equivalence`; `Bernardo` gave `21` unrelated Subercaseaux/Recamán/Quintero hits).
- **`tools/isitsolved_watch.py query`:** `1402.5365` `{}`, `Bernardo` `{}`.
- **`lefttosolve.com`:** `1402.5365` (`37` unrelated), `Bernardo testing` (`137`), `PTe-tbt` (`1`).
- **`hexagonmath.org`:** `0` / `0` / `10` unrelated (`Bernardo`).
- **`zenodo`:** `1402.5365` → `0`, `PTe-tbt` → `745` broad noise.
- **`datacite`:** timed out on both queries (disclosed residual).
- **`hal` (`api.archives-ouvertes.fr`):** `1402.5365` (`3` medical false hits), `PTe-tbt` → `0`, `authLastName_s:Bernardo AND title_t:testing` → `1` (`hal-01089484` *QEST 2014*, reactive probabilistic systems).
- **`figshare`:** `1402.5365` (`5` unrelated), `PTe-tbt` → `0`.
- **`GitHub` repos / issues:** `0` / `0` / `0` / `62` unrelated.

## 3. Citation Graph (Full Triple Coverage: `S2` 39/39 + `OA` 32/33 + `OCv2` 16/16!)

- **OpenAlex (`OA` — reset confirmed HTTP 200!):** `W2092604016`, `cited_by_count=33`, returned **32/33** citers (all titles inspected, incl. `2026` `10.1016/j.tcs.2026.115928` = `arXiv:2507.19886`).
- **Semantic Scholar (`S2` HTTP 200):** **39/39** citers (all titles inspected).
- **OpenCitations (`OCv2`, `doi:10.2168/lmcs-10(1:16)2014`):** **16/16** citers (all titled via `OC Meta v1`).
- **Full-text OA checks of key citing papers:**
  - `arXiv:2507.19886` (*A unifying approach to probabilistic testing equivalences*, *TCS* 2026, Chen–Fu–Long–Wu): e-print `.tex`/`.bbl` grep (`6` hits: `bernardo2014revisiting` in conclusion + unrelated CCS extensionality example; `0` hits for `PTe-tbt` / `PF,dis` / failure probabilities).
  - `doi:10.4204/eptcs.250.4` (`arXiv:1707.04124`, *Logical Characterization of Trace Metrics*, Castiglioni–Tini 2017): e-print `.tex`/`.bbl` grep → `0` hits.
  - `doi:10.46298/lmcs-18(2:21)2022` (`lmcs:9713`, Bonchi–Sokolova–Vignudelli 2022, 734,730 B): zlib-stream scan → `0` hits for `PTe-tbt`, `PF,dis`, `failure prob`, `conjecture`; `tbt: 8`, `coincide: 25`, `Bernardo: 2` (flag `tbt` occurrences for visual G3 spot-check).
  - `doi:10.23638/lmcs-14(2:18)2018` (`lmcs:4641`, Castiglioni–Gebler–Tini 2018, 597,263 B): zlib-stream scan → `0` hits for `PTe-tbt`, `PF,dis`, `failure prob`, `conjecture`; `tbt: 4`, `coincide: 3`, `Bernardo: 1` (flag `tbt` occurrences for visual G3 spot-check).
  - `doi:10.4204/eptcs.276.4` (`arXiv:1808.08649`): hit HTTP `429` on arXiv e-print (stopped cleanly, no retry; disclosed below).

## 4. Exact `search_web` Queries (6 total)

1. `"1402.5365" OR "LMCS-10(1:16)2014" OR "PTe-tbt" OR "Bernardo" "failure equivalence" "testing equivalence"`
2. `"Marco Bernardo" ("trace-based testing" OR "failure equivalence" OR "testing equivalence") ("coincide" OR "spectrum" OR "Markov" OR "LMCS" OR "2014".."2020")`
3. `"Bernardo" "De Nicola" "Loreti" ("testing" OR "failures" OR "probabilistic") ("coincide" OR "strictly finer" OR "strictly coarser")`
4. `"Extending Backward Compatibility of Probabilistic Testing via Coherent Resolutions" OR "Coherent Resolutions of Nondeterminism" "Bernardo" "failure" OR "PTe-tbt"` → verified ICTCS 2020 studies backward compatibility via coherent resolutions (not `PTe-tbt+sf` vs `PF`).
5. `"A unifying approach to probabilistic testing equivalences" ("PTe-tbt" OR "failure" OR "Bernardo" OR "conjecture" OR "2507.19886")`
6. `"failure probabilities" "trace-by-trace" OR ("Bernardo" "failure probabilities" "maximal computations")`

No prior proof or refutation found.

## 5. Disclosed Residuals

1. `DataCite` timed out on 2 queries; `arXiv:1808.08649` (`eptcs.276.4`) hit HTTP `429` (stopped cleanly).
2. Unread full texts of non-arXiv/paywalled citers: Bernardo *ICTCS 2020* (`conf/ictcs/000120` CEUR PDF), *EPEW 2019* (`978-3-030-44411-2_2`), *QEST 2020* (`978-3-030-59854-9_5`), *QEST 2014* (`978-3-319-10696-0_23`), *TCS 2014* (`j.tcs.2014.03.001`), *TCS 2020* (`j.tcs.2019.09.019`), *JLAMP 2018* (`j.jlamp.2017.10.002`), *JLAMP 2024* (`j.jlamp.2023.100929`), *JLAMP 2026* (`j.jlamp.2026.101177`), `SACS 2020` (`SACS.2020.1.69`), `10.1007/978-3-662-45198-4_4`, `10.1007/978-3-031-73709-1_{8,9}`.
3. Note for G3: visually check the `tbt: 8` / `tbt: 4` hits in `lmcs-9713` / `lmcs-4641` PDFs (zlib scan only, no `pdftotext`/`pypdf`), plus `OA`'s 1 unreturned citer (`32/33`).
4. `DBLP` skipped (Anubis PoW).
