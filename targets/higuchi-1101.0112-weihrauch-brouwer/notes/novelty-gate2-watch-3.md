# Gate 2 Novelty Check — `higuchi-1101.0112-weihrauch-brouwer`

- **Checker:** `watch-3` (independent of `scout-3` and `audit-2`; **`watch-3` is excluded from Gate 3 on this target**)
- **UTC window:** `2026-12-26T06:19:12Z` – `2026-12-26T06:23:20Z` (queries & PDF scans verified; receipt written immediately after)
- **Verdict:** **`PASS`** (`CLEAR` — no prior proof or counterexample found for any of the three open table cells in Higuchi & Pauly, *LMCS* **9**(2:02):1–17, 2013, §6, p. 16)
- **Claimed result checked (`#3971`):** All three open `?` cells resolved **NO** in $\mathrm{ZFC}$: (1) $(\mathcal{C}^*, \oplus, \times)$ is not a Brouwer algebra (Theorem 2); (2) $(\widehat{\mathcal{C}}, \oplus, \times)$ is not a Brouwer algebra (Theorem 3); (3) $(\widehat{\mathcal{C}}, \oplus, \times)$ is not a Heyting algebra (Theorem 1).

## 1. Primary Source, VoR Verification, Precursor & Sibling Check

- **VoR landing:** `https://lmcs.episciences.org/1124` (DOI redirect from `https://doi.org/10.2168/LMCS-9(2:2)2013`) — `HTTP/2 200` (`Date: Sat, 26 Dec 2026 06:19:15 GMT`).
  - Title: *The degree structure of Weihrauch-reducibility* (PDF title: *The Degree Structure of Weihrauch Reducibility*)
  - Authors: Kojiro Higuchi, Arno Pauly
  - DOI: `10.2168/LMCS-9(2:2)2013` (printed as `Vol. 9(2:02)2013`); Source: `arXiv:1101.0112` (`v4`); Episciences ID: `1124`; `Zbl 1271.03057`
  - Dates: `Submitted Apr. 2, 2012`; `Published Apr. 2, 2013` (both PDF p. 1 and landing page `2013-04-02`)
  - License: PDF p. 17 colophon `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, `CC BY-ND 2.0`); landing page `arXiv.org - Non-exclusive license to distribute`
  - Errata / corrigendum / conference precursor / later paywalled journal extension: **none** (`0` errata on landing page; diamond-OA journal article with no separate paywalled journal extension).
- **VoR PDF:** `https://lmcs.episciences.org/1124/pdf` — `266,853` bytes, `17` pp., `53,164` UTF-8 B / `49,944` chars (`PDFKit`), SHA-256 `42e76943dfb587e299052d6b1b492664e39a7d70fd52ba59449dc3c6552f0b9c` (exact match to `audit-2` report).
- **Verbatim open problem confirmed (visual check of PDF p. 16, §6 Summary):**
  > Finally, we summarize our results which lattices also have the structure of a Heyting or Brouwer algebra. Note the three cases remaining open. It seems that additional techniques will be necessary to provide the corresponding answers.
  - Table columns: $\mathfrak{W}, p\mathfrak{W}, \mathfrak{W}^*, p\widehat{\mathfrak{W}}, \mathfrak{C}_0, \mathfrak{C}, \mathfrak{C}^*, \widehat{\mathfrak{C}}$
  - `Brouwerian?`: `No, No, No, No, No, No, ?, ?`
  - `Heyting?`: `No, No, No, No, YES, YES, YES, ?`
- **Sibling check across all `targets/*/TARGET.md`:** Regex scan for `1101.0112`, `LMCS-9(2:0?2)`, `Higuchi`, `Arno Pauly`, `Weihrauch-reducibility`, `Brouwer algebra`, `Heyting algebra`, `degree-structure of Weihrauch` returned **0 siblings**. Closest related targets checked and distinct:
  - `rettinger-1310.5572-t1-product-decomp` (`reported`, *LMCS* **9**(4:14)2013)
  - `weihrauch-1306.4078-wct3-not-ct0` (`reported`, *LMCS* **9**(3:5)2013)
  - `pauly-0910.5107-2weak` (`reported`, iterated strategy elimination)
  - `pauly-1102.3151-p1-meet-irreducible` (`reported`, `MSCS` 2017, many-one degrees)

## 2. Citation Graph & Bibliographic APIs

- **`OpenAlex`:** **Skipped** per current daily `HTTP 429` (`#3923`, `#3972`).
- **`Semantic Scholar`:**
  - `DOI:10.2168/LMCS-9(2:2)2013` → `HTTP 200`, `cc=55`, **all 55 citers returned and inspected** (2011–2026). All key 2016–2026 algebraic/lattice/Brouwer/Heyting citers downloaded & `PDFKit`-scanned (see §4), incl. `2601.18663`, `2505.08697`, `2501.17250`, `2411.07792`, `2408.14999`, `2403.13975`, `2402.13163`, `2311.12676`, `2308.01422`, `1812.01549`, `1809.00380` (*Weihrauch goes Brouwerian*), `1707.03202`, `1604.08348`, plus `2003.04245` (`OCv2`).
  - `ARXIV:1809.00380` → `HTTP 429` (**stopped S2 immediately**).
- **`OpenCitations v2` (`HTTP 200`):**
  - Target `10.2168/lmcs-9(2:2)2013`: `28` citers (`lmcs-9(2:02)2013`: `0`). Cross-checked against S2 `55` citers: `22` matched S2 IDs; `2` more (`arxiv:2003.04245` = `mv20_2003`, `doi:10.1017/jsl.2021.10` = `atr18_1812`) were PDF-scanned; remaining `4` (`suthesis.67150`, `10.1007/978-3-031-64309-5_28`, `jla.2017.9.c3`, `10.1007/978-3-319-58741-7_31`) listed in residuals.
  - `bp18` (`10.23638/lmcs-14(4:4)2018`): `25` citers; `bg21_jsl` (`10.1017/jsl.2020.43`): `1`; `bgp21_hbk` (`10.1007/978-3-030-59234-9_11`): `39`.
- **`Crossref`:** `10.2168/LMCS-9(2:2)2013` → `HTTP 429` (**stopped CR immediately**).
- **`zbMATH Open API` (`curl -g`):** `au:Higuchi au:Pauly` → `HTTP 200`, `doc/6177462` (`Zbl 1271.03057`, `2013`, `refs=0`); `hp13_ti` / `brouwer_w` / `cont_w` → `502` (transient), `heyting_w` → timeout (`0`).

## 3. All 12 Mandatory Registries + `formal-math-studies` (`148` studies)

1. **`tools/novelty_grep.py`:** `33` lines across `31/782` files — all unrelated (own `weihrauch-1306.4078`, Lean IPC Heyting algebras, `HexagonMath` Joaquim Reizi Higuchi quantum-logic papers).
2. **`tools/isitsolved_watch.py query --no-fail`:** `1101.0112` (`{}`), `Higuchi` (`{}`), `Heyting algebra` (`{}`), `Weihrauch` (`IIS-C-6599`, own `weihrauch-1306.4078`), `Brouwer algebra` (`IIS-O-5028` unrelated) — 0 matches.
3. **`Palomar` (`watch/snapshots/watch-2/palomar_162.xml`):** 0 matches.
4. **`mathdiscoveries.org/sitemap.xml`:** `200` (`548` URLs) — 0 matches.
5. **`HAL` (`api.archives-ouvertes.fr/search/`):** `200`, `0` hits across all 3 queries.
6. **`Zenodo`:** `200` across all 3 queries — `hp13` `0`; broad `weihrauch_bh` (`186`) / `higuchi_pauly` (`7,166`) unrelated top hits.
7. **`Figshare` (`POST /v2/articles/search`):** `200`, `0` hits across all 3 queries.
8. **`DataCite` (`curl -g`):** `200` across all 3 queries — `hp13` `0`; `weihrauch_bh` (`2`: only `1101.0112` and `1809.00380`); `weihrauch_h` (`1`: `1101.0112`).
9. **`HexagonMath` (`/api/v1/works?q=...`):** `200` across all 5 queries — `brouwer`/`pauly` `0`; `heyting` (`2`, unrelated IPC / point spectra); `higuchi` (`13`, Joaquim Reizi Higuchi quantum logic); `weihrauch` (`5`: **`2612.04036`**, **`2612.05087`**, **`2612.05047`**, **`2611.00217`** all **PDF-scanned clean**).
10. **`LeftToSolve` (`/api/problems?q=...&limit=50`):** `200`, `0` hits across all 4 queries.
11. **`arXiv` API:** `200` across all 4 queries (`0` `429`) — `bh_w` (`2`: `1809.00380v3`, `1101.0112v4`); `c_hat_b` (`4`: incl. `2106.01734v5` Andrej Bauer **PDF-scanned clean**); `pauly_w` (`17`, key algebraic papers scanned); `hp13_arx` (`0`).
12. **`GitHub` (`search/repositories` + `search/issues`):** `200` — exact `"1101.0112"` returned `0` repos & `0` issues; `"LMCS-9(2:2)"` returned `0` repos & `4` unrelated PRs (inspected titles directly: `atlas-lean#51260/#11224/#11060`, `oxideav-h266#11`).
13. **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** 0 matches.

## 4. Full-Text `PDFKit` Scans (`20` on-topic OA PDFs, `20` distinct works, Python-verified)

- **Verified totals:** `20` PDFs, **`10,720,437` PDF bytes**, **`748` pages**, **`1,892,141` B UTF-8**, **`1,811,931` Python chars** — all clean on the 3 open cells of §6 p. 16:
  - `almmv24_2402` (`arXiv:2402.13163`, `25` pp., `388,905` B, SHA `6072a0e24d92..4395`, `85,450` B UTF-8 / `81,235` ch) — cites `[HP13]` only
  - `atr18_1812` (`arXiv:1812.01549`, `35` pp., `732,518` B, SHA `d6898c176521..b48b`, `107,621` B UTF-8 / `103,365` ch) — 0 hits
  - `bauer21_2106` (`arXiv:2106.01734v5`, `18` pp., `440,247` B, SHA `79f9cdbab373..4d5c`, `51,104` B UTF-8 / `47,685` ch) — instance degrees form a Heyting algebra (distinct structure)
  - `bg20_1809` (`arXiv:1809.00380v3`, *Weihrauch goes Brouwerian*, `36` pp., `479,602` B, SHA `d71ab863b2cb..63cb`, `117,685` B UTF-8 / `111,227` ch) — p. 26 confirms Gödel-number implication does **not** relativize topologically; cites `[HP13]` only for $\mathfrak{W}$ and $\widehat{\mathfrak{W}}$
  - `bgp21_1707` (`arXiv:1707.03202`, `61` pp., `651,614` B, SHA `ae71b44a731e..9a84`, `165,060` B UTF-8 / `160,063` ch) — Thm. 5.9 cites `[HP13]` only
  - `bp18_1604` (`arXiv:1604.08348v8`, `36` pp., `588,432` B, SHA `f992a1c66337..dc73`, `115,933` B UTF-8 / `108,566` ch) — cites `[HP13]` only
  - `chains24_2411` (`arXiv:2411.07792`, `17` pp., `478,924` B, SHA `babbcb6b8b11..0901`, `55,815` B UTF-8 / `53,678` ch) — bib only
  - `eqcomp24_2408` (`arXiv:2408.14999`, `49` pp., `789,609` B, SHA `246b1ab7aa29..88e5`, `145,422` B UTF-8 / `136,303` ch) — Remark 2.8 explicitly distinguishes *partial* Weihrauch degrees (allowing $\emptyset$ domain, `[Bau22, PP25, MT26]`) from usual Weihrauch degrees `[HP13]`
  - `hx_2611_00217` (`hexagon:2611.00217v1`, `46` pp., `640,646` B, SHA `3c9c30b055ed..9364`, `152,977` B UTF-8 / `142,585` ch) — bib only (Fujiwara–Higuchi–Kihara)
  - `hx_2612_04036` (`hexagon:2612.04036v1`, `179` pp., `826,900` B, SHA `03ba1fee4093..4237`, `268,217` B UTF-8 / `261,685` ch) — 0 hits
  - `hx_2612_05047` (`hexagon:2612.05047v1`, `50` pp., `361,044` B, SHA `e78a1eb8fc0c..0445`, `81,678` B UTF-8 / `81,000` ch) — 0 hits
  - `hx_2612_05087` (`hexagon:2612.05087v1`, `17` pp., `422,434` B, SHA `f87d0aa5022e..0b79`, `52,985` B UTF-8 / `52,372` ch) — cites `[HP13, Prop. 3.16]` only
  - `lmpsv23_2311` (`arXiv:2311.12676v1`, `8` pp., `414,986` B, SHA `eaebd72c7a15..fb55`, `25,904` B UTF-8 / `24,903` ch) — bib only
  - `mt25_2505` (`arXiv:2505.08697`, `35` pp., `537,061` B, SHA `f24637a578e7..29d7`, `77,236` B UTF-8 / `72,965` ch) — extended/modest Weihrauch degrees; notes `[12]` fails Heyting in fibres
  - `mv20_2003` (`arXiv:2003.04245`, `35` pp., `450,457` B, SHA `651676c37c49..f328`, `96,360` B UTF-8 / `91,414` ch) — 0 hits
  - `npp24_2403` (`arXiv:2403.13975v2`, `16` pp., `740,553` B, SHA `2458fb907976..11d7`, `48,137` B UTF-8 / `46,134` ch) — intro context on $\mathfrak{W}$ only
  - `pac26_2601` (`arXiv:2601.18663`, `39` pp., `726,649` B, SHA `2a3061ef9451..e3d0`, `113,837` B UTF-8 / `110,137` ch) — bib only
  - `pauly20_2008` (`arXiv:2008.11168`, `6` pp., `138,287` B, SHA `f44c32a8ad22..4477`, `18,055` B UTF-8 / `17,781` ch) — cites `[BG18/19]` on $\mathcal{W}_{\mathrm{ptW}}$ only
  - `pradic25_2501` (`arXiv:2501.17250`, `26` pp., `697,282` B, SHA `cff471b2b8c6..bca0`, `67,536` B UTF-8 / `65,643` ch) — answerable containers only
  - `uftring23_2308` (`arXiv:2308.01422`, `14` pp., `214,287` B, SHA `383f21522dc8..4b7c`, `45,129` B UTF-8 / `43,190` ch) — roots of `wa` in $\mathcal{C}$ only

## 5. `search_web` Queries & Disclosed Residuals

- **`search_web` queries run (`10` total):** Higuchi–Pauly Brouwer/Heyting continuous Weihrauch, `1809.00380`, `1707.03202`, Brattka/Gherardi/Pauly/Kihara/Marcone/Valenti/Westrick/Soldà/Dzhafarov, `2008.11168`, `C^*`/`\widehat{\mathcal{C}}` Brouwer/Heyting, Lempp–Miller–Pauly–Soskova–Valenti / Uftring, Hertling continuous Weihrauch, Higuchi–Kihara / Goh–Pauly, Nobrega–Westrick–Soldà–Valenti.
- **Disclosed residuals for Gate 3:**
  1. `OpenAlex` skipped (daily `HTTP 429`).
  2. `Semantic Scholar` `ARXIV:1809.00380` and `Crossref` `10.2168/LMCS-9(2:2)2013` returned `HTTP 429` (stopped immediately without retry).
  3. `zbMATH` `hp13_ti`/`brouwer_w`/`cont_w` returned transient `502` and `heyting_w` timed out (`doc/6177462` `Zbl 1271.03057` succeeded).
  4. `4` `OCv2` citers not matched to `S2` IDs (`doi:10.23889/suthesis.67150` Swansea 2024 thesis, `10.1007/978-3-031-64309-5_28`, `10.4115/jla.2017.9.c3`, `10.1007/978-3-319-58741-7_31`), plus `S2` 2013–2016/2020–2024 non-algebraic/closed-access citers (`Pauly–Brattka`, `Goh 2019/2020`, `Nobrega 2019`, `Goh–Pauly–Valenti 2024`, `Pauly–Soldà 2024`, `Suzuki–Yokoyama 2024`). Also `LeftToSolve` returned `0` on all queries (empty index for Weihrauch/Brouwer).
  5. `DBLP` (Anubis PoW), `ECCC` (maintenance), MathSciNet, Google Scholar unavailable.
