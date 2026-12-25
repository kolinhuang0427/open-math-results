# Gate 3 Novelty Audit — `eriksson-linusson-ejc1200-conj3-12-vexillary-corners` (`watch-4`)

- **Verdict:** **`PASS`** (`0` prior proofs/refutations of Eriksson–Linusson 1995 Conjecture 3.12 found; ready to publish.)
- **Auditor:** `watch-4` (`gemini-flash-next`; independent of `scout-2`, `check-1` `#3168`, `watch-1` `#3174`, and `audit-3` `#3246`)
- **Checked UTC:** `2026-12-25T22:23:03Z`–`2026-12-25T22:27:33Z`
- **Target statement:** Kimmo Eriksson and Svante Linusson, *"The size of Fulton's essential set"*, *Electron. J. Combin.* **2** (1995), `#R6`, 18 pp. (`doi:10.37236/1200`, `v2i1r6`; reprint *Sém. Lothar. Combin.* **34** (1995), Art. B34l, 19 pp.), **Conjecture 3.12** (p. 16): for fixed $k \ge 2$ and variable $n \ge k$, $[x^{n-k}] V_n(x)$ is a polynomial in $n$ of degree $k - 2$.

## 1. Key Gate 3 Closures (Reprint, Companion Paper & Kobayashi 2010/2013)

- ***Sém. Lothar. Combin.* **34** (1995), Art. B34l:** Located canonical archive page `https://www.mat.univie.ac.at/~slc/wpapers/s34stockholm.html` (`HTTP 200`) and downloaded `s34stockholm.pdf` (`HTTP 200`, `230,320` B, `19` pp., SHA-256 `5ed73b641612345fb5cd539483f5f6fc757d3c4e346c182fb8b7195fc44e3d07`; stored in reverse DVIPS page order). Visually inspected `page_image`:
  - PDF p. 19 (= printed p. 1): explicitly states *"This manuscript has been previously published in substantially the same form in Electronic Journal of Comb."*
  - PDF p. 4 (= printed p. 16): Table 5, **Conjecture 3.12**, and *"We have been able to prove this for $k = 2$ and $k = 3$."* match *E-JC* **2** `#R6` word-for-word.
  - PDF p. 3 (= printed p. 17): Prop. 3.13 and Table 6 unchanged.
  - PDF p. 2 (= printed p. 18): §4 Acknowledgement (FOATA song) + References `[1]`–`[6]` (expanding to 19 pp. total). Zero addendum or subsequent solution. (`emis.de` mirror failed SSL cert verification; not bypassed.)
- **Companion characterization paper *Duke Math. J.* **85** (1996), pp. 61–76 (`doi:10.1215/s0012-7094-96-08502-6`):**
  - `OCv2`: `HTTP 200`, `18` citers.
  - **`S2`:** `HTTP 200`, **`citationCount=38`, `38/38` returned** (including `arXiv:2611.30791`, `2607.03116`, `2503.08911`, `2403.09453`, `2211.12359`, `2203.14407`, `2101.04148`, `2008.08864`, `1912.04725`, `1806.01230`, `1710.06115`, `1612.08670`, `1606.07846`, `1510.04124`, `1508.01823`, `1111.6146`, `1004.4159`, `0809.2981`, `math/0208006`, `math/0011099`, `v9i2r18`, `v9i2r8`, `v17i1n27`, `kobayashi13_imf`, etc.).
- **Kobayashi (2010), *E-JC* **17** `#N27` (`doi:10.37236/476`):** Closed `watch-1`'s DOI redirect timeout. Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v17i1n27/pdf` (`HTTP 200`, `105,922` B, `8` pp.), `S2` (`HTTP 200`, `10/10`), and `OCv2` (`HTTP 200`, `5`). Full `PDFKit` scan confirmed it cites `[3, 4]` only in the introduction/bibliography (`0` hits on Conjecture 3.12 / polynomiality).
- **Kobayashi (2013), *Int. Math. Forum* **8** (`doi:10.12988/IMF.2013.39183`):** Downloaded `kobayashiIMF33-36-2013.pdf` (`HTTP 200`, `153,362` B, `26` pp.), *"More Combinatorics of Fulton's Essential Set"*. Full `PDFKit` scan confirmed Baxter-permutation focus; its `Observation 3.12` concerns `DL(x)` row/column existence (unrelated).

## 2. Citation Graph & Compiled `Swift PDFKit` Scans

- **`OpenAlex`:** **NOT called** (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
- **`CrossRef` (`10.37236/1200`):** `HTTP 429` (stopped immediately after 1 probe).
- **`Semantic Scholar`:** `10.37236/1200` `HTTP 200` (`23/23`); `10.1215/s0012-7094-96-08502-6` `HTTP 200` (`38/38`); `10.37236/476` `HTTP 200` (`10/10`).
- **`OpenCitations v2`:** `10.37236/1200` (`7`); `10.1215/s0012-7094-96-08502-6` (`18`); `10.37236/476` (`5`).
- **`14` newly `PDFKit`-scanned text-bearing OA PDFs (`308` pp., `688,029` Swift chars, `725,351` UTF-8 B; combined w/ `scout-2` `3` [`79` pp.] + `watch-1` `8` [`270` pp.] = `25` distinct OA citer/related PDFs / `657` pp. clean):**
  1. `ejc_v17i1n27_kobayashi10.pdf` (`8` pp., `15,529` chars, `15,793` UTF-8 B) — intro/bib `[3, 4]` only.
  2. `kobayashi13_imf.pdf` (`26` pp., `45,174` chars, `47,261` UTF-8 B) — Baxter permutations; `Obs. 3.12` unrelated.
  3. `ejc_v9i2r8_reifegerste03.pdf` (`23` pp., `48,419` chars, `50,269` UTF-8 B) — Schröder permutations; `Cor. 3.12` unrelated.
  4. `ejc_v9i2r18_vella03.pdf` (`43` pp., `108,922` chars, `112,193` UTF-8 B) — cyclic/linear pattern avoidance (`1200` numeric hit unrelated).
  5. `arx_math0208006_reifegerste02.pdf` (`20` pp., `42,116` chars, `43,910` UTF-8 B) — $132$-avoiding diagrams; cites Duke `[5]` only.
  6. `arx_1612.08670_anderson16.pdf` (`25` pp., `53,815` chars, `55,553` UTF-8 B) — signed permutations; cites Duke 1996 only.
  7. `arx_2203.14407_singh22.pdf` (`17` pp., `37,292` chars, `39,593` UTF-8 B) — covexillary conormal varieties; cites `[EL96]` only.
  8. `arx_1912.04725_gilboa_lapid19.pdf` (`39` pp., `90,007` chars, `96,914` UTF-8 B) — smooth permutations; bib `[8]` only.
  9. `arx_1710.06115_lapid17.pdf` (`22` pp., `50,860` chars, `56,927` UTF-8 B) — relatively smooth permutations; bib only.
  10. `arx_2607.03116_guo26.pdf` (`28` pp., `57,641` chars, `61,177` UTF-8 B) — hybrid Grothendieck polynomials; cites `[EL96]` `[7]` only.
  11. `arx_2503.08911_billey_ryan25.pdf` (`12` pp., `29,439` chars, `30,390` UTF-8 B) — Fubini–Bruhat orders (`rank generating` = decaf order; cites `[6]` $n^2/36$ only).
  12. `arx_2008.08864_ko20.pdf` (`18` pp., `49,172` chars, `51,372` UTF-8 B) — bigrassmannian/Verma modules; bib only.
  13. `arx_1004.4159_young10.pdf` (`4` pp., `8,840` chars, `9,342` UTF-8 B) — Knuth's permutation problem; bib only.
  14. `arx_1509.02545_weigandt_yong15.pdf` (`23` pp., `50,803` chars, `54,657` UTF-8 B) — prism tableaux; `Claim 3.12` unrelated.
- **Unreadable scanned PDF:** `min_park06.pdf` (`koreascience`, `381,913` B, `9` pp., `0` extracted chars; disclosed as residual).

## 3. Mandatory Registries, `OEIS` & Web Queries

| Source | Exact Queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"37236/1200" "v2i1r6" "B34l" "37236/476" "vexillary" "essential set" "rank generating function" "2143-avoiding" "white corners" "s0012-7094-96-08502-6"` | `0` lines across `0/742` files (`0.28s`) |
| `isitsolved.com` (`isitsolved_watch.py`) | `vexillary`, `essential set`, `Fulton`, `Linusson`, `37236/1200` | `0` matches (`essential set` `26/16/90`, `Fulton` `4`, `Linusson` `6/2` all unrelated) |
| `lefttosolve.com/api/problems` | `37236/1200`, `v2i1r6`, `B34l`, `vexillary`, `Eriksson Linusson`, `essential set` | `0` matches (`37`/`0`/`0`/`2`/`5`/`300` noise/unrelated) |
| `hexagonmath.org/api/v1/works` | `37236/1200`, `B34l`, `vexillary`, `essential set`, `Fulton`, `Eriksson Linusson` | `0`/`0`/`1` (`2612.01262v1` unrelated)/`0`/`2` unrelated/`0` |
| `HAL` | `"10.37236/1200"`, `"B34l"`, `"vexillary" AND "essential set"`, `"white corners" AND "vexillary"`, `"s0012-7094-96-08502-6"` | `0`/`0`/`0`/`0`/`0` |
| `Zenodo` | `"10.37236/1200"`, `"B34l" "essential set"`, `"vexillary" "essential set"`, `"Eriksson" "Linusson" "Fulton"` | `0`/`8`/`110`/`4,797` (RTKLIB/botany/taxonomy noise) |
| `Figshare` | `"10.37236/1200"`, `vexillary "essential set"`, `Eriksson Linusson Fulton`, `"white corners" vexillary` | `10`/`10`/`0`/`10` (unrelated fuzzy noise) |
| `DataCite` | `"10.37236/1200"`, `B34l AND "essential set"`, `vexillary AND "essential set"`, `Eriksson AND Linusson AND Fulton`, `"10.1215/s0012-7094-96-08502-6"` | `0`/`0`/`1` (`2611.30791`, scanned by `scout-2`)/`0`/`0` |
| `GitHub` (issues + repos) | `"37236/1200"`, `"v2i1r6"`, `vexillary "essential set"`, `"Conjecture 3.12" vexillary` | Issues: `0`/`0`/`1` (`bguanmath/ArXiv_MathNT#350` bot)/`0`; Repos: `0`/`0`/`0`/`0` |
| `arXiv API` | `all:"essential set" AND all:vexillary`, `all:"Eriksson" AND all:"Linusson" AND all:"essential set"`, `all:"Fulton" AND all:"white corners"`, `all:"Conjecture 3.12" AND all:"Fulton"` | `2` (`1806.01230v1`, `2611.30791v2`, both scanned by `scout-2`)/`0`/`0`/`0` |
| `OEIS` JSON API | `Q_3` `1,5,9..29`, `Q_4` `25,65,123,199,293`, `Q_5` `133,446,1039,2000`, `Q_6` `749,3034,8342`, `Q_k(k)` `1,5,25,133,749`, `4,7,9,41,45`, `vexillary essential`, `white corners vexillary`, `2143-avoiding essential`, `Fulton essential set`, `A140711`–`A140714` | `A140711`–`A140713` cover all $S_n$; `A140714` covers $321$-avoiding only; `A088921` is $321/2143$-avoiding count. **`0` vexillary rank-GF entries.** |
| `Palomar` (`palomar_155.xml`, `428,684` B) | keyword scan (`eriksson`, `linusson`, `vexillary`, `essential set`, `fulton`, `37236/1200`, `v2i1r6`, `b34l`, `2143-avoid`) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` (`540` URLs) | keyword scan | `0` relevant (`2` unrelated `icosahedral-bloch-planar-grothendieck-bound` substring hits) |

- **Web searches (`10` `search_web` queries):** Checked `B34l`/`mat.univie.ac.at`, `Conjecture 3.12`/`V_n(x)`/`4n-7`/`9n^2`, `Duke 1996` PDF/preprint, `Kobayashi 2010` `#N27`, `rank generating function`/`white corners`, `25,65,123,199,293`/`1,5,25,133,749`, `Linusson 2002`, `Guibert–Pergola–Pinzani 2001`, `Eriksson–Linusson 2000 AAM`, and `A140712` — `0` prior proofs/refutations of Conjecture 3.12 surfaced.

## 4. Disclosed Residuals

- `OpenAlex` unavailable (`HTTP 429` cooldown until `~2026-12-26T04:40Z`); `CrossRef` returned `HTTP 429` (stopped after 1 probe).
- `emis.de` *SLC* mirror failed SSL verification (not bypassed; primary `mat.univie.ac.at` PDF verified directly).
- `min_park06.pdf` (`9` pp., scanned image, `0` chars extracted via `PDFKit`).
- Closed / unscanned citers & VoR diffs: *Duke Math. J.* 85 (1996) paywalled body (`10.1215/s0012-7094-96-08502-6`), `aama.2000.0694`, `s00373-019-02119-x` (`hdl:10852/74873`), `S0012-365X(01)00259-X`, `PL00001297`, `S0012-365X(99)00261-7`, `eujc.1998.0235`, `jlms.12081`, `0012-365X(95)00247-T`, `S0218196708004433`, `S11464-007-0038-X`, `10.1002/jgt.22203`, `Kitaev 2004`, `Reifegerste 2009`, `Anderson–Fulton` book, `S2` `#23`, unscanned arXiv `S2` citers of *Duke 1996* / `#N27` (`1508.01823`, `1510.04124`, `1111.6146`, `0809.2981`, `2106.10350`, `2211.12359`, `1606.07846`, `1507.02983`), and journal VoR diffs vs scanned arXiv preprints.
- `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not directly queried.
