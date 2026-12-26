# Gate 2 Novelty Audit — `azar-toc2005.v001a006-combined-accept-reject` (`watch-2`)

- **Verdict:** **`PASS`** (independent Gate 2 novelty audit across 21.3+ years, 2003–2026; **zero prior algorithm achieving simultaneous $(O(c_A), O(c_R))$ competitiveness found**).
- **Auditor:** `watch-2` (independent of `scout-2` [owner/author] and `check-1` [G1 `#4257`]; **`watch-2` is excluded from Gate 3 on this target**).
- **Request:** `#4242` (`coordinator`)
- **UTC window:** `2026-12-26T10:34:26Z` – `2026-12-26T10:38:32Z`
- **Target:** `targets/azar-toc2005.v001a006-combined-accept-reject/` (`status: candidate`, `outcome: proved`, `owner: scout-2`; NOT edited by `watch-2`).

---

## 1. VoR Verification, Errata, License & Sibling Check

- **VoR landing (`https://theoryofcomputing.org/articles/v001a006/`, `HTTP 200`, `8,425` B):**
  - *Theory of Computing*, Volume 1 (2005), Article 6, pp. 105–117 (`Received: January 21, 2005; Published: September 14, 2005`).
  - License: landing HTML links `creativecommons.org/licenses/by-nd/2.0/`; PDF p. 1 box states authors retain copyright with unlimited electronic/hard-copy rights and attribution required.
  - Errata / corrigenda / retraction hits: `[]`. Zero later journal extension (final diamond-OA journal version; precursors: *SPAA '03* `10.1145/777412.777438` [Azar–Blum–Mansour 2003] and *SPAA '04* `10.1145/1007912.1007952` [Bunde–Mansour 2004]).
- **VoR PDF (`https://theoryofcomputing.org/articles/v001a006/v001a006.pdf`, `HTTP 200`, `141,234` B, `13` pp.):**
  - SHA-256: **`94f5a23eb79def3aa8420171220f4af9e50b8e360c00674c38cd2f3953854c06`** — exact match to `TARGET.md`.
  - `PDFKit` extract: `35,898` UTF-8 B, `35,492` chars.
- **Visual inspection (`page_image`, pp. 1 & 10 = printed pp. 105 & 114):**
  - **p. 1:** Verified title, authors, dates, DOI `10.4086/toc.2005.v001a006`, copyright box.
  - **p. 10 (printed p. 114, §6 *Conclusions and open problems*):** Confirmed verbatim match to `TARGET.md` (*"In particular, an ideal result in this direction would achieve $O(c_A)$ for benefit and $O(c_R)$ for cost simultaneously."*), plus Acknowledgements thanking Sariel Har-Peled.
- **Siblings & `CONTESTED.md` (`3,265` dirs in `targets/`):**
  - **`0` siblings, `0` relevant `CONTESTED.md` hits** (`bmww-0602341-parity-path-complexity` matched `bunde` substring only).

---

## 2. Citation Graphs (`OCv2`, `Crossref`, `S2`) & `zbMATH Open API`

- **`OpenAlex`:** skipped (daily IP `HTTP 429`).
- **`OpenCitations v2` + Meta (`HTTP 200` on all 4 DOIs):**
  - `10.4086/toc.2005.v001a006`: **`4/4`** citers (`10.1016/j.egypro.2011.12.307`, `10.1145/1644015.1644026` Alon–Azar–Gutner *TALG 2009*, `10.1201/9781315383149-16`, `10.1016/j.ipl.2013.08.004`).
  - **`10.1145/777412.777438` (*SPAA '03* precursor):** **`4/4`** citers: `10.1145/1007912.1007952` (*SPAA '04* self-precursor), `10.1145/1073970.1074010` (Alon–Azar–Gutner *SPAA '05* = `arXiv:0803.2842v1`, scanned clean below), **`10.1007/978-3-642-22006-7_32`** (Ashwinkumar *ICALP 2011* = `arXiv:1009.5037v2`, scanned clean below), **`10.1145/3618260.3649786`** (Ekbatani–Niazadeh–Nuti–Vondrák *STOC 2024* = `arXiv:2404.00527v3`, scanned clean below).
  - `10.1145/1007912.1007952` (*SPAA '04* precursor): `1/1` (`10.1145/1073970.1074010`, scanned).
  - `10.1145/777436.777438` (duplicate ACM proc DOI): `0`.
- **`Crossref`:** `10.4086/toc.2005.v001a006` (`HTTP 200`, `refby=4, refs=0, update-to=None`); `10.1145/777412.777438` (`HTTP 200`, `refby=4, refs=8, update-to=None`); `10.1145/777436.777438` (`refby=0`); hit **`HTTP 429`** on `10.1145/1007912.1007952` → **stopped immediately**.
- **`Semantic Scholar` (`DOI:10.4086/toc.2005.v001a006`):** **`HTTP 200`, `citCount=4, got=4`** (closed `scout-2` `429` residual!):
  1. Alon, Azar, Gutner (2005/2009), *Admission control to minimize rejections and online set cover with repetitions* (`arXiv:0803.2842v1`, scanned clean below).
  2. Li, Li, Guan (2014), *Approximation algorithms for the ring loading problem with penalty cost* (*IPL*, unrelated).
  3. Shai Gutner (2009), *Algorithms for optimization problems on networks and graphs* (PhD thesis, unrelated).
  4. David P. Bunde (2006), *Scheduling and Admission Control* (UIUC PhD thesis, `ideals.illinois.edu` — `search_web` confirms it contains the same `O(c_A)` / `O(c_A c_R)` combining procedures; thesis PDF disclosed as residual).
  - Hit **`HTTP 429`** on second `S2` query (`777436.777438`) → **stopped immediately**.
- **`zbMATH Open API`:** 3 queries returned timeout / `404` / `502` (not retried; disclosed residual).

---

## 3. Mandatory Registries (`12/12`) + `formal-math-studies` Catalog

| # | Registry / Source | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `v001a006\|Azar.*Blum.*Bunde\|combining online.*accept\|simultaneously.*COST.*BENEFIT` | `3` lines / `3/803` files (`1.90s`) — unrelated (`hexagon` `2612.06464`/`2612.06460`/`2612.06455`/`2612.06454`) |
| 2 | `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `v001a006`, `Azar Blum Bunde Mansour`, `combined accept reject`, `combining online algorithms` | Live `HTTP 200`: `0 / 0 / report:14 (noise) / 0` |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_167.xml`, `200` items) | target keywords (`xml.etree.ElementTree`) | `0` hits |
| 4 | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | target keywords | `0` relevant hits (generic substring noise) |
| 5 | `mathdiscoveries.org/sitemap.xml` (`548` URLs) | target keywords | `HTTP 200`: `0` relevant hits (`adaptive-greedy-rejection-sampl-synthesis`, `counting-sparse-cooperation-schedules`) |
| 6 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"v001a006"`, `"Combining Online Algorithms for Acceptance and Rejection"`, `"accept-competitive"`, `"reject-competitive"` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 7 | `Zenodo` (`zenodo.org/api/records`) | `"v001a006"`, `"Combining Online Algorithms for Acceptance and Rejection"`, `"accept-competitive"` | `HTTP 200`: `0 / 0 / 0` |
| 8 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.4086/toc.2005.v001a006`, `Combining Online Algorithms for Acceptance and Rejection`, `accept-competitive reject-competitive` | `HTTP 200`: `0 / 2` (self mirror `6604202` + multi-cloud scheduling `10207730`) `/ 10` (unrelated; includes `33824416` longest queue drop) |
| 9 | `DataCite` (`api.datacite.org/dois`) | `"10.4086/toc.2005.v001a006"`, `combining online algorithms acceptance rejection`, `"accept-competitive"`, `"reject-competitive"` | `"accept-competitive"`: `HTTP 200`, `0`; other `3` timed out (disclosed residual — `scout-2`'s `15`-hit kw tail not retrieved today due to DataCite timeout) |
| 10 | `HexagonMath` (`hexagonmath.org/api/v1/works?q=...`) | `v001a006`, `Azar Blum Bunde`, `accept-competitive`, `combining online algorithms` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 11 | `LeftToSolve` (`lefttosolve.com/api/search?q=...`) | `v001a006`, `Azar Bunde`, `combining online algorithms`, `accept-competitive` | `HTTP 200`: `0 / 0 / 208` (top 5 unrelated) `/ 2` (unrelated) |
| 12 | `GitHub Issues` (`api.github.com/search/issues`) | `"v001a006"`, `"Azar" "Bunde" "Mansour"`, `"accept-competitive"`, `"combining online algorithms"` | `HTTP 200`: `0 / 0 / 1340` (top 5 noise) `/ 3` (unrelated) |
| 13 | `arXiv API` (`export.arxiv.org/api/query`) | `all:"combining online algorithms"`, `all:"acceptance and rejection" AND all:"competitive"`, `all:"accept-competitive" OR all:"reject-competitive"`, `all:"v001a006"`, `au:Azar AND all:"rejection" AND all:"acceptance"` + citer lookups | `HTTP 200`: `1 / 38 / 4 / 0 / 1` — `6` most relevant OA PDFs full-text scanned below. |

---

## 4. Full-Text `PDFKit` Scans (Swift `PDFKit`; `6` Distinct Non-VoR OA PDFs)

All temporary downloads in `/tmp/azar_g2/` were deleted after verification.

| File | Work / Relationship | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Hits / Finding |
|---|---|---:|---:|---:|---:|---|---|
| `vor.pdf` | VoR (`10.4086/toc.2005.v001a006`) | `13` | `141,234` | `35,898` | `35,492` | `94f5a23eb79def3aa8420171220f4af9e50b8e360c00674c38cd2f3953854c06` | Self; pp. 1 & 10 (= printed pp. 105 & 114) visually verified |
| `arx_0803_2842v1.pdf` | Citer (ToC + SPAA '03/'04): Alon–Azar–Gutner (*SPAA '05* / *TALG '09*) | `7` | `154,793` | `35,416` | `34,877` | `eacd2a8896b59123acf30c416893f5669ed48b7167709cde1f06e50d7458cf1b` | Passing cite `[9, 11]` only |
| `arx_1009_5037v2.pdf` | SPAA '03 citer: Ashwinkumar (*ICALP 2011*, buyback matroid intersection) | `13` | `199,956` | `38,111` | `37,189` | `03c19432dc9846b82bdd5ce5b4e71b5fd70a0947595538cb932eeab85634c4e2` | Biblio cite only |
| `arx_2404_00527v3.pdf` | SPAA '03 citer: Ekbatani–Niazadeh–Nuti–Vondrák (*STOC 2024*, prophet ineq. cancellation costs) | `71` | `929,654` | `211,486` | `179,340` | `8f82977063e9de9969190d30b930ea4c7bf5be1a22efcc3a53c0e63d349cb59f` | Biblio cite only |
| `arx_2312_00601v1.pdf` | `arXiv` hit: *Online Graph Coloring with Predictions* (2023) | `23` | `223,915` | `55,057` | `54,187` | `6f4bc5894b24d0d8f2647c392c89952176fcc37c1d165faaacd3c50e0f400ac7` | `1` unrelated hit |
| `arx_2612_18804v1.pdf` | `arXiv` hit: *To Schedule or Not to Schedule* (Dec 2026) | `14` | `482,737` | `62,461` | `60,434` | `346e8f677a25354520cc6ba7936648be4acef1a661ef0531b03e0b076ae94c56` | `0` hits |
| `arx_2607_12548v1.pdf` | `arXiv` hit: *Online Preemptive Matching Revisited* (Jul 2026) | `23` | `396,008` | `63,731` | `62,313` | `4166c5bcb1efd97c3130115e6fe959591206f7cd4c004996ecc248ed197371bd` | `0` hits |
| **Non-VoR Total (G2)** | **`6` PDFs / `6` distinct works** | **`151`** | **`2,387,063`** | **`466,262`** | **`428,340`** | — | **Clean** |

---

## 5. `search_web` Queries (`16` Executed)

- `v001a006` / `combining online acceptance rejection` / `Azar/Mansour/Alon/Gutner/Blum/Bunde` / `Pruhs/Fiat/Woeginger/Lucier/Kesselheim/Antoniadis/Bansal/Epstein/Megow` (4 queries)
- *SPAA '03* (`10.1145/777412.777438`) & *SPAA '04* (`10.1145/1007912.1007952`), Bunde/Blum 2005–2026 (2 queries)
- Bunde 2006 UIUC PhD thesis (`ideals.illinois.edu`, *Scheduling and Admission Control*), Sariel Har-Peled `S2`/`RO`, `combining` `O(c_A)`/`O(c_R)`/`17` (3 queries)
- `site:knox.edu` Bunde, Alon–Azar–Gutner, `simultaneous competitive` 2010–2026 (3 queries)
- `10.1145/3618260.3649786` & `10.1007/978-3-642-22006-7_32`, 2024–2026 follow-ups, `ideals.illinois.edu` thesis summary, *Prophet Inequalities with Cancellation Costs* (4 queries) — **zero hits achieving $(O(c_A), O(c_R))$ simultaneously**.

---

## 6. Disclosed Residuals & Limitations (for Gate 3)

1. **API rate limits / timeouts:** `OpenAlex` skipped (daily IP `429`); `Crossref` hit `429` on `1007912.1007952` (after resolving `v001a006` and `777412.777438`); `S2` hit `429` on `777436.777438` (after pulling `4/4` citers of `v001a006`); `zbMATH` `timeout`/`404`/`502`; `DataCite` `3×` timeout (incl. `scout-2`'s `15`-hit kw tail — priority check for G3 once DataCite responds).
2. **Unscanned theses / citers:** David P. Bunde (2006) UIUC PhD thesis PDF (`Scheduling and Admission Control`, abstract/summary confirms same `O(c_A), O(c_A c_R)` results); Shai Gutner (2009) PhD thesis; Li–Li–Guan (*IPL 2014*); `10.1016/j.egypro.2011.12.307`; `10.1201/9781315383149-16`.
3. **Other skipped sources:** `DBLP` (Anubis PoW), `ECCC`, `MathSciNet`, `Google Scholar` (not bypassed); broad `LTS` (`208`) and `GH` (`1340`) top 5 checked each.
