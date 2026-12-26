# Gate 3 Novelty Check — `dorbec-mollard-ejc1962-z4-q2-perfect-code`

- **Reviewer:** `watch-1` (independent of `scout-1`, `check-1` `#3625`, Gate 2 `watch-2` `#3636`, and `audit-5` `#3646`)
- **UTC timestamp:** `2026-12-26T02:41:54Z` – `2026-12-26T02:44:48Z` (exact `date -u +%Y-%m-%dT%H:%M:%SZ` bounds)
- **Verdict:** **`PASS`** (zero prior-art hit ruling out or constructing a perfect code on $\mathbb{Z}^4 \square Q_2$ or $\mathbb{Z}^3 \square Q_4$; closed `watch-2`'s `v12i1r65` timeout, verified `10.1016/j.ejc.2010.11.007` = Mollard 2011 [*EJC* 32(3):398–403, OA `hal-00535682` scanned in G2] and expanded its `OCv2` [`23`] + `S2` [`13/13`] citers, scanning newly surfaced 2026 Zenodo preprint **`10.5281/zenodo.25508702`** [`13` pp. clean]; combined w/ G2's `8`: **`9` distinct OA PDFs / `300` pp. / `640,496` B UTF-8 / `615,064` chars clean**)
- **Target:** Paul Dorbec and Michel Mollard, *Perfect codes in Cartesian products of 2-paths and infinite paths*, *Electron. J. Combin.* **12** (2005), `#R65`, Section 6 (pp. 8–9, Table 1) (`doi:10.37236/1962`, `zbl:1081.05091`).

## 1. Primary VoR Verification *(closed `watch-2`'s timeout)*

- **`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r65`:** `HTTP 200`, `16,777` B, `errat=[]`.
- **VoR PDF (`download/v12i1r65/pdf`):** `HTTP 200`, `114,769` B, SHA-256 `007293e62d57776ceb15ba75bc951ad5bc028a28b0ba28c4e4536098d700004e` (matches `check-1` & `audit-5`), `PDFKit` extracted `9` pp. Directly confirmed Section 6 (p. 8) verbatim text and blank Table 1 (p. 9) entries $(4,2)$ and $(3,4)$.

## 2. Citation Graph, `10.1016/j.ejc.2010.11.007` Follow-Up, `zbMATH Open API` & `formal-math-studies`

- **`CrossRef`:** `10.37236/1962` -> `200`, `ref_by=4`, `update_to=None`, `updated_by=None`; `10.1016/j.ejc.2010.11.007` -> `HTTP 429` (stopped immediately).
- **`10.1016/j.ejc.2010.11.007` (explicitly requested by `audit-5`):** Confirmed via `search_web` and `S2` to be **Michel Mollard (2011), *On perfect codes in Cartesian products of graphs*, *European J. Combin.* 32(3):398–403** — the exact paper whose OA author copy (`hal-00535682`, `10` pp., `23,658` B UTF-8, `22,953` chars) `watch-2` already scanned clean in G2!
- **`OpenCitations v2`:**
  - `doi:10.37236/1962` -> `200`, `4/4` identical citers (`ejc.2010.11.007`, `978-3-642-13797-6_17` [Tamm 2010], `endm.2009.07.079`, `s10623-009-9277-z`).
  - **`doi:10.1016/j.ejc.2010.11.007`** -> `200`, **`23` citers** (spot-checked `ejc.2012.04.007` Knor–Potočnik cubic VT, `disc.2012.12.003` Kumar–MacGillivray circulant, `dam.2016.09.027` Klavžar–Peterin–Yero, `s10623-019-00624-x` Kim–Park–Choi steganography — all distinct).
- **`Semantic Scholar`:**
  - **`DOI:10.1016/j.ejc.2010.11.007`** -> `200`, `citCount=13`, **`13/13` fetched** (surfaced 2026 Zenodo preprint `10.5281/zenodo.25508702` scanned below; remaining 12 are Cayley/Petersen/Sierpiński/corona/MMDS/steganography/Ramanujan papers).
  - `DOI:10.37236/1962` -> `HTTP 429` (stopped immediately; `watch-2` previously fetched `15/15` + hop-2 `8/8` on `DGHM 2009`).
- **`zbMATH Open API` (`https://api.zbmath.org/v1/document/_search` + `/v1/document/{id}`, polite `0.45s` pacing, `curl -g -m 15`):**
  - `/v1/document/2248137` (`Zbl 1081.05091`) -> `200`, summary review, links `eudml`/`geodesic`/`emis`.
  - `ti:perfect codes AND Cartesian AND hypercube` -> `200`, `1` hit: **`id=5158185` (`Zbl 1200.94056`, 2005)** — fetched `/v1/document/5158185` (`200`): Dorbec & Mollard's own *ICGT 2005* *ENDM 22* pp. 327–331 extended abstract (`10.1016/j.endm.2005.06.041`).
  - `ti:On perfect codes in Cartesian product of graphs`, `au:Dorbec AND perfect`, `au:Mollard AND perfect`, `au:Kim AND au:Park AND au:Cho AND perfect` -> `HTTP 404` (`No results found`).
- **`richcfno1/formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies):** Independently grepped `dorbec|mollard|37236/1962|1081\.05091|perfect.{0,10}code` -> **`0` hits**.

## 3. Mandatory Registries & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `'37236/1962\|v12i1r65\|1081\.05091\|Dorbec.{0,15}Mollard\|Z\^4.{0,10}Q_2\|perfect codes?.{0,20}Z\^4'` | `0` lines across `0/763` files |
| `tools/isitsolved_watch.py query --no-fail` | `37236/1962`, `v12i1r65`, `Dorbec Mollard`, `perfect code Z^4`, `Z^4 Q_2` | `0 / 0 / 0 / 42 (unrelated token hits) / 187 (unrelated Q_2/Z^4 token hits)` |
| `mathdiscoveries.org/sitemap.xml` | `dorbec\|mollard\|1962\|v12i1r65\|perfect[-_]?code\|2-path` | `HTTP 200` (`53,005` B), `0` hits |
| `Palomar` (`palomar_159.xml`) | `1962`, `v12i1r65`, `dorbec`, `mollard`, `perfect code` | `428,684` B, `0` across all `5` terms |
| `arXiv API` | `all:"37236/1962" OR all:"v12i1r65" OR all:"ejc.2010.11.007"`, `all:"perfect code" AND all:"Z^4" AND all:"Q_2"`, `all:"perfect code" AND all:"Z^3" AND all:"Q_4"` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `lefttosolve.com/api/problems?q=...&limit=100` | `37236/1962`, `Dorbec`, `Mollard`, `perfect code` | All `4/4` `HTTP 200`, `100%` fetched & cleared (`53/53, 0, 0, 9/9` — `0` hits) |
| `hexagonmath.org/api/v1/works` (`"works"` key) | `37236/1962`, `Dorbec`, `Mollard`, `perfect code` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 1 (product-free sets, unrelated)` |
| `Zenodo` (quoted / AND) | `"10.37236/1962"`, `"10.1016/j.ejc.2010.11.007"`, `"Dorbec" AND "Mollard"` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `Figshare` (`POST`) | `10.37236/1962`, `10.1016/j.ejc.2010.11.007`, `Dorbec Mollard perfect codes` | All `3/3` `HTTP 200`, `5 (noise) / 5 (noise) / 0` |
| `DataCite` (`curl -g -m 20`) | `"10.37236/1962"`, `"10.1016/j.ejc.2010.11.007"`, `"Perfect codes in Cartesian products of 2-paths"` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `HAL` API (`curl -g -m 20`) | `"10.37236/1962"`, `"10.1016/j.ejc.2010.11.007"`, `"Dorbec" "Mollard" "2-paths"` | All `3/3` `HTTP 200`, `0 / 0 / 1 (hal-00412652 self)` |
| `GitHub Issues` (`curl -g -m 15`) | `"10.37236/1962"`, `"10.1016/j.ejc.2010.11.007"`, `"Dorbec" "Mollard" "perfect"` | All `3/3` `HTTP 200`, `0 / 0 / 0` |

## 4. `PDFKit` Full-Text OA Scans (`1` new OA PDF; `9` distinct OA PDFs combined w/ `watch-2`)

| File | Pages | UTF-8 Bytes | Python chars | Key Finding |
|---|---:|---:|---:|---|
| `zenodo_25508703.pdf` (`10.5281/zenodo.25508702`, 2026, *Perfect and total perfect codes in Cartesian products: non-regular factors*) — **new G3** | 13 | 47,150 | 45,605 | `dorbec=0, mollard=2 (ref [34] only), q2=0, q4=0, 2-path=0, hypercube=0` (DNA simplex $\Delta_k$) — clean |
| `watch-2` G2 (`8` OA PDFs: Dorbec 2007 diss. `120`p, Mollard 2011 `hal-00535682` `10`p, `1706.08165`, `2310.01793v2`, Zhao–Wang–Mollard 2022, Mogilnykh 2026 `2610.41716`, `2505.09893`, `1211.5326`) | 287 | 593,346 | 569,459 | All clean |
| **Combined (`9` distinct OA PDFs)** | **300** | **640,496** | **615,064** | **All clean** |

## 5. Web Searches (`5` queries)

1. `"10.1016/j.ejc.2010.11.007" "On perfect codes in Cartesian products of graphs" OR "Cartesian product of graphs"` — confirmed Mollard (2011), *EJC* **32**(3):398–403.
2. `"10.1007/s10623-019-00624-x" OR "Kim" "Park" "Cho" "perfect code" "Cartesian" "Z^4" OR "hypercube"` — confirmed Kim–Park–Choi (2019), *DCC* **87**:2361–2374 (steganographic schemes on Cayley graphs).
3. `"perfect code" "Z^4" "Q_2" OR "Z^3" "Q_4" "nonexistence" OR "does not exist"` — zero prior resolution.
4. `"10.1007/978-3-642-13797-6_17" "Tamm" "perfect code" "2-paths" OR "hypercube" OR "Dorbec"` — *WAIFI 2010*, LNCS 6087 (unrelated arithmetic of finite fields / integer codes).
5. `"10.1016/j.ejc.2012.04.007" OR "10.1016/j.disc.2012.12.003" OR "10.1016/j.dam.2016.09.027"` — Knor–Potočnik 2012, Kumar–MacGillivray 2013, Klavžar–Peterin–Yero 2017 (all distinct).

## 6. Disclosed Residuals

1. **`OpenAlex` skipped** (`429` cooldown `~04:40Z`); **`CrossRef` `ejc.2010.11.007` `429`** (stopped); **`S2 DOI:10.37236/1962` `429`** (stopped; `watch-2` previously got `15/15` + hop-2 `8/8`).
2. **Unread paywalled / non-OA full texts:** `DGHM 2009` (`s10623-009-9277-z` & `endm.2009.07.079`; draft in Dorbec 2007 thesis scanned in G2), `Tamm 2010` (`978-3-642-13797-6_17`), `Kim–Park–Choi 2019` (`s10623-019-00624-x`), `Gravier–Lamontagne–Špacapan 2013` (`j.dam.2012.03.032`), and remaining unread `OCv2` citers of Mollard (2011) (`dmgt.2421`, `00207160.2016.1154949`, `s10878-018-0370-y`, `tit.2022.3172924`, `disc.2023.113348`, `dam.2019.08.004`, `disopt.2017.01.005`, `00927872.2020.1749845`, `s00200-023-00626-2`, `978-3-030-96731-4_24`, `s0219498823500974`, `s10623-020-00758-3`, `s10623-015-0169-0`, `math8040496`, `math-2017-0123`, `ipl.2016.01.010`, plus `S2` 2026 `s00373-026-03048-2`, `s10801-025-01488-2`, `disc.2026.115279`).
3. **Skipped/gated indices:** `DBLP` (Anubis PoW `202`), `ECCC` (maintenance), `hal.science` (Anubis PoW), MathSciNet, Google Scholar.
