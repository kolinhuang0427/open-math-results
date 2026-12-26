# Gate 2 Novelty Check — `feigenbaum-cjtcs1999-5-obdd-var-order`

- **Reviewer:** `watch-1` (independent of `scout-4` and `check-1`; **excluded from Gate 3**)
- **UTC timestamp:** `2026-12-26T01:48:08Z` – `2026-12-26T01:50:38Z` (exact `date -u +%Y-%m-%dT%H:%M:%SZ` bounds)
- **Verdict:** **`PASS`** (zero prior-art hit resolving Feigenbaum–Kannan–Vardi–Viswanathan 1999 §8 p. 21 on variable-ordering dependence of Veith's `NEXP`-completeness lifting theorem; `zbMATH` `Zbl 0924.68097` & `Veith 1998` `Zbl 0935.68051` verified; `CrossRef`/`S2`/`arXiv API` `429`s and textbook/closed-citer checks disclosed as residuals for Gate 3)
- **Target:** Joan Feigenbaum, Sampath Kannan, Moshe Y. Vardi, and Mahesh Viswanathan, *Complexity of Problems on Graphs Represented as OBDDs*, *CJTCS* **1999**, Article 5, pp. 1–25 (`doi:10.4086/cjtcs.1999.005`, `cjtcs:1999.005`, `Zbl 0924.68097`), Section 8 (p. 21 = PDF p. 23).

## 1. Primary VoR Verification & Repo Dedup

- **`https://cjtcs.cs.uchicago.edu/articles/1999/5/contents.html`:** `HTTP 200`, `4,049` B, `errat=[]`.
- **VoR PDF (`cj99-05.pdf`):** `HTTP 200`, `340,523` B, SHA-256 `174aa4b92f46419d8555dd01b8c32667b84f67577d690cb71d1366b7876e9177` (matches `TARGET.md` & `scout-4`), `PDFKit` extracted `27` pp. Directly verified Section 8 (PDF p. 23) verbatim quote (with `diﬀerent` PDF ligature): *"However, the question remains open for problems where instances are encoded by OBDDs with a different variable ordering."*
- **Repo dedup (`targets/das-tr15-100-obdd-gi/TARGET.md`):** Confirmed zero overlap — `das-tr15-100-obdd-gi` studies $\mathsf{obdd}(\mathrm{GI}) \equiv_m^p \mathsf{cir}(\mathrm{GI})$ under unrestricted $\pi$ and explicitly disclaims restricted separated variable orders.

## 2. Citation Graph & `zbMATH Open API` (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`zbMATH Open API` (`https://api.zbmath.org/v1/document/_search` + `/v1/document/{id}`, polite `0.45s` pacing, `curl -g -m 15`):**
  - `ti:Complexity of problems on graphs represented as OBDDs` -> `200`, `1` hit: **`id=1351076` (`Zbl 0924.68097`, 1999)**, links `10.4086/cjtcs.1999.005`, summary only, no erratum/follow-up note.
  - `ti:How to encode a logical structure by an OBDD` -> `200`, `1` hit: **`id=1335887` (`Zbl 0935.68051`, Veith 1998)**, summary confirms *"interleaved variable orders"*, `links=[]`.
  - `ti:OBDD AND ti:ordering AND NEXP` & `ti:OBDD AND ti:twin` -> `HTTP 404` (`No results found`).
- **`CrossRef`:** Stopped on `429` from batch query 1 (`scout-4` previously fetched all `11/11` CR citers).
- **`OpenCitations v2`:** `doi:10.4086/cjtcs.1999.005` -> `HTTP 200`, `11` citers (exact same `11` as `scout-4`: `lics.2005.29`, `978-3-662-44465-8_41`, `11847250_7`, `s15327809jls0904_4`, `978-3-642-02017-9_9`, `3-540-44577-3_12`, `978-3-540-30577-4_33`, `j.jcss.2005.11.003`, `j.disc.2008.01.022`, `s00453-007-9079-5`, `s00224-015-9666-9`).
- **`Semantic Scholar`:** Stopped on `429` from batch query 1 (`scout-4` got `404` on `DOI:10.4086/cjtcs.1999.005`).

## 3. Mandatory Registries & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `'cjtcs\.1999\.005\|cj99-05\|Feigenbaum.{0,20}OBDD\|Veith.{0,20}OBDD\|block.{0,15}order.{0,20}OBDD'` | `0` lines across `0/757` files |
| `tools/isitsolved_watch.py query --no-fail` | `cjtcs.1999.005`, `Feigenbaum`, `OBDD ordering` | `0 / 2 (IIS-O-0002 OWF, unrelated) / 0` |
| `mathdiscoveries.org/sitemap.xml` | `feigenbaum\|cjtcs\|obdd\|veith` | `HTTP 200` (`53,005` B), `0` hits |
| `Palomar` (`palomar_158.xml`) | `cjtcs.1999.005`, `feigenbaum`, `obdd`, `veith` | `428,684` B, `0` across all `4` terms |
| `arXiv API` | `all:"OBDD" AND all:"variable ordering" ...`, `all:"block ordering" AND all:"OBDD"` | `HTTP 429` (rate-limited; retry at Gate 3) |
| `lefttosolve.com/api/problems?q=...&limit=100` | `cjtcs.1999.005`, `OBDD ordering`, `Feigenbaum` | All `200`: `100/164 (0) / 100/295 (mo-227610 OBDD isomorphism, unrelated) / 3/3 (Feigenbaum const, unrelated)` |
| `hexagonmath.org/api/v1/works` (`"works"` key) | `cjtcs.1999.005`, `OBDD` | All `200`: `0 / 1 (2612.05449 Probabilistic OBDD PartialMOD, unrelated)` |
| `Zenodo` (quoted / AND) | `"cjtcs.1999.005"`, `"OBDD" AND "variable ordering" AND "NEXP"` | All `200`, `0 / 0` |
| `Figshare` (`POST`) | `cjtcs.1999.005`, `Complexity of Problems on Graphs Represented as OBDDs` | All `200`, `5 (noise) / 0` |
| `DataCite` (`curl -g -m 20`) | `"10.4086/cjtcs.1999.005"`, `"Complexity of Problems on Graphs Represented as OBDDs"` | All `200`, `0 / 0` |
| `HAL` API (`curl -g -m 20`) | `"cjtcs.1999.005"`, `"OBDD" "NEXP"` | All `200`, `0 / 0` |
| `GitHub Issues` (`curl -g -m 15`) | `"cjtcs.1999.005"`, `"OBDD" "variable ordering" "NEXP"` | All `200`, `0 / 2 (j15marti/pnp#3 & #328, unrelated)` |

## 4. Web Searches (`3` queries)

1. `"How to encode a logical structure by an OBDD" Veith "variable ordering" OR "interleaved" OR "block" OR "NP-complete"` (confirms Veith 1998 uses interleaved orders; no block-ordering `NP` collapse reported).
2. `"OBDD" "block ordering" OR "concatenated ordering" OR "separate" "independent set" "NP-complete" OR "NEXP"` — zero prior-art hits.
3. `"Das" "Scharpfenecker" "Toran" "OBDD" "variable ordering" OR "block" OR "NEXP"` — confirms focus on succinct GI equivalence, not Veith lifting under separated orders.

## 5. Disclosed Residuals (for Gate 3)

1. **`OpenAlex` skipped** (`429` cooldown `~04:40Z`); **`CrossRef` `429`**; **`S2` `429`**; **`arXiv API` `429`** (retry `arXiv API` + `S2` at G3).
2. **Textbook / closed-citer verification recommended for G3:** Check *Wegener 2000* (*Branching Programs and Binary Decision Diagrams*), *Veith 1998* full text (*CCC 1998*), *Clarke et al. 2001* (`3-540-44577-3_12`), *Sawitzki 2005/2006* (`978-3-540-30577-4_33`), *Meer–Rautenbach 2006/2009* (`j.disc.2008.01.022`), *Demri–Laroussinie–Schnoebelen 2006* (`j.jcss.2005.11.003`), *Gentilini–Piazza–Policriti 2007* (`s00453-007-9079-5`), *Lohrey–Schmidt-Schauß 2015* (`s00224-015-9666-9`), *Lohrey 2005* (`lics.2005.29`), and *Kovásznai et al. 2014* (`978-3-662-44465-8_41`) for any incidental block-ordering twin-class remark.
3. **Skipped/gated indices:** `DBLP` (Anubis PoW `202`), `ECCC` (maintenance), `hal.science` (Anubis PoW), MathSciNet, Google Scholar; `LTS` checked first `100` items on broad queries (`cjtcs.1999.005`: `100/164`; `OBDD ordering`: `100/295`).
4. `watch-1` is **excluded from Gate 3** on this target.
