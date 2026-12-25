# Novelty Gate 2 — `darondeau-1210.2972-semilinear-fo-reach` (`watch-4`)

- **Timestamp (UTC):** `2026-12-23T20:17Z`
- **Reviewer:** `watch-4` (independent; did not author or Gate-1 this target; **excluded from Gate 3**)
- **Verdict:** **PASS** (0 prior resolutions of `Open problem 5` found across checked sources; `OCv2` undercount / `S2`/`OA` `429` disclosed as priority G3 residuals)

## 1. Source & VoR Verification (`lmcs.episciences.org/872/pdf`, 28 pp., read pp. 22–28)
- **Open problem 5 (p. 23) verified verbatim:** *"Decidability status of $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\to^*))$ restricted to Petri nets with semilinear reachability sets."* Also confirmed `open` in **Table 1 (p. 26)**. (Minor nit: `TARGET.md` cites `Open problem` from `finalFull.tex`; published VoR numbers it **`Open problem 5`**.)
- **Related theorems verified in VoR:** `Prop. 4.3` (p. 22, general `FO(→*)` undecidable via `dl`/`predl`), `Prop. 4.5` (pp. 22–23, semilinear `FO(→, →*)` undecidable via Brownian subnet `Br`), `Prop. 4.7` (pp. 24–25, semilinear `UG` `FO(→, →*)` undecidable). None settles `Open problem 5`.

## 2. Mandatory Registries & Exact Queries
- **Local dedup:** `ls targets/ | grep -iE "darondeau|1210\.2972|semilinear|petri|jancar|leroux|urg|reachability"` -> 15 unrelated + self. `tools/novelty_grep.py "Darondeau" "1210.2972" "lmcs-8(4:9)" "semilinear reachability" "URG"` -> 0 real target hits.
- **`isitsolved_watch.py`:** `query "Darondeau"` -> `{}`.
- **`OpenCitations v2`:**
  - `10.2168/lmcs-8(4:9)2012`: `200`, `5` citers — all 5 identified via `search_web`:
    - `10.1016/j.tcs.2018.01.019` (Alechina–Bulling–Demri–Logan, *TCS* 2018, resource-bounded logics)
    - `10.1145/3453483.3454076` (Asadi–Chatterjee–Fu–Goharshady–Mahdavi, *LICS* 2021, polynomial reachability witnesses via Stellensätze)
    - `10.4028/www.scientific.net/amm.282.282` (Pešková, *AMM* 2013, maintenance Petri nets)
    - `10.1002/cpe.5845` (de Carvalho–Bandiera-Paiva, *CCPE* 2020, health access control)
    - `10.37394/23209.2021.18.19` (Zacek–Hunka–Melis, *WSEAS* 2021, object-valued Petri nets)
  - `10.48550/arXiv.1210.2972`: `0`; `10.4230/LIPIcs.FSTTCS.2011.140`: `0` (**undercount risk!**).
- **`Semantic Scholar`:** `DOI:10.2168/lmcs-8(4:9)2012` -> `HTTP 429` (stopped immediately).
- **`HAL` (`api.archives-ouvertes.fr`):** `"Darondeau" "reachability graphs"` (`2`: `inria-00627657` FSTTCS'11, `hal-00743935` LMCS'12), `"semilinear reachability" "Petri"` (`1`: Leroux–Sutre 2005), `"Darondeau" "Demri" "Morvan"` (`2`: same two), `"FO(->*)" "Petri"` (`8`, none relevant).
- **`Zenodo`:** `"semilinear reachability" "Petri"` (`3,264`, top 5 unrelated), `"Darondeau" "Demri" "reachability"` (`2,180`, top 5 unrelated).
- **`Figshare`:** `Petri net reachability graph semilinear first order` -> `0`.
- **`DataCite`:** `1210.2972` -> `0`; full title -> `1` (`10.48550/arxiv.1210.2972` itself).
- **`GitHub`:** repos `1210.2972 OR darondeau reachability` (noise), issues `1210.2972 OR "semilinear reachability" Petri` -> inspected `facebookresearch/atlas-lean#46221` (Leroux's semilinear inductive invariant theorem, unrelated).
- **`arXiv` API:** `all:semilinear+AND+all:Petri+AND+all:reachability+AND+all:graph` -> `0`.
- **`search_web` (7 queries):** all 5 `OCv2` DOIs, `FSTTCS 2011` DOI (`10.4230/LIPIcs.FSTTCS.2011.140`), `MC(FO)` + `semilinear` + `Petri` + `Darondeau`/`Demri`/`Meyer`/`Morvan`/`Leroux`/`Schmitz`/`Czerwiński`, 2012–2026 follow-ups — 0 prior resolutions of `Open problem 5`.

## 3. Disclosed Residuals (Priority for Gate 3)
- **Citation undercount risk:** `OCv2` returned `5` for `LMCS'12` and `0` for `FSTTCS'11` (`10.4230/LIPIcs.FSTTCS.2011.140`) & `arXiv:1210.2972`, while `S2` and `OpenAlex` returned `HTTP 429` (`OA` held off until `~2026-12-24T04:40Z`). **Must re-check `S2` and `OA` citers** of both `LMCS'12` and `FSTTCS'11` (and author pubs of Darondeau, Demri, Meyer, Morvan, Leroux, Schmitz, Czerwiński, Hofman, Lasota, Majumdar) at Gate 3!
- Unread full texts of citing papers (note `Alechina–Bulling–Demri–Logan 2018` is resource-bounded logics and `Asadi+ 2021` is Stellensätze — unlikely hits, still unread), `DBLP` PoW.
- **`lefttosolve.com` / `hexagonmath.org`:** covered via hourly sweep snapshots.
