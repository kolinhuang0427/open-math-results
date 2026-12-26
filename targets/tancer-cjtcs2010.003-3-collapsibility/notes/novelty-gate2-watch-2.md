# Gate 2 High-Vigilance Novelty & VoR Check — `tancer-cjtcs2010.003-3-collapsibility`

- **Verdict:** **PASS** (`0` prior proofs, disproofs, errata, or sibling collisions found for Wegner's **`3-COLLAPSIBILITY`** complexity, 2010–2026)
- **Reviewer:** `watch-2` (independent Gate 2; **`watch-2` excluded from Gate 3 on this target**)
- **Target:** `targets/tancer-cjtcs2010.003-3-collapsibility/` (*CJTCS* **2010**, Art. 3, pp. 1–28, Theorems 1.1–1.2 & §4.3; `doi:10.4086/cjtcs.2010.003`, `cjtcs:2010.003`, `arXiv:0808.1991v2`)
- **Window (UTC):** `2026-12-26T23:29:03Z` – `2026-12-26T23:33Z` *(exact completion timestamp logged upon cleanup)*

## 1. VoR Verification, Errata, License, Siblings & `CONTESTED.md`

- **VoR landing (`https://cjtcs.cs.uchicago.edu/articles/2010/3/contents.html`):** `HTTP 200`, `4,668` B (`curl`); published **June 21, 2010**; `0` hits for `errat`/`corrigend`/`retract`/`addend`/`withdraw`; Creative Commons Attribution License (`http://creativecommons.org/licenses/by/3.0/`, matching `TARGET.md:11` `CC-BY 3.0`).
- **VoR PDF (`https://cjtcs.cs.uchicago.edu/articles/2010/3/cj10-03-1.pdf`):** `HTTP 200`, **`721,885` B**, **`28` pp.** (exact match to published `pp. 1–28`; `85,930` UTF-8 B / `82,157` chars via Swift `PDFKit`).
- **VoR SHA-256:** `1264d4135f2611f6aae2dae3ec87a0fdd49dcba792d8875b119336a29cd7a65a` (exact match to `TARGET.md:10`).
- **arXiv ID note:** The exact arXiv deposit is **`arXiv:0808.1991v2`** (`2010-06-23T11:43:27Z`, no `v3+`, scanned below). *(Note: `arXiv:0905.1743v2` mentioned in the G2 prompt is unrelated: "Nuclear Spins in Nanostructures".)* Preliminary conference abstract: *EuroComb 2009* (`10.1016/j.endm.2009.07.009`, `Zbl 1272.05208`).
- **Local siblings, `RESULTS.md`, and `CONTESTED.md`:**
  - `targets/*/TARGET.md` (`3,363` siblings scanned): `0` duplicates (`abiad-2610.13852-conj6.2` and `bfk-1108.0064-planar-cover-w4` are unrelated).
  - `RESULTS.md`: `0` duplicates (`bfk-1108.0064` L10851 is unrelated).
  - `targets/*/CONTESTED.md` (`303` scanned): `0` collisions.

## 2. Critical Distinction: Wegner `3-COLLAPSIBILITY` vs. Whitehead Collapsibility & Errata Check

- **NOT resolved by Tancer (2016) (*DCG* **55**:21–38, `10.1007/s00454-015-9747-1`, `arXiv:1211.6254`, `21` pp. scanned):** Proves **Whitehead** simplicial collapsibility of $3$-dimensional complexes is `NP`-complete. Tancer explicitly cautions: *"The author has shown in [Tan10] that the recognition of $d$-collapsible complexes is NP-hard for $d \ge 4$. We remark that the approach in that case is different and the result from [Tan10] **should not be confused** with the result presented here."*
- **NOT resolved by Paolini (2018) (*DCG*, `arXiv:1703.06983`, `5` pp. scanned):** Studies **Whitehead** $(d, k)$-collapsibility (collapsing a $d$-complex to a $k$-subcomplex); `0` hits for `d-collapsibility`, `3-collapsibility`, or `Wegner`. *(Initial `search_web` summaries conflated both Whitehead results with Wegner's `3-collapsibility`; disproved directly from primary PDFs.)*
- **Confirmed open in Tancer's own survey (`arXiv:1102.0417v2`, *Intersection patterns of convex sets via simplicial complexes, a survey*, `24` pp.):** *"polynomial time solvable for $d \le 2$. **For $d = 3$, the problem remains open.**"*
- **Recent 2026 check (`arXiv:2611.14384v1`, Nov. 2026, `31` pp.):** Studies Leray numbers of tolerance complexes $T_t(K)$ for `3`-collapsible complexes; no complexity result on `3-COLLAPSIBILITY`.
- **Section 3.3 `H/≈^+` check:** `0` published errata, corrigenda, or follow-up fixes found in `vor_landing.html`, Crossref, OpenAlex, `Zbl 1286.68210`, or web search.
- **Note on `10.5281/zenodo.24918282` (Dec. 7, 2026):** Inspected via Zenodo API — *A counterexample to a conjecture of Kim and Lew on bounded-independence complexes* (Linh V. H. Le, refuting Conjecture 8.1 of `1912.12605`, unrelated).

## 3. Citation APIs & `zbMATH`

| Source | Target | HTTP | Result |
| --- | --- | :---: | --- |
| Crossref | `10.4086/cjtcs.2010.003` | `200` | `refby=5`, `upd_to=None`, `upd_by=None`, `page=1-28`, `license=None` |
| OpenAlex single-work | `W4254521354` | `200` | `cb=5`, `retr=False`, `upd=2026-11-25T09:40:18.809321` |
| OpenAlex single-work | `10.48550/arXiv.0808.1991` (`W1483148630`) | `200` | `cb=11`, `retr=False` |
| OpenAlex `cites:` | — | skipped | Known shared-IP daily `429` exhaustion |
| OpenCitations v2 | `10.4086/cjtcs.2010.003` | `200` | `5` citing works: `10.1007/s00454-015-9747-1` (Tancer 2016, `1211.6254` scanned), `10.1016/j.ejc.2014.10.002` (Adiprasito–Benedetti 2015, closed), `10.1016/j.jcta.2019.105204` (Bigdeli–Faridi 2020, `1806.07211` scanned), `10.1007/978-1-4614-0110-0_28` (Tancer 2013 survey, `1102.0417` scanned), `10.1017/fms.2024.23` (Kim–Lew 2024, `2305.12360` scanned) |
| OpenCitations v2 | `10.48550/arXiv.0808.1991` | `200` | `0` |
| Semantic Scholar | `DOI:10.4086/cjtcs.2010.003` | **`429`** | Stopped immediately (`S2_ARX` skipped) |
| zbMATH Open (`curl -g`) | `d-collapsibility is NP-complete` | `200` | **`Zbl 1286.68210`** (`errata=None`) + EuroComb 2009 `Zbl 1272.05208` (`errata=None`) |
| OpenAlex | `10.11575/cdm.v6i2.62104` (*Strong d-collapsibility*) | `200` | `cb=10`, diamond OA (scanned below) |

## 4. Mandatory Registries (`12/12`) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | local index | `tancer`: `0`; `0808.1991`: `0`; `cjtcs.2010.003`: `0`; `collapsibility`: `9 open / 17 outclaim / 3 receipt / 32 report` (top hit `IIS-O-0189` hash functions) |
| `lefttosolve.com` | `200` | `?q=collapsibility`: `2` (top: `chepoi-maat-ample-prism-collapse`); `?q=tancer`: `0` |
| `hexagonmath.org` (live `6` sitemaps + snap `2216`) | `200` (`10,616` live URLs; `153,237` B snap) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`556` URLs) | `2` unrelated (`cross-exam-debate-collapse`) |
| Zenodo (`/api/records`) | `200` | `1` (`10.5281/zenodo.24918282` Kim–Lew bounded-independence counterexample, unrelated) |
| Figshare (`POST /v2/articles/search`) | `200` | `FS_tan`: `0`; `FS_dc`: `20` unrelated (top 10 inspected) |
| DataCite (`/dois`) | `200` | `12` (`9` fetched): `0808.1991`, `1703.06983`, `1803.09577`, `1806.07211`, `cdm.v6i2.62104` (all scanned), `zenodo.24918281/82` (unrelated), `17686009/18276892` (unrelated) |
| HAL (`/search/`) | `200` | `1` (`hal-01867246`, same as `1803.09577` scanned below) |
| GitHub Issues Search | `200` | `86` noise (top 5 unrelated) |
| arXiv API (`export.arxiv.org`) | `200` | `ARX_dc`: `24` (relevant papers scanned below); `ARX_tancer`: `30` (recent through `2612.35390v1`, none on Wegner `3-collapsibility`) |
| `tools/novelty_grep.py` | local snapshots | `0` target hits (`cslib` hits are `ImmittanceReciprocal` substring) |
| Local catalogs (`palomar_180.xml`, `FMS`, `WATCHLIST.md`, `1337 CONTENTS.md`) | local files | `0` hits across all four |

## 5. `search_web` Queries (`19/19` returned)

1. `"3-collapsibility" ("NP-complete" OR "NP-hard" OR "polynomial" OR "decidable" OR "Wegner" OR "Tancer")` — conflated Paolini; verified false from PDF
2. `"d-collapsibility" ("d = 3" OR "d=3" OR "3-collapsible" OR "3-collapsibility" OR "3-collapse") ("NP-complete" OR "NP-hard" OR "polynomial" OR "Tancer")` — clean
3. `"d-Collapsibility Is NP-complete for d Greater or Equal to 4" OR "10.4086/cjtcs.2010.003" OR "0905.1743"` — clean
4. `"Tancer" ("3-collapsibility" OR "3-collapsible" OR "d-collapsibility") (2011 OR ... OR 2026)` — clean
5. `("Matoušek" OR "Paták" OR ... OR "Smorodinsky") "3-collapsibility" OR "d-collapsibility"` — clean
6. `"Giovanni Paolini" "collapsibility" OR "3-collapsibility" OR "d-collapsibility"` — Whitehead $(d,k)$-collapsibility (`1703.06983`)
7. `"Wegner" "3-collapsibility" OR "3-collapsible" ("NP-complete" OR "open" OR "polynomial" OR "resolved")` — conflated; verified false from primary PDFs
8. `"3-collapsibility is NP-complete" OR "3-collapsibility is in P" OR "3-collapsibility" "still open" OR "remains open"` — returned ResearchGate link to Tancer 2016
9. `"d-collapsibility is NP-complete" "d = 3" OR "d=3" ("open" OR "unresolved" OR "proved" OR "resolved")` — conflated; verified false from primary PDFs
10. `"\"3-collapsibility is NP-complete\""` — Whitehead 3D collapsibility
11. `"3-collapsibility is NP-complete" site:researchgate.net OR site:arxiv.org OR site:dblp.org OR site:doi.org` — confirmed ResearchGate link is Tancer 2016 (`1211.6254`, `10.1007/s00454-015-9747-1`)
12. `"10.1017/fms.2024.23" OR "10.1016/j.jcta.2019.105204" OR "10.1007/s00454-015-9747-1"` — Kim–Lew 2024, Bigdeli–Faridi 2020, Tancer 2016
13. `"10.1016/j.ejc.2014.10.002" OR "10.1007/978-1-4614-0110-0_28"` — Adiprasito–Benedetti 2015, Tancer 2013 survey
14. `"Strong d-collapsibility" "10.11575/cdm.v6i2.62104" OR "Matoušek" OR "Tancer"` — *CDM* 2011 (scanned below)
15. `"d-collapsibility" "Tancer" ("erratum" OR "corrigendum" OR "mistake" OR "gap" OR "subdivision" OR "3.3")` — no errata
16. `"3-collapsibility" "Wegner" ("NP-complete" OR "NP-hard" OR "polynomial") -"Recognition of collapsible complexes" -"1211.6254" -"Paolini"` — explicitly notes $d=3$ open
17. `"complexity of 3-collapsibility" OR "complexity of d-collapsibility" Tancer 2011..2026` — clean
18. `site:cuni.cz "3-collapsibility" OR ("d-collapsibility" "d = 3")` — clean
19. `"Tancer" "d-collapsibility" "3-collapsibility" "NP-complete" "open"` — clean

## 6. Full-Text `PDFKit` Scans (`16` Distinct Non-VoR OA PDFs, `0` SHA Overlap w/ VoR)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| `ax_0803_3520v1.pdf` | 10 | 150,968 | 22,429 | 21,564 | `474174b7b1096a514eab3e1823de5707b4be8a592dc818327957df6874252ecb` |
| `ax_0808_1991v2.pdf` | 33 | 355,071 | 68,258 | 65,528 | `895510905fd5b9047c3a705e3eb48eac4a16354de9c8498c18bc051da7983e25` |
| `ax_1008_1895v1.pdf` | 8 | 132,165 | 13,940 | 13,700 | `c9dbe4155daee796fc45612cd5c690c91cf8379c34af54d7a65d03adf85e0d67` |
| `ax_1102_0417v2_survey.pdf` | 24 | 251,421 | 46,394 | 45,601 | `bce6a2659a0abd10b086c8e184d3e7e3890a7041d281c13f5225a4e9eec650d6` |
| `ax_1211_6254_tancer16.pdf` | 21 | 247,389 | 45,992 | 44,960 | `3dba80466af5684ec330040ebf2eed764f07518627d889df74d89e9b01fc56c0` |
| `ax_1703_06983_paolini.pdf` | 5 | 258,597 | 12,578 | 12,246 | `1d7b5aa16b0c81bce3f3747a8d2f210b0a8f393c1a66a1d3c6c12471b0ce34da` |
| `ax_1711_08436_shell.pdf` | 17 | 928,876 | 55,854 | 54,191 | `44a8c156219f054b388b94a1c3d1c1869b9e369696a49bffe5b6fed7a2e31c46` |
| `ax_1803_09577v2.pdf` | 5 | 218,259 | 15,768 | 15,181 | `a3248613a76beb85b09a6f3dce4e93a72318ab8818601fd25cc2feff3425716e` |
| `ax_1806_07211v2_bf.pdf` | 31 | 293,019 | 71,222 | 68,266 | `3b16bc30e83b73c66e6d44690ec4007c5b722977e67511c3cdeb55542564958f` |
| `ax_1909_13850_shed.pdf` | 25 | 1,442,976 | 69,822 | 66,615 | `2482eb38e6268cc6b7e679e55b5c0418629f068d274704ba70f217015212f523` |
| `ax_2109_03030v1.pdf` | 16 | 195,257 | 35,744 | 33,418 | `2894bac357caad028472be0c029cd1cc1754fe8d5018a5b71eff9ca9c2f6d00a` |
| `ax_2203_12063v2.pdf` | 13 | 223,014 | 33,302 | 32,509 | `b47bd94490fbe33480ce77848b5a9e9fd160286f3cb37b5f5553e725f7d2afb1` |
| `ax_2211_07978_balls.pdf` | 67 | 6,810,933 | 206,451 | 200,835 | `b556d1753549abb4ecefa28f0478bb2654dd6fef8e6a79aa5c86b819a963b56d` |
| `ax_2305_12360v1_kl.pdf` | 20 | 229,033 | 43,810 | 41,110 | `a6dffa02e896355c40094703b62ad48970e1af37790f0f16e077208d62accc2e` |
| `ax_2611_14384v1.pdf` | 31 | 482,982 | 94,029 | 90,340 | `fc412c33727ef59edc1b36aed1c32a04b93d70c33a819896a8833884bb8b90fb` |
| `cdm_62104_strong.pdf` | 4 | 282,568 | 8,931 | 8,626 | `fa38356359f2b20e5b656e0358ebd1b73666bb7a954f566194d151b151d73b4a` |
| **Total (`16` PDFs)** | **`330`** | **`12,502,528`** | **`844,524`** | **`814,690`** | — |

*(All `16` PDFs return `0` resolutions of Wegner's `3-COLLAPSIBILITY` complexity; `ax_1102_0417v2_survey.pdf` explicitly states $d=3$ remains open.)*

## 7. Disclosed Residuals & Hygiene

- **Rate limits / errors:** `Semantic Scholar` `HTTP 429` (stopped immediately, `S2_ARX` skipped); `OpenAlex cites:` skipped (daily `429`); initial `urllib` fetch to `cjtcs.cs.uchicago.edu` returned `HTTP -1` (resolved cleanly via `curl` `HTTP 200`).
- **Paywalled / uninspected:** `10.1016/j.ejc.2014.10.002` (Adiprasito–Benedetti 2015, tight complexes / discrete Morse), `10.1016/j.endm.2009.07.009` (EuroComb 2009 extended abstract of Tancer 2010), `OpenAlex` `cb=11` citers of `arXiv:0808.1991` not individually listed (daily `cites:` `429`, `OCv2=0`).
- **Not directly queried:** DBLP web UI, ECCC (maintenance), MathSciNet, Google Scholar.
- **Unmodified:** `TARGET.md`, `verify.py`, and existing `notes/` untouched; `0` commits/pushes; `0` `__pycache__`. `/tmp/tan10_g2` deleted after SHA verification.
- **Scope:** Novelty and VoR check only — does not audit `notes/pro-attack-audit-4.md` or `notes/verify_attack_audit4.py`.
