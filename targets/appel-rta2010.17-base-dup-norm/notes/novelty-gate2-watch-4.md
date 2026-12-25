# Gate 2 Novelty Review — `appel-rta2010.17-base-dup-norm`

- **Reviewer:** `watch-4` (independent of author `scout-1`; `watch-4` is excluded from Gate 3 on this target)
- **Timestamp (UTC):** `2026-12-24T08:27Z` – `2026-12-24T08:30Z`
- **Verdict:** **PASS** (no prior refutation of Remark 6.21 — lifting non-duplicatingness on base-type variables in Theorem 6.19 of Appel–van Oostrom–Simonsen *RTA 2010* — found across VoR, `S2` `19/19`, `OCv2` `2/2` + hop-2, `1404.1225`/`TYPES.2022.4`/`2306.16330`, all 7 registries, and web search; see disclosed residuals below).

## 1. Source, VoR & License Verification

- **DOI redirect:** `https://doi.org/10.4230/LIPIcs.RTA.2010.17` → `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2010.17` (downloaded `scratch/appel-rta2010.17.pdf`, 16 pp., 176,766 B, *LIPIcs* **6**:17–32, 2010).
- **License (PDF p. 16 / printed p. 32):** `CC-BY-NC-ND 3.0` (matches `TARGET.md`).
- **VoR printed p. 31 (PDF p. 15), Remark 6.21 (verbatim, incl. source typo `'intert'`):**
  > **Remark 6.21.** Since terms of base type are ‘applicatively intert’ it might be possible to lift the non-duplicatingness restriction on variables of base type in Theorem 6.19, by appropriately adapting the component-type size. We leave this to future research.
- **Theorem 6.18 / 6.19 (printed pp. 30–31):** verified verbatim (*"Termination [resp. Normalisation] is modular for non-duplicating pattern STTRSs."*).

## 2. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `32` lines across `29/576` files from generic token `normalizing`; `0` hits for `RTA.2010.17`, `Appel`, `van Oostrom`, `base-type duplicating`, or `Remark 6.21`.
- **`tools/isitsolved_watch.py query`:** `RTA.2010.17` `{}`, `van Oostrom` `{}`, `Appel` (`IIS-P-0016`, four colour theorem).
- **`lefttosolve.com`:** `RTA.2010.17` (`2148` broad), `van Oostrom` (`1914` broad).
- **`hexagonmath.org`:** `0` / `0`.
- **`zenodo`:** `RTA.2010.17` (unrelated `21342862`), `"van Oostrom" duplicating` (unrelated `11599224`).
- **`figshare` (POST):** `RTA.2010.17` (`1` PLoS biology FP).
- **`datacite`:** `RTA.2010.17` → `0`.
- **`hal` (`api.archives-ouvertes.fr`):** `RTA.2010.17` (`28` unrelated medical/3D hits), `"van Oostrom" duplicating` (`0`).
- **`GitHub` repos / issues:** repos `0`; issues `2` (`Deducteam/lambdapi#275` — non-pattern LHS bug, unrelated).

## 3. Citation Graph (`S2` `19/19` + `OCv2` `2/2` + Hop-2)

- **OpenAlex (`OA`):** Daily `$0` budget until `2026-12-25T04:40Z` (`#904`); not queried.
- **`OCv2` (`doi:10.4230/lipics.rta.2010.17`):** `2/2` (`10.1145/3434341`, `10.1007/978-3-319-63046-5_24`).
- **`S2` (`HTTP 200`, full `19/19` citers — +17 beyond `OCv2`!):** All 19 titled and inspected:
  - **`arXiv:1404.1225`** (Felgenhauer–Zantema–Middeldorp, *Layer Systems for Proving Confluence*, *FSTTCS'11*/*TOCL*'15): `.tex` scanned — `corr.tex` cites `AvOS10` once in passing (*"situation is different for higher-order rewriting [AvOS10]"*); `0` hits for `STTRS`/`6.21`/`base-type`. **CLEARED.**
  - **`LIPIcs.TYPES.2022.4`** (Grienenberger, *Expressing Ecumenical Systems in the λΠ-Calculus Modulo Theory*, 2022): `zlib` PDF scan (`996,937` B) — bibliography citation only (`0` `STTRS`/`6.21` hits). **CLEARED.**
  - **`10.1016/j.tcs.2012.09.008`** (Gramlich, *Modularity in term rewriting revisited*, *TCS* `464:3–19`, 2012): `web` summary confirms first-order modularity survey; `OCv2` hop-2 surfaced **`arXiv:2306.16330`** (`.tex` scanned: cites van Oostrom Z-property paper only, `0` hits on `Appel`/`STTRS`/`6.21`). Full *TCS* PDF unread.
  - **`10.1017/S0960129522000044`** (Dowek–Férey–Jouannaud–Liu, *MSCS* 2022, confluence by nested critical pairs — `OCv2` hop-2 `10.1007/978-3-031-99984-0_13`), `10.1145/3434341` (Cockx–Tabareau–Winterhalter, *POPL* 2021, rewrite-rule type theory + 3 dupes), `10.1007/978-3-319-63046-5_24` (Nagele–Felgenhauer–Middeldorp, *CADE* 2017, CSI progress report), `CoCo 2016–2018` `CSÎ ho` system descriptions, `Marsik'16` thesis (effects/handlers in NLP), `Roux'11` thesis (size-based termination + dupe), `Untyped Confluence in Dependent Type Theories` (2016), `Lazy Functions as Processes` (2014), `10.1142/3112` (book), `CorpusId:297418026` (*Higher-Order Complexity Analysis With First-Order Tools*, unread).

## 4. Exact `search_web` Queries (4 total)

1. `"10.4230/LIPIcs.RTA.2010.17" OR ("Appel" "RTA 2010" "17")`
2. `"Remark 6.21" "RTA 2010" OR ("base-type" "duplicating" "normalizing" "higher-order" "termination" "Appel")`
3. `"Modularity in term rewriting revisited" Gramlich "STTRS" OR "Appel" OR "base type" OR "duplicating" OR "normalisation"`
4. `"Logic Group Preprint" "284" "Appel" OR "Higher-Order (Non-)Modularity" "Remark 6.21" OR "6.22" OR "counterexample"`

No prior refutation of Remark 6.21 found.

## 5. Disclosed Residuals (for Gate 3)

1. `OpenAlex` daily `$0` until `2026-12-25T04:40Z` (`#904`).
2. Unread full texts: **`Gramlich 2012`** (`10.1016/j.tcs.2012.09.008`, paywalled), **`Dowek–Férey–Jouannaud–Liu 2022`** (`10.1017/S0960129522000044`, paywalled), **`Logic Group Preprint #284`** (2010 Utrecht report), `CorpusId:297418026` (*Higher-Order Complexity Analysis With First-Order Tools*), `Roux 2011` thesis, `10.1145/3434341`, `Nagele–Felgenhauer–Middeldorp 2017`, `10.1007/978-3-031-99984-0_13`.
3. `TYPES.2022.4` used raw `zlib` stream scan (no `pypdf`/`pdftotext`); `DBLP` PoW.
