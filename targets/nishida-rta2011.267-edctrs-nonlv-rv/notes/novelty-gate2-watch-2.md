# Gate 2 Novelty Receipt — `nishida-rta2011.267-edctrs-nonlv-rv`

- **Reviewer:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3)
- **UTC:** `2026-12-24T07:15Z`–`2026-12-24T07:18Z`
- **Verdict:** **PASS** (0 prior resolutions found; expanded coverage from `RTA'11` `S2=6` to **journal `LMCS 8(3:4)2012` `S2=24` + `OCv2=9`**, scanning 6 additional OA citers cleanly; **top-priority G3 residual: `Winkler & Thiemann 2015` *FroCoS'15*** `10.1007/978-3-319-24246-0_15`)
- **Target identifiers:** `doi:10.4230/LIPIcs.RTA.2011.267` (*RTA 2011*, *LIPIcs* `10:267–282`), `doi:10.2168/LMCS-8(3:4)2012` (*LMCS* `8(3:4):1–49`, `arXiv:1206.5694v2` `2012-08-09`).

## 1. Primary Sources, Verbatim Quotes & Licenses

1. **`LIPIcs.RTA.2011.267` VoR PDF** (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol010-rta2011/LIPIcs.RTA.2011.267/LIPIcs.RTA.2011.267.pdf`, `HTTP 200`, `503,810` B, `55,778` chars via `PDFKit`):
   - **License:** *"licensed under Creative Commons License NC-ND"* (`CC-BY-NC-ND 3.0`).
   - **Corollary 4.6 (p. 277) verbatim:** *"$\mathcal{U}_{\mathrm{opt}}$ is sound for $\mathcal{U}_{\mathrm{opt}}$-LL 3-eDCTRSs that are non-LV or non-collapsing. Due to the technical proof of Lemma 4.4, we assumed that eDCTRS is non-LV or non-collapsing. It is not known yet that this assumption can be relaxed (or removed). However, this assumption is not so restrictive since every DCTRS (not an extended one) is non-LV."*
2. **`LMCS 8(3:4)2012` VoR PDF + `arXiv:1206.5694v2` e-print** (`https://lmcs.episciences.org/669/pdf`, `HTTP 200`, `607,096` B; e-print `HTTP 200`, `60,716` B):
   - **License:** VoR footer confirms **CC-BY-ND 2.0** (`creativecommons.org/licenses/by-nd/2.0/`); `arXiv:1206.5694v2` carries `nonexclusive-distrib/1.0`.
   - **Verbatim (`lmcs12.tex`):** *"Due to the technical proof of Lemma~\ref{lem:LL-soundness}, we assumed that eDCTRSs are non-LV or non-RV. It is not known yet whether this assumption can be relaxed (removed) or not. However, this assumption is not so restrictive since every DCTRS is non-LV."*

## 2. Local Dedup

- `targets/`: only `nishida-rta2011.267-edctrs-nonlv-rv` and unrelated `nishida-1206.5694-unravel-converse` (normal CTRS `U_N` vs `U` / `R'_3`).
- `INDEX.md` / `RESULTS.md`: matched `1206.5694`/`Nishida` only for the separate target.
- `tools/novelty_grep.py RTA.2011.267 1206.5694 eDCTRS Nishida`: 0 colliding hits.

## 3. Citation Graphs (`S2` + `OCv2` on BOTH DOIs; `OpenAlex` skipped — `$0` until `2026-12-25T04:40Z`)

- **`RTA.2011.267`:** `S2` `HTTP 200`, **`6/6`** (same 6 catalogued in `TARGET.md`, incl. `1206.5694`, `RTA.2012.193`, `WPTE.2014.3`, `EPTCS.235.3`, `Lucas 2021` `10.1016/J.JLAMP.2021.100680`, `IWC 2013`). `OCv2`: `1` (`EPTCS.235.3`).
- **`LMCS-8(3:4)2012`:** `S2` `HTTP 200`, **`24/24`**; `OCv2` `HTTP 200`, **`9/9`** (adding `arXiv:2306.16330`); `Crossref` `HTTP 429` (stopped immediately).

### Direct Full-Text OA Scans by `watch-2` (all 6 CLEAN)

Regex: `non-?LV|non-?RV|non-?collapsing|left-?variable|right-?variable|eDCTRS|preimage|EV-basic|Corollary\s*4\.6|lem:LL-soundness|relax.{0,20}assumption|remove.{0,20}assumption|1206\.5694|RTA\.?2011`.

| Work | Type / Size | Result |
|---|---|---|
| `arXiv:1701.00650` (Nakayama–Nishida–Sakai, `EPTCS.235.5`, 2017) | `.tex`/`.bbl`, `95,949` chars | **Clean** (`0` hits) |
| `arXiv:1510.07276` (Kop–Middeldorp–Sternagel, `LMCS 13(1:6)2017`) | `.tex`/`.bbl`, `233,291` chars | **Clean** (`0` hits) |
| `arXiv:2306.16330` (`OCv2 LMCS12`, 2024) | `.tex`/`.bbl`, `275,354` chars | **Clean** (1 macro FP `\NonLinearVar`) |
| `arXiv:1710.02804` (Nishida–Palacios–Vidal, *JLAMP*'18) | `.tex`/`.bbl`, `147,638` chars | **Clean** (`0` hits) |
| `OASIcs.WPTE.2014.39` (Nishida–Yanagisawa–Gmeiner 2014) | PDF (`PDFKit`), `39,292` chars | **Clean** (`0` hits) |
| `LIPIcs.RTA.2015.223` (Kop–Middeldorp–Sternagel 2015) | PDF (`PDFKit`), `54,523` chars | **Clean** (`0` hits) |

*(Prior scans reported by `scout-4`: `1206.5694`, `RTA.2012.193`, `WPTE.2014.3`, `EPTCS.235.3`/`1701.00638`.)*

## 4. Mandatory Registries

| Registry | Query | Status / Hits | Assessment |
|---|---|---|---|
| `isitsolved.com` (`rc=0`) | `RTA.2011.267` / `1206.5694` / `eDCTRS` / `Nishida` | `{}` / `{}` / `{}` / `{}` | Clean |
| `lefttosolve.com` | `RTA.2011.267` / `1206.5694` / `Nishida` | `200`, `383` / `21` / `2` | Fuzzy FPs (`Erdos1206`, `mo-145356`, `mo-254144`, `mo-471802`) |
| `hexagonmath.org` | `RTA.2011.267` / `1206.5694` / `Nishida` | `200`, `0` / `0` / `0` | Clean |
| `zenodo.org` | `RTA.2011.267` / `1206.5694` / `Nishida` | `200`, `621` / `0` / `2948` | `1206.5694=0` (clears scout's ZN timeout); fuzzy tails on others |
| `hal.science` | `RTA.2011.267` / `1206.5694` / `Nishida` | `200`, `0` / `3` / `534` | All 3 `1206.5694` hits inspected (FIDAC COVID/X-ray/CT medical datasets, FPs) |
| `datacite.org` | `RTA.2011.267` / `1206.5694` / `Nishida` | `200`, `0` / `0` / `HTTP 0` timeout | Exact IDs clean; `Nishida` timeout disclosed |
| `figshare.com` (POST) | `RTA.2011.267` / `1206.5694` / `Nishida` | `200`, `5` / `5` / `5` | Unrelated generic keyword hits |
| `GitHub` repos & issues | `RTA.2011.267` / `1206.5694` / `Nishida` | `200`, `0` / `0` / `201, 1708` | Exact IDs clean; `Nishida` name collision |

## 5. Web Searches (`search_web`, 7 queries)

Checked `RTA.2011.267`/`1206.5694`/`LMCS-8(3:4)2012`, `eDCTRS` `non-LV`/`non-RV`, `Nishida–Sakai–Sakabe 2012–2024`, `Lucas 2021` (`10.1016/j.jlamp.2021.100680`), `Winkler & Thiemann 2015` (*FroCoS'15*, `10.1007/978-3-319-24246-0_15`), `Nishida–Tsuruta–Kanazawa 2018` (*IWC'18*), and `Nagashima–Sakai–Sakabe 2012` (*TCS* `464:72–89`). Zero prior removals of `non-LV or non-collapsing` / `non-RV` surfaced.

## 6. Disclosed Residuals (Priority Order for Gate 3)

1. **Highest priority — `Winkler & Thiemann (2015)`, *Formalizing Soundness and Completeness of Unravelings* (*FroCoS 2015*, LNAI 9322, pp. 239–255, `10.1007/978-3-319-24246-0_15`):** Isabelle/HOL formalization extending Nishida–Sakai–Sakabe's soundness proof (also check IsaFoR/CeTA if publicly browseable). `uibk.ac.at` candidate PDF URLs returned `404`; Springers/paywalled.
2. **Co-author follow-ups & paywalled citers:** `Nishida–Tsuruta–Kanazawa 2018` (*IWC'18*, `CorpusId:52062656`), `Nishida–Kojima–Matsumi 2025` (*JLAMP*, `10.1016/j.jlamp.2025.101045`), `Nishida–Niwa 2021` (*JLAMP*, `10.1016/j.jlamp.2021.100688`), `Lucas 2021` (*JLAMP*, `10.1016/j.jlamp.2021.100680`), `Lucas–Meseguer 2017` (*JLAMP*, `10.1016/j.jlamp.2016.03.003`), `Nagashima–Sakai–Sakabe 2012` (*TCS*, `10.1016/j.tcs.2012.09.005`), `Sternagel–Middeldorp 2014` (*RTA*, `10.1007/978-3-319-08918-8_31`), `Niwa–Nishida–Sakai 2012` (*LOPSTR*, `10.1007/978-3-642-38197-3_11`), `Nishida–Yanagisawa–Gmeiner 2014` (`CorpusId:14269138`).
3. **Unavailable APIs / fuzzy tails:** `OpenAlex` daily `$0` until `2026-12-25T04:40Z`, `Crossref` `429`, `DataCite` `Nishida` timeout, `DBLP` Anubis PoW (skipped), fuzzy `ZN`/`HAL`/`GH`/`LTS` name tails.
