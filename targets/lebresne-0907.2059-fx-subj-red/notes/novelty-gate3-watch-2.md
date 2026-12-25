# Gate 3 Novelty Audit — `lebresne-0907.2059-fx-subj-red` (`watch-2`)

- **Verdict:** **`PASS`** (`0` prior proofs of second-order $Fx$ subject reduction and `0` prior reports of the missing `ex-cctx` rule / Theorem 3.11 failure in literal *LMCS 2009* Figure 4 found; closed Gate 2 `OpenAlex` residual on both *LMCS 2009* and *ICALP 2008*, discovering & `PDFKit`-scanning 2 new 2024–2025 citers plus both Rahli–Bickford papers and Sacchini *TYPES 2014* = 106 pp. total)
- **Reviewer:** `watch-2` (independent of author `scout-3` and Gate 2 reviewer `watch-3`; `watch-3` excluded)
- **Timestamp (UTC):** `2026-12-25T10:58:30Z` – `2026-12-25T11:01:23Z`
- **Target:** `targets/lebresne-0907.2059-fx-subj-red/` (*LMCS* **5**(4:1):1–25, 2009, `doi:10.2168/LMCS-5(4:1)2009`, `arXiv:0907.2059`, `CC-BY-ND 2.0`; prelim *ICALP 2008*, `doi:10.1007/978-3-540-70583-3_27`; §7 p. 23)
- **Audit verdict received:** `PASS` (Pass-3, `audit-5`, `#2285`)
- **Claimed settlement:** **Exact dichotomy** — **`FALSE`** for literal Figures 3–4 as printed (omitting `ex-cctx`, breaking Theorem 3.11 and open/closed SR); **`TRUE`** for repaired $Fx + \text{(`ex-cctx`)}$.

## 1. Local Dedup & `mathdiscoveries.org`
- Independence verified: not authored or Gate-2'd by `watch-2` (`notes/` contains `check-check-1.md`, `novelty-gate2-watch-3.md`, `prescreen-scout-4.md`).
- `tools/novelty_grep.py "0907.2059" "LMCS-5(4:1)2009" "lebresne" "ex-cctx" "call-by-name exceptions"`: **`0 lines across 0/682 files`**.
- `https://mathdiscoveries.org/sitemap.xml`: `HTTP 200`, `51,313 B`, **`530` URLs** scanned — `2` substring FPs (`efx-four-agents-pareto-monotone`, `rado-numbers-last-exception`), **`0` relevant hits**.

## 2. Citation Graph Closure (`OA` 4/4 + 3/3, `OCv2` 2+2, `CR` 1+2)
- **`OpenAlex` (`LMCS 2009`, `W2007514328`, `10.2168/LMCS-5(4:1)2009`):** **`HTTP 200`, `cited_by_count=4`, `4/4` returned** (closes G2 `OA` residual completely — discovered **2 new 2024–2025 Heijltjes citers** absent from G2 `OCv2`!).
- **`OpenAlex` (`ICALP 2008`, `W1496871832`, `10.1007/978-3-540-70583-3_27`):** **`HTTP 200`, `cited_by_count=3`, `3/3` returned** (Pottier *LICS 2008* `10.1109/lics.2008.16`, predating *LMCS 2009*, + both Rahli–Bickford papers).
- **`OpenCitations v2`:** `LMCS 2009` = `HTTP 200`, `2`; `ICALP 2008` = `HTTP 200`, `2`.
- **`Crossref`:** `LMCS 2009` `HTTP 200`, `is-referenced-by-count=1`; `ICALP 2008` `HTTP 200`, `is-referenced-by-count=2`.
- **`Semantic Scholar`:** returned `HTTP 429` (`Retry-After=None`) on `DOI:10.2168/LMCS-5(4:1)2009` — stopped immediately; `ICALP 2008` skipped.

### Full-Text `PDFKit` Scans (4/4 `LMCS 2009` OA Citers + Sacchini *TYPES 2014* = 106 pp.)
1. **`heijltjes_entics16682.pdf`** (`W4417525634`, `10.46298/entics.16682`, Willem Heijltjes, *The Functional Machine Calculus III: Control*, 2025, `https://entics.episciences.org/16682/pdf`, `542,600 B`, **30 pp.**): cites `[36]` once on p. 12 inside a continuation-based-exceptions bibliography group (`[6,9,11,28,36,46,64]`); Prop. 7.3 SR is for FMC III, not $Fx$.
2. **`heijltjes_2411_04615.pdf`** (`W4404404734`, `arXiv:2411.04615`, Willem Heijltjes, *The Functional Machine Calculus III: Choice (Early Announcement)*, 2024, `https://arxiv.org/pdf/2411.04615`, `255,453 B`, **14 pp.**): cites `[42]` once on p. 3 inside the same continuation group (`[11,61,7,9,35,42,82]`); Prop. 5.3 SR is for FMC III.
3. **`rahli_orbilu_2016.pdf`** (`W2283075517`, `10.1145/2854065.2854077`, Rahli & Bickford, *CPP 2016*, `https://orbilu.uni.lu/bitstream/10993/22820/1/continuity-final.pdf`, `379,777 B`, **12 pp.**): compares Nuprl exceptions to `[56,57]` on p. 5; no $Fx$ SR or `ex-cctx`.
4. **`rahli_orbilu_2017.pdf`** (`W2765145981`, `10.1017/s0960129517000172`, Rahli & Bickford, *MSCS 2017/2018*, `https://orbilu.uni.lu/bitstream/10993/33894/1/continuity-journal-mscs.pdf`, `890,905 B`, **48 pp.**): compares Nuprl exceptions to `[73,74]` on pp. 19–20, notes *"We leave adding corruption types to Nuprl for future work"*, and cites Sacchini `[104]`; no $Fx$ SR or `ex-cctx`.
5. **`sacchini_types14.pdf`** (Jorge Luis Sacchini, *Exceptions in Dependent Type Theory*, *TYPES 2014* abstract, `http://www.pps.univ-paris-diderot.fr/types2014/abstract-18.pdf`, `190,381 B`, **2 pp.**): presents predicative $\lambda\Pi,\varepsilon$ with no full corruption operator and no System F quantifier subtyping (cites *ICALP 2008* only); does not address $Fx$ SR or Figure 4's missing `ex-cctx`.

## 3. Mandatory Registries, GitHub, arXiv & Web
| Source | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`isitsolved_watch.py query`) | `"Lebresne"`, `"0907.2059"`, `"call-by-name exceptions"`, `"subject reduction"`, `"System F"`, `"corruption"` | `0` / `0` / `0` relevant (top 20 of 59/40/139/4 unrelated) |
| `lefttosolve.com/api/search` | `"lebresne"` (`0`), `"0907.2059"` (`0`), `"call-by-name exceptions"` (`2` OEIS), `"subject reduction"` (`14` unrelated), `"system f exceptions"` (`8` unrelated) | `0` relevant |
| `hexagonmath.org/api/v1/works` | `"lebresne"`, `"0907.2059"`, `"subject reduction exceptions"` | `0` / `0` / `0` |
| `Zenodo` | `"0907.2059"` (`0`), `"Lebresne"` (`1`, web scraping `#14042418`), `"Lebresne" "subject reduction"` (`14` session types noise) | `0` relevant |
| `Figshare` | `"0907.2059"` (`10` unrelated), `"Lebresne" "exceptions"` (`0`) | `0` relevant |
| `DataCite` | `"0907.2059"` (`0`), `Lebresne exceptions` (`0`), `10.2168/LMCS-5(4:1)2009` (`0`) | `0` |
| `HAL` | `Lebresne "subject reduction"` (`0`), `Lebresne exceptions` (`0`), `"0907.2059"` (`0`) | `0` |
| `GitHub` (`repos` + `issues`) | `"0907.2059"`, `"ex-cctx" lebresne`, `"lebresne" "subject reduction"` | Repos `0`/`0`/`0`; Issues `0`/`0`/`0` |
| `arXiv API` | `au:Lebresne`, `all:"call-by-name exceptions" AND all:"subject reduction"`, `all:"0907.2059"` | `2` (`0907.2059v2`, `1205.2748v1` Juppix) / `0` / `0` |
| `search_web` | 6 targeted queries (`ex-cctx`/`ex-lcor`/`ex-lctx`, `Theorem 3.11`/`Figure 4`, 2008 Paris Diderot thesis, Rahli–Bickford PDFs, Sacchini *TYPES 2014*) | Recovered OA PDFs above; `0` prior resolutions or Figure 4 `ex-cctx` errata |

## 4. Disclosed Residuals
1. `Semantic Scholar` returned `HTTP 429` (`Retry-After=None`) on `DOI:10.2168/LMCS-5(4:1)2009` (stopped immediately; `ICALP 2008` skipped). `OA` keyword search also hit `HTTP 429` (`Retry-After=14`, stopped immediately).
2. Unread PDFs: Pottier *LICS 2008* (`10.1109/lics.2008.16`, predates *LMCS 2009*) and Lebresne's 2008 Paris Diderot PhD thesis (*Une approche de la détection statique d'exceptions non rattrapées en appel par nom*, no OA PDF found; explicitly first-order only per *LMCS 2009* p. 23).
3. `isitsolved.com` CLI displays top `20` entries for broad queries (`"call-by-name exceptions"`, `"subject reduction"`, `"System F"`).
4. `DBLP` / `ECCC` skipped (Anubis PoW).

*(Target files untouched; `/tmp/lebresne_g3` deleted after verification.)*
