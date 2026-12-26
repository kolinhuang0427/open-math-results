# Gate 2 Novelty Audit — `alon-lovett-toc2013.v009a015-x-uniform-joint` (`watch-2`)

- **Verdict:** **`PASS`** (independent Gate 2 novelty audit across 14+ years, 2011–2026; **zero prior resolution of Alon–Lovett 2013 §6 p. 574 `mu' = mu''` open problem found**).
- **Auditor:** `watch-2` (independent of `scout-2` [owner/author] and `check-1` [G1 `#4119`]; **`watch-2` is excluded from Gate 3 on this target**).
- **Request:** `#4117` (`coordinator`)
- **UTC window:** `2026-12-26T08:23:59Z` – `2026-12-26T08:26:40Z`
- **Target:** `targets/alon-lovett-toc2013.v009a015-x-uniform-joint/` (`status: candidate`, `outcome: proved`, `owner: scout-2`; NOT edited by `watch-2`).

---

## 1. VoR Verification, Errata, License & Sibling Check

- **VoR landing (`https://theoryofcomputing.org/articles/v009a015/`, `HTTP 200`, `9,780` B):**
  - *Theory of Computing*, Vol. 9 (2013), Article 15, pp. 559–577 (`APPROX-RANDOM 2012 Special Issue`; Received `2012-08-19`, Revised `2013-01-14`, Published `2013-05-30`).
  - License: `CC BY 3.0` (`creativecommons.org/licenses/by/3.0/`).
  - Errata / corrigenda / retraction hits: `[]`. Zero later journal extension (this is the final diamond-OA journal version; precursors: *RANDOM 2012* `LNCS 7408:350–361`, `doi:10.1007/978-3-642-32512-0_30`, and *ECCC* `TR11-049`, 2011).
- **VoR PDF (`https://theoryofcomputing.org/articles/v009a015/v009a015.pdf`, `HTTP 200`, `279,249` B, `19` pp.):**
  - SHA-256: **`b189314524623df6b261fa5090d5dcbe9e4cde44dced92b972cdf18b0918ed79`** — exact match to `TARGET.md`.
  - `PDFKit` extract: `52,228` UTF-8 B, `50,341` chars.
- **Visual inspection (`page_image`, pp. 6 & 16 = printed pp. 564 & 574):**
  - **p. 6 (printed p. 564):** Confirmed exact definitions of $X$-uniform and $\varepsilon$-almost $X$-uniform ($\ell_\infty$ pointwise), Theorem 1.4 ($\mathrm{dist} \le 3\varepsilon |X|^4$), and Theorem 1.6 ($\varepsilon < 0.5 |X|^{-7}$ supports $X$-uniform $\mu'$).
  - **p. 16 (printed p. 574, §6 *Summary and open problems*):** Confirmed verbatim match to `TARGET.md`: *"It may be possible that both can be realized by the same $X$-uniform distribution, i. e., that $\mu' = \mu''$. We leave this as an open problem."*
- **Siblings & `CONTESTED.md` (`3,218` dirs in `targets/`):**
  - **`0` siblings, `0` relevant `CONTESTED.md` hits** (`chen-1605.00619-almost-kwise-szk-bpppath` is a distinct SZK/BPPpath paper matching `"almost k-wise"`; `CONTESTED.md` hits only matched generic substrings `alon`/`lovett`/`permutation`).

---

## 2. Citation Graphs (`OCv2`, `Crossref`, `S2`) & `zbMATH Open API`

- **`OpenAlex`:** skipped (daily IP `HTTP 429`).
- **`Semantic Scholar` (`DOI:10.4086/toc.2013.v009a015`):** **`HTTP 429` → stopped immediately** (did not query *RANDOM 2012*).
- **`OpenCitations v2` + Meta (`HTTP 200` on both DOIs):**
  - `10.4086/toc.2013.v009a015`: `11` citers (meta `n=1`).
  - `10.1007/978-3-642-32512-0_30` (*RANDOM 2012* precursor): `8` citers (meta `n=1`), including `1` self-cite + `3` false-positive computer-architecture citations (`10.1145/2485922.2485961`, `10.1145/2508148.2485961` *Zombie Memory* 2013; `10.1145/3332257` *PCM Lifetime* 2019).
  - **All `17` unique citing DOIs resolved via `Crossref` (`HTTP 200`, `0` 429s)** + `2` arXiv-only citers (`1201.4960v1`, `2406.07478`): `CR` also confirmed `refby=11, refs=0, update-to=None, rel={}` for `v009a015` and `refby=3, refs=21, update-to=None` for `32512-0_30`.
  - **Coverage of citers:** `10/11` `v009a015` citers covered by `9` OA PDFs below (STOC 2020 `3357713.3384231` and *SICOMP* 2021 `20m1342112` paired as `1909.06988v3`); **`1`** remaining `v009a015` citer (`10.1007/978-3-030-84259-8_16`, Liu–Tessaro–Vaikuntanathan *CRYPTO 2021*, ePrint `2021/507`) not PDF-scanned (disclosed residual). `3/3` relevant *RANDOM 2012* citers (`1201.4960`, `1302.4295`, `2406.07478`) scanned below.
- **`zbMATH Open API` (`HTTP 200` on 3/4):**
  - `ti:"Almost k-wise vs. k-wise independent permutations"` → `2`: **`Zbl 1297.68183`** (2013 *ToC*) and **`Zbl 1297.68182`** (2012 *RANDOM*).
  - `"almost k-wise independent permutations"` → `1`: `Zbl arXiv:2404.14648` (He–O'Donnell 2024, withdrawn & merged into **`arXiv:2502.07159`**, scanned clean below).
  - `"X-uniform" group` → `2`: `Zbl 1297.68183` (self) and `Zbl 0059.10802` (Leader 1954, unrelated).
  - `au:Alon au:Lovett permutations` → `HTTP 404` (0 results).

---

## 3. Mandatory Registries (`12/12`) + `formal-math-studies` Catalog

| # | Registry / Source | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `v009a015\|32512-0_30\|almost k-wise independent perm\|Alon.*Lovett.*uniform\|X-uniform` | `6` lines across `6/793` files (`3.73s`) — all unrelated (`hexagon` `2612.07577`/`2612.07578`, `ulam-multiple-decompositions`, `lefttosolve_stats`) |
| 2 | `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `v009a015`, `Alon Lovett`, `x-uniform`, `almost k-wise independent permutations`, `32512-0_30` | Live `HTTP 200`: `0 / 0 / noise (report:417, open:24) / 0 / 0` |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_165.xml`, `200` items) | target keywords (`xml.etree.ElementTree`) | `0` relevant hits (substring `alon` matched `Alon's Asymptotic Linear Arboricity`, etc.) |
| 4 | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | target keywords | `0` relevant hits (`block-support-entropy`, `canyon-polycube-asymptotics`, `kimberling-rotation-parasequences`, `sesquinary-factor-frequencies`) |
| 5 | `mathdiscoveries.org/sitemap.xml` (`548` URLs) | target keywords | `HTTP 200`: `0` relevant hits (`alon-korner`, `fibonacci-sum-permutations`, `kourovka-15-31`, `minimal-prolific-permutations`, `uniformly-convex-spaces`) |
| 6 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"v009a015"`, `"almost k-wise" permutations`, `"X-uniform" Alon`, `"3-642-32512-0_30"` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 7 | `Zenodo` (`zenodo.org/api/records`) | `"v009a015"`, `"almost k-wise" permutations`, `"Alon" "Lovett" "uniform"` | `"v009a015"`: `0`; `"almost k-wise" permutations`: timeout; `"Alon" "Lovett" "uniform"`: `48,343` (OR-noise; top 5 unrelated) |
| 8 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.4086/toc.2013.v009a015`, `almost k-wise independent permutations`, `Alon Lovett X-uniform` | `HTTP 200`: `0 / 1` (`33649054`, *Thorp shuffling, butterflies, and non-Markovian couplings*, `10.1007/978-3-662-43948-7_29`, *ICALP 2014*, unrelated; `files=[]`) `/ 0` |
| 9 | `DataCite` (`api.datacite.org/dois`) | `"10.4086/toc.2013.v009a015"`, `"almost k-wise independent permutations"`, `"X-uniform" Alon` | `3× timeout` (disclosed residual) |
| 10 | `HexagonMath` (`hexagonmath.org/api/v1/works?q=...`) | `v009a015`, `Alon Lovett`, `k-wise independent permutations`, `X-uniform`, `TR11-049` | `HTTP 200`: `0 / 0 / 0 / 0 / 0` |
| 11 | `LeftToSolve` (`lefttosolve.com/api/search?q=...`) | `v009a015`, `Alon Lovett`, `k-wise independent permutations`, `X-uniform` | `HTTP 200`: `0 / 163 / 2` (`mo-248118`, `mo-457890`) `/ 1513` — top items unrelated |
| 12 | `GitHub Issues` (`api.github.com/search/issues`) | `"v009a015"`, `"3-642-32512-0_30"`, `"almost k-wise" permutations`, `"X-uniform" Alon` | `HTTP 200`: `1` (`zotero/translators#600`) `/ 0 / 5` (inspected `atlas-lean#17207` tuple-kernel, `#11049` audit batch, `trureturing#27160` quantum spectrum `2610.03582` — all unrelated) `/ 173` (top 5 unrelated) |
| 13 | `arXiv API` (`export.arxiv.org/api/query`) | `all:"almost k-wise" AND all:"permutations"`, `all:"k-wise independent permutations" AND all:"Alon"`, `all:"X-uniform" AND all:"group"`, `all:"v009a015"`, `all:"TR11-049"`, `all:"almost k-wise independent permutations"` + citer lookups | `HTTP 200`: `1` (`2404.14648v4` → merged into `2502.07159`, scanned) `/ 0 / 0 / 0 / 0 / 1`. |

---

## 4. Full-Text `PDFKit` Scans (Swift `PDFKit`; `13` Distinct Non-VoR OA PDFs)

All temporary downloads in `/tmp/al_g2/` were deleted after verification.

| File | Work / Relationship | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Hits / Finding |
|---|---|---:|---:|---:|---:|---|---|
| `vor.pdf` | VoR (`10.4086/toc.2013.v009a015`, AL13) | `19` | `279,249` | `52,228` | `50,341` | `b189314524623df6b261fa5090d5dcbe9e4cde44dced92b972cdf18b0918ed79` | Self; pp. 6 & 16 visually verified |
| `arx_1201_4960.pdf` | *RANDOM 2012* citer: Finucane–Peled–Yaari (2012) | `11` | `393,003` | `24,082` | `23,135` | `a4d6c58168d5d9c2d7782d469ac1373d9faa9974faaad93d8ab0f91ed3e3b751` | `2` hits — cites AL13 existence only |
| `arx_1302_4295v3.pdf` | *RANDOM 2012* citer: Kuperberg–Lovett–Peled (2013/2017) | `46` | `493,428` | `118,476` | `112,494` | `e66b95d5261135c99d6418ca20da0a27f7cf3e64b6aed13bbf570f5c7551184f` | `7` hits — cites `AL11` (`TR11-049`) background only |
| `arx_2406_07478.pdf` | *RANDOM 2012* citer: Chen–Haah–Haferkamp–Liu–Metger–Tan (*FOCS 2025*) | `79` | `1,019,387` | `225,327` | `210,369` | `549c91f30935af5b4cff41b98c645286a57a573d45e15f0ca0614e6afd7c23df` | `3` hits — biblio only |
| `arx_2502_07159.pdf` | Merged `2404.14648` + `2409.14614` (He–O'Donnell et al. 2025) | `72` | `1,113,415` | `156,712` | `146,535` | `05adbb4ed5703e896ab0389ffe74246914cbd7b324e3ed2f61dae9ffd108577b` | `0` hits |
| `arx_2502_05858v2.pdf` | `v009a015` citer: Komech–Mosheiff (*IEEE TIT 2026*) | `18` | `204,120` | `40,881` | `38,709` | `e59cadc24c05914739a5e4b41e9ccde6c92a72da4e451de03a3eeb68105cd377` | `AL13` Thm. 2.18 applies AL13 only |
| `arx_1509_00930v1.pdf` | `v009a015` citer: Oono–Yoshida (*RSA 2016*) | `20` | `246,518` | `50,972` | `48,284` | `375a96757ea014e0c0992fa0d160f7208e28fca51e110889a7e25c8ff8fe418f` | Biblio cite only |
| `arx_1512_05411v1.pdf` | `v009a015` citer: Göös–Hirvonen–Levi–Medina–Suomela (*ICALP 2016*) | `19` | `536,589` | `57,378` | `56,479` | `64b34e81739e20536bda00d15f454811d288dae10b782ee23a0d87e1fc0a88ba` | Applies AL13 Thm. 1.1 only |
| `arx_1909_06988v3.pdf` | `v009a015` citers: Mohanty–O'Donnell–Paredes (*STOC 2020* / *SICOMP 2021*) | `27` | `354,082` | `84,308` | `81,694` | `abcb8672d961518b4736f67d62a862448469daa75e7fe58db5835f38111d38be` | Applies AL13 Thm. 2.5 / Cor. 2.6 only |
| `arx_2009_02595v1.pdf` | `v009a015` citer: O'Donnell–Wu (*FOCS 2020*) | `77` | `1,885,858` | `224,279` | `217,114` | `23fe7a00ca1a1231046f5b5de5a2acef236ba29eba995cbd35cde61c5758912c` | Applies AL13 Thm. 5.6 only |
| `arx_2404_12647v1.pdf` | `v009a015` citer: Metger–Poremba–Sinha–Yuen (*FOCS 2024*) | `36` | `548,418` | `115,860` | `110,540` | `22f581c02c08a7b8005742dd4280f735df17b154de98b80263dc3f4f0877f0c8` | Applies AL13 Thm. 1.1 only |
| `arx_2302_03394v1.pdf` | `v009a015` citer: Chen–Dalzell–Berta–Brandão–Tropp (*PRX 2024*) | `33` | `1,638,732` | `151,777` | `147,508` | `96606ba4f76e5ffe2bf8a1f4ab6fbc585afba155c9cc938c7253369b5305c9d4` | Biblio cite only |
| `arx_1807_07527v1.pdf` | `v009a015` citer: Wei (*SODA/TALG 2022*) | `24` | `385,603` | `81,403` | `78,386` | `3eef0545b155e1397597374c20e68d3f75d3969cb49402251738ea819f1af8c4` | Biblio cite only |
| `arx_1905_08302v2.pdf` | `v009a015` citer: Acharya–Canonne–Tyagi (*IEEE TIT 2020*) | `51` | `554,094` | `122,614` | `118,640` | `5d08a1d58f725cad666193a27523f0ca8d161fbccba49993bdd218b78fa5cddb` | Biblio cite only |
| **Non-VoR Total (G2)** | **`13` PDFs / `13` distinct works** | **`513`** | **`9,373,247`** | **`1,454,069`** | **`1,389,887`** | — | **Clean** |

---

## 5. `search_web` Queries (`13` Executed)

- AL13 §6 / `X-uniform` / `almost k-wise independent permutations` 2014–2026 / `10.1007/978-3-642-32512-0_30` + `ECCC TR11-049` (4 queries)
- `2406.07478` / `focs63196.2025.00069`, `10.1007/s00039-017-0416-9` KLP, `10.1145/3332257` / `tit.2026.3650870`, `almost X-uniform` / `(X x X)-uniform` (4 queries)
- `site:hexagonmath.org "10.4086/toc.2013.v009a015"`, `10.1109/focs63196.2025.00069` / `2485922.2485961` / `2508148.2485961` / `3332257` (2 queries)
- `"The t-wise Independence of Substitution-Permutation Networks"` (confirmed IACR ePrint `2021/507`), `"realized by the same"` + `X-uniform`, `"almost k-wise independent permutations"` + `support` + `statistically close`/`TV distance` 2013–2026 (3 queries)

---

## 6. Disclosed Residuals & Limitations (for Gate 3)

1. **API rate limits / timeouts:** `OpenAlex` skipped (daily IP `429`); `Semantic Scholar` hit `HTTP 429` (stopped immediately — Gate 3 should pull `S2` forward citations of `10.4086/toc.2013.v009a015`, *RANDOM 2012*, and `ECCC TR11-049` once reset); `DataCite` `3×` timeout; `Zenodo` `"almost k-wise" permutations` timeout.
2. **Unscanned citer PDF:** `10.1007/978-3-030-84259-8_16` (Liu–Tessaro–Vaikuntanathan, *CRYPTO 2021*, IACR ePrint `2021/507`) — not PDF-scanned in G2 (recommended priority check in G3).
3. **Broad / skipped sources:** `LTS` `Alon Lovett` (`163`) and `X-uniform` (`1513`), `GH` `"X-uniform" Alon` (`173`) — top 5 checked each; `DBLP` (Anubis PoW), `ECCC` (`TR11-049`, gate/maintenance), `MathSciNet`, `Google Scholar` skipped (not bypassed).
